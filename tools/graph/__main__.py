"""World graph command line (schema 4, framework 4.0.0; methodology v2.0 §15).

Researched facts enter the graph only as claims, which `promote` checks against the evidence standard and writes:
  python3 -m tools.graph claim add-node --id ACT:RSF --kind actor:armed_group --name "Rapid Support Forces" \\
          [--state SDN] [--alias RSF --alias "Quwat al-Da'm al-Sari"] --source URL --run G-2026-12-05
  python3 -m tools.graph claim assert-edge --type FORCES_PRESENCE --from RUS --to MLI --observed 2026-12-05 \\
          [--valid-from 2021-12-20] [--instrument X] [--facility FAC:...] [--role member] [--intensity war] \\
          [--scope sectoral] [--extent partial] [--share 0.51] --source URL [--source URL2] [--item HARVEST_ID] \\
          [--by MV-20261205-01] --run G-2026-12-05 [--notes "..."]
  python3 -m tools.graph claim end-edge --key E:FORCES_PRESENCE:ACT:FRA:ACT:TCD --valid-to 2025-01-31 --source URL --run …
  python3 -m tools.graph claim retract-edge --key E:... --notes "why the record was wrong" --run …
  python3 -m tools.graph claim record-move --id MV-20261205-01 --date 2026-12-04 --actor RUS --targets MLI[,BFA] \\
          --type Presence --dimension security --status executed [--channel energy] [--decisive] \\
          [--responds-to MV-…] [--instrument INS:…] [--facility FAC:…] --effect "..." --source URL [--item ID] --run …
  python3 -m tools.graph claim measure --metric power_projection --subject FRA --value 0.45 --period 2026-12-17 \\
          [--object X --channel energy] [--components "..."] --source URL --run …
  python3 -m tools.graph claim checked --node ACT:MLI --date 2026-12-05 [--topics security,economic,governance,conflict] \\
          --notes "no binding act in the leads" --run …
  python3 -m tools.graph promote [--run G-2026-12-05]    evidence standard, then write; prints every decision
  python3 -m tools.graph pending                         claims not decided yet
Questions anyone can ask (same answer for everyone):
  python3 -m tools.graph tile MLI [--at 2026-12-17]      everything held about a node, and its gaps
  python3 -m tools.graph levers CHN AUS [--at …]         every relation, shared instrument, flow and move between two actors
  python3 -m tools.graph changes --since 2026-12-01      what the graph learned since a date
  python3 -m tools.graph responses MV-05-G2-01           the action-reaction chain around a move
  python3 -m tools.graph coverage [--at …] [--csv]        per tile: topics held, last review (refinement's work list)
  python3 -m tools.graph history --metric gdp_usd --subject CHN [--object KEN --channel energy]
Maintenance: check (re-validate everything: "graph OK") · index (SQLite cache data/graph/index.sqlite) ·
  sql "SELECT …" (read-only) · stats · types
Actor codes: ISO3 (USA), EU, or a node id (ACT:HOUTHIS, TER:CRIMEA, INS:NATO).
"""
import argparse
import json
import os
import sqlite3
import sys
from collections import Counter
from datetime import date

from . import claims, queries
from .schema import EDGE_TYPES, EVENT_TYPES, METRICS, NODE_TYPES, SCHEMA_VERSION, series_key
from .store import ROOT, Graph, GraphError

INDEX = os.path.join(ROOT, 'data', 'graph', 'index.sqlite')


def nid(c, prefix='ACT'):
    return c if ':' in c else f'{prefix}:{c}'


def sources(a):
    out = []
    for i, u in enumerate(a.source or []):
        s = {'url': u}
        for k in ('publisher', 'perspective', 'rating'):
            v = getattr(a, k, None)
            if v and i < len(v):
                s[k] = v[i]
        out.append(s)
    return out


def build_index(g):
    os.makedirs(os.path.dirname(INDEX), exist_ok=True)
    tmp = INDEX + '.tmp'
    if os.path.exists(tmp):
        os.remove(tmp)
    con = sqlite3.connect(tmp)
    con.executescript('''
      CREATE TABLE nodes (id TEXT PRIMARY KEY, type TEXT, kind TEXT, name TEXT, props TEXT);
      CREATE TABLE edge_records (rid TEXT PRIMARY KEY, op TEXT, key TEXT, type TEXT, family TEXT, frm TEXT, too TEXT,
                                 props TEXT, valid_from TEXT, observed TEXT, valid_to TEXT, recorded_at TEXT,
                                 sources TEXT, by_ TEXT, notes TEXT);
      CREATE TABLE edges_now (key TEXT PRIMARY KEY, type TEXT, family TEXT, frm TEXT, too TEXT, props TEXT,
                              valid_from TEXT, observed TEXT, valid_to TEXT, sources TEXT, by_ TEXT);
      CREATE TABLE moves (id TEXT PRIMARY KEY, edition TEXT, date TEXT, actor TEXT, targets TEXT, type TEXT,
                          dimension TEXT, channel TEXT, status TEXT, decisive INTEGER, responds_to TEXT, effect TEXT,
                          sources TEXT, items TEXT, by_ TEXT, recorded_at TEXT);
      CREATE TABLE measures (rid TEXT PRIMARY KEY, op TEXT, key TEXT, metric TEXT, subject TEXT, object TEXT,
                             channel TEXT, period TEXT, value REAL, props TEXT, dataset TEXT, sources TEXT,
                             recorded_at TEXT, by_ TEXT);
      CREATE TABLE claims (cid TEXT PRIMARY KEY, op TEXT, record TEXT, items TEXT, run TEXT, at TEXT,
                           decision TEXT, reason TEXT, rid TEXT);
      CREATE INDEX measures_series ON measures (metric, subject, object, channel, period);''')
    for n in g.nodes().values():
        con.execute('INSERT INTO nodes VALUES (?,?,?,?,?)', (n['id'], n['type'], n['kind'], n['name'], json.dumps(n.get('props', {}))))
    for r in g.edges_log:
        con.execute('INSERT INTO edge_records VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                    (r['rid'], r['op'], r['key'], r.get('type'), EDGE_TYPES.get(r.get('type'), ('',))[0], r.get('from'),
                     r.get('to'), json.dumps(r.get('props', {})), r.get('valid_from', ''), r.get('observed', ''),
                     r.get('valid_to', ''), r['recorded_at'], json.dumps(r.get('sources', [])), r.get('by', ''), r.get('notes', '')))
    for r in g.state_at(date.today().isoformat()):
        con.execute('INSERT INTO edges_now VALUES (?,?,?,?,?,?,?,?,?,?,?)',
                    (r['key'], r['type'], EDGE_TYPES[r['type']][0], r['from'], r['to'], json.dumps(r.get('props', {})),
                     r.get('valid_from', ''), r.get('observed', ''), r.get('valid_to', ''), json.dumps(r.get('sources', [])), r.get('by', '')))
    for m in g.moves().values():
        con.execute('INSERT INTO moves VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                    (m['id'], m.get('edition', ''), m['date'], m['actor'], ','.join(m['targets']), m['type'],
                     m.get('dimension', ''), m.get('channel', ''), m.get('status', ''), int(bool(m.get('decisive'))),
                     ','.join(m.get('responds_to') or []), m.get('effect', ''), json.dumps(m.get('sources', [])),
                     ','.join(m.get('items') or []), m.get('by', ''), m['recorded_at']))
    con.executemany('INSERT INTO measures VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                    ((r['rid'], r['op'], r['key'], r.get('metric', ''), r.get('subject', ''), r.get('object', ''),
                      r.get('channel', ''), r.get('period', ''), r.get('value'), json.dumps(r.get('props', {})),
                      r.get('dataset', ''), json.dumps(r.get('sources', [])), r['recorded_at'], r.get('by', ''))
                     for r in g.measures_log))
    log = claims.load()
    dec = {r['cid']: r for r in log if r['kind'] == 'decision'}
    for c in log:
        if c['kind'] == 'claim':
            d = dec.get(c['cid'], {})
            con.execute('INSERT INTO claims VALUES (?,?,?,?,?,?,?,?,?)',
                        (c['cid'], c['op'], json.dumps(c['record'], ensure_ascii=False), ','.join(c.get('items') or []),
                         c.get('run', ''), c['at'], d.get('decision', 'pending'), d.get('reason', ''), d.get('rid', '')))
    con.commit()
    con.close()
    os.replace(tmp, INDEX)
    return INDEX


def add_source_args(p, required=True):
    p.add_argument('--source', action='append', required=required)
    p.add_argument('--publisher', action='append')
    p.add_argument('--perspective', action='append')
    p.add_argument('--rating', action='append')
    p.add_argument('--item', action='append', default=[], help='harvest item id the claim came from (repeatable)')
    p.add_argument('--run', default='', help='the run filing the claim, e.g. G-2026-12-05 or BB-06-G1')
    p.add_argument('--notes', default='')


def claim_record(a):
    """argparse namespace of a claim sub-command -> (op, record)."""
    op = a.op
    if op == 'add-node':
        typ, kind = a.kind.split(':', 1)
        props = {}
        if a.state:
            props['state'] = nid(a.state)
        if a.host:
            props['host'] = nid(a.host)
        if a.alias:
            props['aliases'] = a.alias
        if a.source:
            props['source'] = a.source[0]
        return op, {'id': a.id, 'type': typ, 'kind': kind, 'name': a.name, 'props': props, 'notes': a.notes}
    if op == 'assert-edge':
        props = {}
        for k in ('role', 'intensity', 'scope', 'extent', 'qualifier'):
            if getattr(a, k):
                props[k] = getattr(a, k)
        if a.instrument:
            props['instrument'] = nid(a.instrument, 'INS')
        if a.facility:
            props['facility'] = nid(a.facility, 'FAC')
        if a.share:
            props['share'] = float(a.share)
        rec = {'type': a.type, 'from': nid(getattr(a, 'from')), 'to': nid(a.to), 'props': props,
               'observed': a.observed, 'valid_from': a.valid_from or '', 'sources': sources(a),
               'confidence': a.confidence or '', 'notes': a.notes}
        if a.by:
            rec['by'] = a.by
        return op, rec
    if op == 'end-edge':
        rec = {'key': a.key, 'valid_to': a.valid_to, 'sources': sources(a), 'notes': a.notes}
        if a.by:
            rec['by'] = a.by
        return op, rec
    if op == 'retract-edge':
        return op, {'key': a.key, 'notes': a.notes}
    if op == 'record-move':
        return op, {'id': a.id, 'edition': a.edition or '', 'date': a.date, 'actor': nid(a.actor),
                    'targets': [nid(x.strip()) for x in a.targets.split(',') if x.strip()], 'type': a.type,
                    'dimension': a.dimension, 'channel': a.channel, 'status': a.status, 'decisive': a.decisive,
                    'responds_to': a.responds_to or [], 'instruments': [nid(x, 'INS') for x in a.instrument or []],
                    'facilities': [nid(x, 'FAC') for x in a.facility or []], 'effect': a.effect,
                    'sources': sources(a), 'notes': a.notes}
    if op == 'retract-move':
        return op, {'id': a.id, 'notes': a.notes}
    if op == 'measure':
        props = {'components': a.components} if a.components else {}
        if a.flow:
            props['flow'] = a.flow
        return op, {'metric': a.metric, 'subject': nid(a.subject), 'object': nid(a.object) if a.object else '',
                    'channel': a.channel, 'period': a.period, 'value': float(a.value), 'props': props,
                    'sources': sources(a), 'notes': a.notes}
    if op == 'checked':
        rec = {'node': nid(a.node), 'date': a.date, 'notes': a.notes}
        if a.topics:
            rec['topics'] = [t.strip() for t in a.topics.split(',') if t.strip()]
        return op, rec
    raise GraphError(f'unknown claim {op}')


def claim_parser(sub):
    c = sub.add_parser('claim', help='file a claim (checked for structure; written to the graph only by promote)')
    cs = c.add_subparsers(dest='op', required=True)
    n = cs.add_parser('add-node')
    n.add_argument('--id', required=True)
    n.add_argument('--kind', required=True, help='type:kind, e.g. actor:armed_group, territory:occupied, facility:base')
    n.add_argument('--name', required=True)
    n.add_argument('--state', help='the state it belongs to (territory) or its home state (government, group, company)')
    n.add_argument('--host', help='facility: the state or territory it is in')
    n.add_argument('--alias', action='append')
    add_source_args(n, required=False)
    e = cs.add_parser('assert-edge')
    for x in ('--type', '--from', '--to', '--observed'):
        e.add_argument(x, required=True)
    for x in ('--valid-from', '--instrument', '--facility', '--role', '--intensity', '--scope', '--extent', '--share',
              '--qualifier', '--confidence', '--by'):
        e.add_argument(x)
    add_source_args(e)
    en = cs.add_parser('end-edge')
    en.add_argument('--key', required=True)
    en.add_argument('--valid-to', required=True)
    en.add_argument('--by')
    add_source_args(en)
    rt = cs.add_parser('retract-edge')
    rt.add_argument('--key', required=True)
    add_source_args(rt, required=False)
    mv = cs.add_parser('record-move')
    for x in ('--id', '--date', '--actor', '--targets', '--type', '--dimension', '--status'):
        mv.add_argument(x, required=True)
    mv.add_argument('--edition', default='')
    mv.add_argument('--channel', default='')
    mv.add_argument('--decisive', action='store_true')
    mv.add_argument('--responds-to', action='append')
    mv.add_argument('--instrument', action='append')
    mv.add_argument('--facility', action='append')
    mv.add_argument('--effect', default='')
    add_source_args(mv)
    rm = cs.add_parser('retract-move')
    rm.add_argument('--id', required=True)
    add_source_args(rm, required=False)
    ms = cs.add_parser('measure')
    for x in ('--metric', '--subject', '--value', '--period'):
        ms.add_argument(x, required=True)
    for x in ('--object', '--channel', '--components', '--flow'):
        ms.add_argument(x, default='')
    add_source_args(ms)
    ck = cs.add_parser('checked')
    ck.add_argument('--node', required=True)
    ck.add_argument('--date', default=date.today().isoformat())
    ck.add_argument('--topics', help='topics reviewed in full, so that "none recorded" means none exists: '
                                     'security,economic,governance,conflict (leave out for a review of the day\'s leads)')
    add_source_args(ck, required=False)


def main(argv=None):
    ap = argparse.ArgumentParser(prog='python3 -m tools.graph', description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    claim_parser(sub)
    p = sub.add_parser('promote')
    p.add_argument('--run')
    sub.add_parser('pending')
    nm = sub.add_parser('next-move-id', help='the next free daily move id (recorded moves and pending claims)')
    nm.add_argument('--date', default=date.today().isoformat())
    t = sub.add_parser('tile')
    t.add_argument('node')
    t.add_argument('--at')
    t.add_argument('--days', type=int, default=90)
    lv = sub.add_parser('levers')
    lv.add_argument('a')
    lv.add_argument('b')
    lv.add_argument('--at')
    ch = sub.add_parser('changes')
    ch.add_argument('--since', required=True)
    rs = sub.add_parser('responses')
    rs.add_argument('move')
    cv = sub.add_parser('coverage')
    cv.add_argument('--at')
    cv.add_argument('--csv', action='store_true')
    hi = sub.add_parser('history')
    hi.add_argument('--metric', required=True)
    hi.add_argument('--subject', required=True)
    hi.add_argument('--object', default='')
    hi.add_argument('--channel', default='')
    sub.add_parser('check')
    sub.add_parser('index')
    q = sub.add_parser('sql')
    q.add_argument('query')
    sub.add_parser('stats')
    sub.add_parser('types')
    a = ap.parse_args(argv)
    try:
        if a.cmd == 'claim':
            op, rec = claim_record(a)
            print(claims.file_claim(op, rec, a.item, a.run))
        elif a.cmd == 'promote':
            done, rejected = claims.promote(a.run)
            for cid, rid in done:
                print(f'promoted {cid} -> {rid}')
            for cid, why in rejected:
                print(f'REJECTED {cid}: {why}')
            print(f'{len(done)} promoted, {len(rejected)} rejected')
            return 1 if rejected else 0
        elif a.cmd == 'next-move-id':
            day = a.date.replace('-', '')
            used = set(Graph().moves()) | {c['record'].get('id') for c in claims.load() if c['kind'] == 'claim' and c['op'] == 'record-move'}
            n = 1
            while f'MV-{day}-{n:02d}' in used:
                n += 1
            print(f'MV-{day}-{n:02d}')
        elif a.cmd == 'pending':
            for c in claims.pending():
                print(f"{c['cid']} {c['op']:13} {c.get('run', ''):14} {json.dumps(c['record'], ensure_ascii=False)[:160]}")
        elif a.cmd == 'tile':
            print('\n'.join(queries.tile_card(nid(a.node), a.at, days=a.days)))
        elif a.cmd == 'levers':
            print('\n'.join(queries.levers(nid(a.a), nid(a.b), a.at)))
        elif a.cmd == 'changes':
            print('\n'.join(queries.changes(a.since)))
        elif a.cmd == 'responses':
            print('\n'.join(queries.responses(a.move)))
        elif a.cmd == 'coverage':
            rows = queries.coverage(a.at)
            if a.csv:
                print('node;name;' + ';'.join(queries.TOPICS) + ';last_reviewed;days_since')
                for r in rows:
                    print(';'.join([r['node'], r['name']] + [str(r['topics'].get(f, 0)) for f in queries.TOPICS]
                                   + [r['last_reviewed'], '' if r['days_since'] is None else str(r['days_since'])]))
            else:
                empty = Counter(f for r in rows for f in r['empty'])
                never = sum(1 for r in rows if not r['last_reviewed'])
                print(f'{len(rows)} state tiles · never reviewed: {never} · tiles with nothing recorded, by topic: {dict(empty)}')
        elif a.cmd == 'history':
            if a.metric not in METRICS:
                sys.exit(f'unknown metric; allowed: {sorted(METRICS)}')
            g = Graph()
            sk = series_key(a.metric, nid(a.subject), nid(a.object) if a.object else '', a.channel)
            for r in g.measures_log:
                if r.get('metric') == a.metric and series_key(r['metric'], r['subject'], r.get('object', ''), r.get('channel', '')) == sk:
                    print(f"{r['period']:>10}  {r['op']:7} {r.get('value', ''):>22}  recorded {r['recorded_at']}  "
                          f"{r.get('dataset') or (r.get('sources') or [{}])[0].get('url', '')}  [{r['rid']}]")
        elif a.cmd == 'check':
            problems = Graph().check()
            print('\n'.join(problems) or 'graph OK')
            return 1 if problems else 0
        elif a.cmd == 'index':
            print(build_index(Graph()))
        elif a.cmd == 'sql':
            if not a.query.strip().lower().startswith(('select', 'with')):
                sys.exit('read-only: SELECT or WITH only')
            con = sqlite3.connect(f'file:{INDEX}?mode=ro', uri=True)
            for row in con.execute(a.query):
                print(' | '.join(str(x) for x in row))
        elif a.cmd == 'stats':
            g = Graph()
            now_ = g.state_at(date.today().isoformat())
            print(f"schema {SCHEMA_VERSION} · nodes {len(g.nodes())} ({dict(Counter(x['type'] + '/' + x['kind'] for x in g.nodes().values()))})\n"
                  f"relations active {len(now_)} ({dict(Counter(r['type'] for r in now_))}) · edge records {len(g.edges_log)}\n"
                  f"moves {len(g.moves())} · measures {len(g.measures_log)} ({dict(Counter(r.get('metric') for r in g.measures_log))})\n"
                  f"claims pending {len(claims.pending())}")
        elif a.cmd == 'types':
            for k, v in EDGE_TYPES.items():
                print(f'{k:17} family={v[0]:10} from={"/".join(sorted(v[1])):18} to={"/".join(sorted(v[2])):28} {v[3]}')
            print('node kinds:', {k: sorted(v) for k, v in NODE_TYPES.items()})
            print('move types:', sorted(EVENT_TYPES))
            for k, v in METRICS.items():
                print(f'measure {k:17} object={"yes" if v[0] else "no ":3} period={v[2]:5}  unit: {v[1]}')
    except GraphError as e:
        sys.exit(f'REFUSED: {e}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
