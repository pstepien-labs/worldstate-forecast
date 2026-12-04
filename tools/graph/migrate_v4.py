"""One-time migration of the world graph from schema 3 to schema 4 (framework 4.0.0, owner decision 04.12.2026).

Schema 3 stored the World Board's interpretation as fact: every tie was an edge "player -> tile" (NATO as 32 edges
"USA -> member"), arms shares were edges, trade exposure was a transformed figure, and dates mixed start dates with
check dates. Schema 4 stores the facts and leaves interpretation to the board's rules:
  - treaties, blocs, unions, the US MNNA list and the EU are memberships (MEMBER_OF member -> instrument or EU);
    bilateral treaties become instruments with two members; which member is the patron is a board rule
    (world_board/instrument_leads.csv);
  - Iran-backed forces become armed-group nodes with PROXY_SUPPORT from Iran and their own FORCES_PRESENCE;
  - arms shares become `arms_import_share` measures; trade exposure is replaced by the raw Comtrade flows
    (`trade_value_usd`), from which the board derives exposure;
  - every schema-3 date becomes `observed` (the date the source attests the relation); `valid_from` stays empty,
    because the old tables did not say which dates were real start dates;
  - every source gets a publisher and a perspective from its domain (tools/graph/sources.py);
  - the one Signal (MV-05-G5-01) is not carried over: words are not stored.
The schema-3 files are kept unchanged in world_graph/legacy/v3/ and guarded as frozen.
"""
import csv
import json
import os

from . import sources as src
from .store import GRAPH, Graph, GraphError, load

BY = 'migration-v4-2026-12-04'
LEGACY = os.path.join(GRAPH, 'legacy', 'v3')
ROOT = os.path.abspath(os.path.join(GRAPH, '..'))

# bilateral treaties that schema 3 stored as edges without an instrument: (party, party) -> (code, name, source note)
BILATERAL = {
    frozenset({'USA', 'JPN'}): ('US_JPN_1960', 'US-Japan Treaty of Mutual Cooperation and Security (1960)'),
    frozenset({'USA', 'KOR'}): ('US_KOR_1953', 'US-Republic of Korea Mutual Defense Treaty (1953)'),
    frozenset({'USA', 'PHL'}): ('US_PHL_1951', 'US-Philippines Mutual Defense Treaty (1951)'),
    frozenset({'CHN', 'PRK'}): ('CHN_PRK_1961', 'China-DPRK Treaty of Friendship, Cooperation and Mutual Assistance (1961)'),
    frozenset({'RUS', 'PRK'}): ('RUS_PRK_2024', 'Russia-DPRK Treaty on Comprehensive Strategic Partnership (2024)'),
    frozenset({'PAK', 'SAU'}): ('PAK_SAU_2025', 'Pakistan-Saudi Arabia Strategic Mutual Defence Agreement (2025)'),
    frozenset({'USA', 'FSM'}): ('US_FSM_COFA', 'Compact of Free Association, US-Micronesia'),
    frozenset({'USA', 'MHL'}): ('US_MHL_COFA', 'Compact of Free Association, US-Marshall Islands'),
    frozenset({'USA', 'PLW'}): ('US_PLW_COFA', 'Compact of Free Association, US-Palau'),
    frozenset({'AUS', 'PNG'}): ('AUS_PNG_2025', 'Australia-Papua New Guinea Pukpuk Treaty (mutual defence, 2025)'),
    frozenset({'AUS', 'FJI'}): ('AUS_FJI_2026', 'Australia-Fiji Veitacini Treaty (mutual defence, 2026)'),
}
# Iran-backed forces (schema 3: FORCES_PRESENCE IRN -> host, "non-state forces count as patron presence")
PROXIES = {
    'IRQ': ('IRQ_MILITIAS', 'Iran-aligned militias in Iraq (factions of the Popular Mobilization Forces)', []),
    'YEM': ('HOUTHIS', 'Ansar Allah (Houthis)', ['Houthis', 'Houthi', 'Ansar Allah', 'Ansarullah']),
    'LBN': ('HEZBOLLAH', 'Hezbollah', ['Hezbollah', 'Hizbullah', 'Hizballah']),
}
INSTRUMENT_KIND_FIX = {'US_MNNA': 'partnership', 'SHUSHA': 'defence_treaty'}


def _iso2():
    p = os.path.join(ROOT, 'data', 'board_raw', 'wb', 'countries.json')
    m = {}
    if os.path.exists(p):
        for c in json.load(open(p, encoding='utf-8'))[1]:
            if c.get('iso2Code'):
                m[c['id']] = c['iso2Code']
    m.update({'TWN': 'TW', 'XKX': 'XK', 'EU': 'EU'})
    return m


def _aliases():
    p = os.path.join(ROOT, 'sources', 'harvest', 'countries.csv')
    out = {}
    with open(p, encoding='utf-8-sig', newline='') as f:
        for r in csv.DictReader((l for l in f if not l.startswith('#')), delimiter=';'):
            out[r['code']] = [x.strip() for x in r['names'].split('|') if x.strip()]
    return out


def _src(srcs, parties, iso2):
    p = {iso2.get(x.split(':', 1)[1], '') for x in parties}
    clean = [{k: v for k, v in s.items() if k in ('url', 'publisher', 'perspective', 'rating')} for s in srcs]
    return src.complete(clean, p - {''})


def run():
    g = Graph()
    if any(load(n) for n in ('nodes.jsonl', 'edges.jsonl', 'events.jsonl')) and \
            any(r.get('type') == 'MEMBER_OF' for r in load('edges.jsonl')):
        raise GraphError('the graph is already on schema 4')
    if not os.path.isdir(LEGACY):
        raise GraphError(f'move the schema-3 files to {LEGACY} first (git mv)')
    old_nodes = [json.loads(l) for l in open(os.path.join(LEGACY, 'nodes.jsonl')) if l.strip()]
    old_edges = [json.loads(l) for l in open(os.path.join(LEGACY, 'edges.jsonl')) if l.strip()]
    old_events = [json.loads(l) for l in open(os.path.join(LEGACY, 'events.jsonl')) if l.strip()]
    iso2, aliases = _iso2(), _aliases()
    report = {}

    # ---------- nodes ----------
    nodes = []
    for n in old_nodes:
        if n['type'] == 'instrument' or n['id'] == 'ACT:HOUTHIS':
            continue
        props = {k: v for k, v in (n.get('props') or {}).items() if k not in ('members', 'lead')}
        if n['type'] == 'actor' and n['kind'] in ('state', 'eu'):
            code = n['id'][4:]
            if iso2.get(code):
                props['iso2'] = iso2[code]
            names = [a for a in aliases.get(iso2.get(code, ''), []) if a != n['name']]
            if names:
                props['aliases'] = names
        if n['type'] == 'dataset':
            from tools.ingest.datasets import DATASETS
            props = DATASETS.get(n['id'], (None, None, props))[2]
        nodes.append({'id': n['id'], 'type': n['type'], 'kind': n['kind'], 'name': n['name'], 'props': props,
                      'notes': f"schema 3: {n['rid']}"})
    proxy_src = {e['to'][4:]: e['sources'][0]['url'] for e in old_edges
                 if e['type'] == 'FORCES_PRESENCE' and e['from'] == 'ACT:IRN'}
    for host, (code, name, al) in PROXIES.items():
        nodes.append({'id': f'ACT:{code}', 'type': 'actor', 'kind': 'armed_group', 'name': name,
                      'props': {'state': f'ACT:{host}', 'aliases': al, 'source': proxy_src[host]}})
    for n in old_nodes:
        if n['type'] == 'instrument':
            kind = INSTRUMENT_KIND_FIX.get(n['id'][4:], n['kind'])
            nodes.append({'id': n['id'], 'type': 'instrument', 'kind': kind, 'name': n['name'], 'props': {},
                          'notes': f"schema 3: {n['rid']}"})
    for code, name in BILATERAL.values():
        nodes.append({'id': f'INS:{code}', 'type': 'instrument', 'kind': 'defence_treaty', 'name': name, 'props': {}})
    g.add_nodes(nodes, BY)
    report['nodes'] = len(nodes)

    # ---------- moves (before edges: an edge may name the move that caused it) ----------
    moves = []
    for m in old_events:
        if m['type'] == 'Signal':
            report['signal_dropped'] = m['id']
            continue
        rec = {k: m[k] for k in ('id', 'edition', 'date', 'actor', 'targets', 'type', 'dimension', 'channel', 'status',
                                 'decisive', 'effect')}
        rec['sources'] = _src(m['sources'], [m['actor']] + m['targets'], iso2)
        rec['notes'] = (m.get('notes', '') + f" | schema 3: {m['rid']}").strip(' |')
        moves.append(rec)
    g.record_moves(moves, BY)
    report['moves'] = len(moves)

    # ---------- edges ----------
    leads_of = {'INS:NATO': 'ACT:USA', 'INS:CSTO': 'ACT:RUS', 'INS:UNION_STATE': 'ACT:RUS', 'INS:ANZUS': 'ACT:USA',
                'INS:SHUSHA': 'ACT:TUR', 'INS:EAEU': 'ACT:RUS', 'INS:USMCA': 'ACT:USA'}
    edges, member_seen, measures = [], set(), []

    def member(actor, ins, e, role=''):
        if (actor, ins) in member_seen:
            return
        member_seen.add((actor, ins))
        props = {'role': role} if role else {}
        edges.append({'type': 'MEMBER_OF', 'from': actor, 'to': ins, 'props': props, 'observed': e['valid_from'],
                      'sources': _src(e['sources'], [actor, e['to'], e['from']], iso2), 'by': e.get('by') if e.get('by', '').startswith('MV-') else BY,
                      'notes': (e.get('notes', '') + f" | schema 3: {e['rid']}").strip(' |')})

    for e in old_edges:
        if e['op'] != 'assert':
            raise GraphError(f"schema-3 record {e['rid']} is not an assert: extend the migration")
        t, frm, to = e['type'], e['from'], e['to']
        ins = (e.get('props') or {}).get('instrument', '')
        if t == 'ARMS_SUPPLY':
            measures.append({'metric': 'arms_import_share', 'subject': frm, 'object': to,
                             'period': e['props'].get('period', '2021-2025'), 'value': float(e['props']['share']),
                             'sources': _src(e['sources'], [frm, to], iso2),
                             'notes': (e.get('notes', '') + f" | schema 3: {e['rid']}").strip(' |')})
        elif t == 'DESIGNATED_PARTNER':
            member(to, 'INS:US_MNNA', e, 'designated')
        elif t in ('DEFENCE_TREATY', 'CUSTOMS_UNION', 'FREE_TRADE'):
            if not ins:
                ins = 'INS:' + BILATERAL[frozenset({frm[4:], to[4:]})][0]
                member(frm, ins, e)
                member(to, ins, e)
            else:
                member(leads_of.get(ins, frm), ins, e)
                member(to, ins, e)
        elif t == 'FORCES_PRESENCE' and frm == 'ACT:IRN':
            code = PROXIES[to[4:]][0]
            base = {'observed': e['valid_from'], 'by': BY, 'sources': _src(e['sources'], [frm, to], iso2)}
            note = (e.get('notes', '') + f" | schema 3: {e['rid']}").strip(' |')
            edges.append(dict(base, type='PROXY_SUPPORT', **{'from': frm, 'to': f'ACT:{code}'}, notes=note))
            edges.append(dict(base, type='FORCES_PRESENCE', **{'from': f'ACT:{code}', 'to': to}, notes=note))
            if code == 'HOUTHIS':
                edges.append(dict(base, type='CONTROLS', **{'from': f'ACT:{code}', 'to': to}, props={'extent': 'partial'},
                                  notes='the Houthis hold Sanaa, the capital | ' + note))
        elif t in ('FORCES_PRESENCE', 'TRAINING_MISSION', 'JOINT_EXERCISE'):
            edges.append({'type': t, 'from': frm, 'to': to, 'props': {}, 'observed': e['valid_from'],
                          'sources': _src(e['sources'], [frm, to], iso2), 'by': BY,
                          'notes': (e.get('notes', '') + f" | schema 3: {e['rid']}").strip(' |')})
        else:
            raise GraphError(f"schema-3 edge type {t} ({e['rid']}) has no mapping: extend the migration")
    # EU membership: from the curated table (schema 3 kept it outside the graph)
    eu = os.path.join(ROOT, 'world_board', 'curated', 'eu_members.csv')
    if not os.path.exists(eu):  # frozen in world_board/legacy/ after the migration
        eu = os.path.join(ROOT, 'world_board', 'legacy', 'eu_members.csv')
    with open(eu, encoding='utf-8-sig', newline='') as f:
        for r in csv.DictReader(f, delimiter=';'):
            edges.append({'type': 'MEMBER_OF', 'from': f"ACT:{r['iso3']}", 'to': 'ACT:EU', 'props': {},
                          'observed': r['checked'], 'by': BY, 'notes': 'from world_board/curated/eu_members.csv',
                          'sources': _src([{'url': r['source_url']}], [f"ACT:{r['iso3']}", 'ACT:EU'], iso2)})
    g.assert_edges(edges, BY)
    report['edges'] = len(edges)

    # ---------- measures ----------
    old_measures = load_legacy_measures()
    keep = []
    for m in old_measures:
        if m['metric'] == 'trade_exposure':
            continue
        rec = {k: m[k] for k in ('metric', 'subject', 'period', 'value') if k in m}
        for k in ('object', 'channel', 'props', 'dataset', 'notes'):
            if m.get(k):
                rec[k] = m[k]
        if m.get('sources'):
            rec['sources'] = _src(m['sources'], [m['subject']], iso2)
        keep.append(rec)
    from tools.ingest import comtrade
    trade = comtrade.records(2023)
    from tools.ingest import datasets
    datasets.ensure_economies(g, [r[k][4:] for r in trade for k in ('subject', 'object')], BY)
    w = g.record_measures(keep + measures + trade, BY, skip_unchanged=False)
    report['measures'] = len(w)
    report['trade_value_usd'] = len(trade)
    report['arms_import_share'] = len(measures)
    with open(os.path.join(GRAPH, 'VERSION'), 'w') as f:
        f.write('4\n')
    return report


def load_legacy_measures():
    out = []
    with open(os.path.join(LEGACY, 'measures.jsonl'), encoding='utf-8') as f:
        for line in f:
            if line.strip():
                out.append(json.loads(line))
    return out
