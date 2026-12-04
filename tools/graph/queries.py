"""Named queries over the world graph (framework 4.0.0): the same question gives the same answer to anyone.

  tile_card(node, at)     everything the graph holds about one node at a date, and what it does not hold (gaps)
  levers(a, b, at)        every relation, shared instrument, flow and move between two actors, both directions
  changes(since)          what the graph learned since a date: relations asserted, ended, retracted; moves; measures
  responses(move)         the chain of moves around one move: what it answered, and what answered it
  coverage(at)            per state tile: topics held (government, alliances, forces, conflict...), last review
These are reads; none applies a board rule. The board (tools/board/) is one view over the same facts.
"""
from collections import Counter, defaultdict
from datetime import date

from . import claims
from .reads import code
from .schema import EDGE_TYPES, FAMILIES
from .store import Graph

STRENGTH = ('gdp_usd', 'population', 'milex_usd', 'forces', 'nuclear_armed', 'power_projection')


def _rel_line(r, nodes, me=None):
    other = r['to'] if r['from'] == me else r['from']
    arrow = '->' if r['from'] == me else '<-'
    p = {k: v for k, v in (r.get('props') or {}).items() if k != 'qualifier'}
    since = f"since {r['valid_from']}" if r.get('valid_from') else f"observed {r.get('observed', '')}"
    src = (r.get('sources') or [{}])[0]
    return (f"{r['type']:16} {arrow} {other:<18} {nodes.get(other, {}).get('name', '')[:38]:38} {since}"
            f"{' ' + str(p) if p else ''}  [{src.get('publisher', '')}] {r['key']}")


def tile_card(node, at=None, g=None, days=90):
    g = g or Graph()
    at = at or date.today().isoformat()
    nodes = g.nodes()
    if node not in nodes:
        return [f'{node}: not a node of the graph']
    n = nodes[node]
    out = [f"{node} · {n['name']} · {n['type']}/{n['kind']} · as of {at}"]
    if (n.get('props') or {}).get('aliases'):
        out.append('aliases: ' + ', '.join(n['props']['aliases']))
    rels = [r for r in g.state_at(at) if node in (r['from'], r['to'])]
    fams = defaultdict(list)
    for r in rels:
        fams[EDGE_TYPES[r['type']][0]].append(r)
    for f in FAMILIES:
        out.append(f'\n## {f} ({len(fams[f])})')
        out += ['  ' + _rel_line(r, nodes, node) for r in sorted(fams[f], key=lambda r: (r['type'], r['key']))] or ['  (none recorded)']
    out.append('\n## measures (latest up to the date)')
    for m in STRENGTH:
        for r in g.measures_at(m, at).values():
            if r['subject'] == node:
                out.append(f"  {m:17} {r['value']:>22,.2f}  period {r['period']}")
    arms = sorted(((float(r['value']), r['subject']) for r in g.measures_at('arms_import_share', at).values()
                   if r['object'] == node), reverse=True)
    if arms:
        out.append('  arms suppliers: ' + ', '.join(f'{code(s)} {v:.0%}' for v, s in arms[:5]))
    flows = defaultdict(list)
    for r in g.measures_at('trade_value_usd', at).values():
        if r['object'] == node:
            flows[r['channel']].append((float(r['value']), r['subject'], r['period']))
    for ch in sorted(flows):
        tot = sum(v for v, _s, _p in flows[ch]) or 1
        top = sorted(flows[ch], reverse=True)[:3]
        word = 'exports to' if ch == 'market' else 'imports from'
        out.append(f"  {ch:10} {word}: " + ', '.join(f'{code(s)} {v / tot:.0%}' for v, s, _p in top) + f' (year {top[0][2]})')
    lim = (date.fromisoformat(at).toordinal() - days)
    mv = [m for m in g.moves().values() if (m['actor'] == node or node in m['targets'])
          and date.fromisoformat(m['date']).toordinal() >= lim and m['date'] <= at]
    out.append(f'\n## moves in the last {days} days ({len(mv)})')
    for m in sorted(mv, key=lambda m: m['date']):
        out.append(f"  {m['date']} {m['id']:18} {m['type']:14} {code(m['actor'])} -> {','.join(code(t) for t in m['targets'])}: {m.get('effect', '')[:90]}")
    qs = questions_about(node)
    if qs:
        out.append(f'\n## registry questions about this node ({len(qs)})')
        out += [f"  {q['question_id']} [{q['status']}] {q['relation']}: {q['question'][:110]}" for q in qs]
    last = claims.last_checked().get(node, '')
    top = topics_of(rels, [r for r in g.measures_at('arms_import_share', at).values() if r['object'] == node],
                    [r for r in g.measures_at('trade_value_usd', at).values() if r['object'] == node], nodes)[node]
    gaps = [t for t in TOPICS if not top[t]]
    out.append(f"\nlast reviewed: {last or 'never'} · topics with nothing recorded: {', '.join(gaps) or 'none'}")
    return out


def questions_about(node):
    """Registry questions linked to a node (registry/question_subjects.csv), with their status. No forecasts."""
    import csv
    import os
    from .store import ROOT
    p = os.path.join(ROOT, 'registry', 'question_subjects.csv')
    if not os.path.exists(p):
        return []
    with open(os.path.join(ROOT, 'registry', 'questions.csv'), encoding='utf-8-sig', newline='') as f:
        qs = {r['id']: r for r in csv.DictReader(f, delimiter=';')}
    with open(p, encoding='utf-8-sig', newline='') as f:
        rows = [r for r in csv.DictReader(f, delimiter=';') if node in r['subjects'].split('|')]
    return [dict(r, status=qs.get(r['question_id'], {}).get('status', '?'),
                 question=qs.get(r['question_id'], {}).get('question', '')) for r in rows]


def levers(a, b, at=None, g=None):
    """Everything that ties a and b: direct relations both ways, instruments both belong to, flows both ways, moves."""
    g = g or Graph()
    at = at or date.today().isoformat()
    nodes = g.nodes()
    rels = g.state_at(at)
    out = [f"{a} ({nodes.get(a, {}).get('name', '?')}) and {b} ({nodes.get(b, {}).get('name', '?')}) as of {at}"]
    direct = [r for r in rels if {r['from'], r['to']} == {a, b}]
    out.append(f'\n## direct relations ({len(direct)})')
    out += ['  ' + _rel_line(r, nodes, a) for r in sorted(direct, key=lambda r: r['type'])] or ['  (none)']
    mem = defaultdict(dict)
    for r in rels:
        if r['type'] == 'MEMBER_OF' and r['from'] in (a, b):
            mem[r['to']][r['from']] = (r.get('props') or {}).get('role', '') or 'member'
    shared = {i: v for i, v in mem.items() if len(v) == 2}
    out.append(f'\n## shared memberships ({len(shared)})')
    out += [f"  {i:22} {nodes.get(i, {}).get('name', '')[:50]:50} {code(a)}: {v[a]}, {code(b)}: {v[b]}"
            for i, v in sorted(shared.items())] or ['  (none)']
    out.append('\n## flows (latest period)')
    found = False
    for m in ('arms_import_share', 'trade_value_usd', 'debt_usd'):
        totals = defaultdict(float)
        cur = g.measures_at(m, at).values()
        if m == 'trade_value_usd':
            for r in cur:
                totals[(r['object'], r['channel'])] += float(r['value'])
        for r in cur:
            if {r['subject'], r.get('object')} != {a, b}:
                continue
            found = True
            v = float(r['value'])
            if m == 'trade_value_usd':
                word = 'exports to' if r['channel'] == 'market' else 'imports from'
                share = v / (totals[(r['object'], r['channel'])] or 1)
                out.append(f"  {code(r['object'])} {word} {code(r['subject'])}, {r['channel']}: {v:,.0f} USD "
                           f"= {share:.1%} of its {'exports' if r['channel'] == 'market' else r['channel'] + ' imports'} ({r['period']})")
            elif m == 'arms_import_share':
                out.append(f"  {code(r['subject'])} supplies {v:.0%} of {code(r['object'])}'s arms imports ({r['period']})")
            else:
                out.append(f"  {code(r['object'])} owes {code(r['subject'])} {v:,.0f} USD ({r['period']})")
    if not found:
        out.append('  (none)')
    mv = [m for m in g.moves().values() if (m['actor'] == a and b in m['targets']) or (m['actor'] == b and a in m['targets'])]
    out.append(f'\n## moves between them ({len(mv)})')
    out += [f"  {m['date']} {m['id']:18} {m['type']:14} {code(m['actor'])} -> {','.join(code(t) for t in m['targets'])}: "
            f"{m.get('effect', '')[:90]}" for m in sorted(mv, key=lambda m: m['date'])] or ['  (none)']
    return out


def changes(since, g=None):
    """What the graph learned on or after `since` (YYYY-MM-DD, recording time)."""
    g = g or Graph()
    out = [f'changes recorded since {since}']
    er = [r for r in g.edges_log if r['recorded_at'][:10] >= since]
    out.append(f'\n## relations ({len(er)})')
    for r in er:
        out.append(f"  {r['recorded_at'][:10]} {r['op']:7} {r['type']:16} {code(r['from'])} -> {code(r['to'])}"
                   f"{' valid_to ' + r['valid_to'] if r['op'] == 'end' else ''}{' (' + r.get('notes', '')[:60] + ')' if r['op'] == 'retract' else ''}"
                   f"  by {r.get('by', '')}")
    mv = [m for m in g.events_log if m['recorded_at'][:10] >= since]
    out.append(f'\n## moves ({len(mv)})')
    for m in mv:
        out.append(f"  {m['date']} {m.get('op', 'assert'):7} {m['id']:18} {m.get('type', ''):14} "
                   f"{code(m.get('actor', '?:?'))} -> {','.join(code(t) for t in m.get('targets', []))}: {m.get('effect', '')[:80]}")
    nn = [n for n in g.nodes_log if n['recorded_at'][:10] >= since]
    out.append(f'\n## nodes ({len(nn)})')
    out += [f"  {n['op']:7} {n['id']:24} {n.get('name', '')}" for n in nn[:50]]
    ms = Counter(r.get('metric') for r in g.measures_log if r['recorded_at'][:10] >= since)
    out.append(f'\n## measures ({sum(ms.values())}): {dict(ms)}')
    return out


def responses(move_id, g=None):
    g = g or Graph()
    moves = g.moves()
    if move_id not in moves:
        return [f'{move_id}: not a recorded move']
    children = defaultdict(list)
    for m in moves.values():
        for p in m.get('responds_to') or []:
            children[p].append(m['id'])

    def line(m, depth):
        return (f"{'  ' * depth}{m['date']} {m['id']} {m['type']} {code(m['actor'])} -> "
                f"{','.join(code(t) for t in m['targets'])} [{m.get('dimension', '')}/{m.get('channel') or '-'}]: {m.get('effect', '')[:80]}")
    out, seen = [], set()
    up, cur = [], moves[move_id]
    while cur.get('responds_to'):
        parent = cur['responds_to'][0]
        if parent in seen or parent not in moves:
            break
        seen.add(parent)
        up.append(moves[parent])
        cur = moves[parent]
    if up:
        out.append('answered:')
        out += [line(m, 1) for m in reversed(up)]
    out.append('move:')
    out.append(line(moves[move_id], 1))

    def walk(mid, depth):
        for c in sorted(children.get(mid, [])):
            if c in seen:
                continue
            seen.add(c)
            out.append(line(moves[c], depth))
            walk(c, depth + 1)
    if children.get(move_id):
        out.append('answered by:')
        walk(move_id, 1)
    return out


# Topics of the coverage report: what a refinement run should know about every tile. "Nothing recorded" is a gap
# only for government, strength and trade (every state has them); for the others it may be the truth (no war).
TOPICS = ('government', 'alliances', 'economic_blocs', 'foreign_forces', 'conflict', 'sanctions', 'arms', 'trade')
_ALLIANCE = {'defence_treaty', 'partnership'}
_ECON = {'customs_union', 'fta', 'bloc', 'currency_arrangement', 'payment_system', 'sanctions_regime', 'eu'}


def topics_of(rels, measures_arms, measures_trade, nodes):
    """node id -> Counter of topics, from active relations and the latest arms and trade measures."""
    out = defaultdict(Counter)
    for r in rels:
        t, f, to = r['type'], r['from'], r['to']
        if t == 'MEMBER_OF':
            k = nodes.get(to, {}).get('kind')
            if k in _ALLIANCE:
                out[f]['alliances'] += 1
            elif k in _ECON:
                out[f]['economic_blocs'] += 1
        elif t == 'CURRENCY_ANCHOR':
            out[to]['economic_blocs'] += 1
        elif t == 'GOVERNS':
            out[to]['government'] += 1
        elif t in ('FORCES_PRESENCE', 'TRAINING_MISSION', 'JOINT_EXERCISE', 'PROXY_SUPPORT'):
            out[to]['foreign_forces'] += 1
            out[f]['foreign_forces'] += 1
        elif t in ('ARMED_CONFLICT', 'OCCUPIES', 'CONTROLS', 'DIPLOMATIC_BREAK'):
            out[to]['conflict'] += 1
            out[f]['conflict'] += 1
        elif t == 'SANCTIONS':
            out[to]['sanctions'] += 1
            out[f]['sanctions'] += 1
    for r in measures_arms:
        out[r['object']]['arms'] += 1
    for r in measures_trade:
        out[r['object']]['trade'] += 1
    return out


def coverage(at=None, g=None):
    """Rows {node, name, topics: {topic: n}, empty, last_reviewed, days_since} for every state tile."""
    g = g or Graph()
    at = at or date.today().isoformat()
    nodes = g.nodes()
    top = topics_of(g.state_at(at), g.measures_at('arms_import_share', at).values(),
                    g.measures_at('trade_value_usd', at).values(), nodes)
    last = claims.last_checked()
    rows = []
    for nid, n in sorted(nodes.items()):
        if n['type'] != 'actor' or n['kind'] != 'state' or not (n.get('props') or {}).get('tile', True):
            continue
        lr = last.get(nid, '')
        days = (date.fromisoformat(at) - date.fromisoformat(lr)).days if lr else None
        rows.append({'node': nid, 'name': n['name'], 'topics': dict(top[nid]),
                     'empty': [t for t in TOPICS if not top[nid][t]], 'last_reviewed': lr, 'days_since': days})
    return rows
