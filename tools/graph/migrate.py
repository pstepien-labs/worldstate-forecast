"""One-time migration (04.12.2026) of the World Board tables into the graph: actors from countries.csv, instruments
named in the notes, edges from curated/security_ties.csv and economic_ties.csv, moves from moves.csv.
The old tables are frozen afterwards (world_board/curated/legacy/); the graph is the source of truth."""
import re

from tools.board.common import read_csv, wb_path

from .schema import INDICATOR_TO_EDGE, edge_key, node_id
from .store import Graph, GraphError

BY = 'migration-2026-12-04'
INSTRUMENTS = [  # (code, kind, name, lead, keyword in notes)
    ('NATO', 'defence_treaty', 'North Atlantic Treaty (NATO)', 'USA', 'NATO'),
    ('CSTO', 'defence_treaty', 'Collective Security Treaty Organization', 'RUS', 'CSTO'),
    ('UNION_STATE', 'defence_treaty', 'Union State of Russia and Belarus', 'RUS', 'Union State'),
    ('ANZUS', 'defence_treaty', 'ANZUS Treaty', 'USA', 'ANZUS'),
    ('SHUSHA', 'defence_treaty', 'Shusha Declaration (Türkiye-Azerbaijan)', 'TUR', 'Shusha'),
    ('US_MNNA', 'partnership', 'US Major Non-NATO Ally designation', 'USA', 'Non-NATO'),
    ('EAEU', 'customs_union', 'Eurasian Economic Union', 'RUS', 'Eurasian Economic Union'),
    ('USMCA', 'fta', 'United States-Mexico-Canada Agreement', 'USA', 'USMCA'),
]
NON_STATE = {'Houthis': ('HOUTHIS', 'armed_group', 'Ansar Allah (Houthis)')}


def _date(s):
    s = (s or '').strip()
    if re.match(r'^\d{4}-\d{2}-\d{2}$', s):
        return s
    m = re.match(r'^(\d{4})', s)
    return f'{m.group(1)}-01-01' if m else '2026-12-04'


def run():
    g = Graph()
    if g.nodes_log or g.edges_log or g.events_log:
        raise GraphError('the graph is not empty; the migration runs once')
    countries = read_csv(wb_path('countries.csv'))
    nodes = [{'id': node_id('actor', r['iso3']), 'type': 'actor', 'kind': 'state', 'name': r['name'],
              'props': {'tile': r.get('tile', 'Y') == 'Y', 'region': r.get('region', '')}} for r in countries]
    nodes.append({'id': 'ACT:EU', 'type': 'actor', 'kind': 'eu', 'name': 'European Union',
                  'props': {'members': sorted(x['iso3'] for x in read_csv(wb_path('curated', 'eu_members.csv')))}})
    for code_, kind, name in NON_STATE.values():
        nodes.append({'id': node_id('actor', code_), 'type': 'actor', 'kind': kind, 'name': name, 'props': {}})
    for code_, kind, name, lead, _kw in INSTRUMENTS:
        nodes.append({'id': node_id('instrument', code_), 'type': 'instrument', 'kind': kind, 'name': name,
                      'props': {'lead': node_id('actor', lead)}})
    g.add_nodes(nodes, BY)

    def instrument_for(notes):
        for code_, _k, _n, _l, kw in INSTRUMENTS:
            if kw in (notes or ''):
                return node_id('instrument', code_)
        return ''

    recs = []
    for fname in ('security_ties.csv', 'economic_ties.csv'):
        for r in read_csv(wb_path('curated', fname)):
            if r.get('verified', 'Y').upper() != 'Y':
                continue
            etype = INDICATOR_TO_EDGE[r['indicator']]
            frm, to = node_id('actor', r['player']), node_id('actor', r['tile'])
            key = edge_key(etype, frm, to)
            src = [{'url': r['source_url'], 'publisher': '', 'perspective': '', 'rating': ''}]
            try:
                value = float(r.get('value') or 1)
            except ValueError:
                value = 1.0
            if value <= 0:
                recs.append({'op': 'end', 'key': key, 'valid_to': _date(r['date']), 'sources': src, 'notes': r.get('notes', '')})
                continue
            props = {}
            if r['indicator'] == 'arms':
                props = {'share': value, 'period': r['date']}
            ins = instrument_for(r.get('notes'))
            if ins:
                props['instrument'] = ins
            recs.append({'type': etype, 'from': frm, 'to': to, 'key': key, 'props': props,
                         'valid_from': _date(r['date']), 'sources': src, 'notes': r.get('notes', '')})
    # one assert per key (the tables could repeat a pair): keep the last row per key, as the old reader did
    last = {}
    for i, r in enumerate(recs):
        last[r['key']] = i
    g.assert_edges([r for i, r in enumerate(recs) if last[r['key']] == i and r.get('op', 'assert') == 'assert'], BY)

    ids = {r['iso3'] for r in countries}
    moves = []
    for m in read_csv(wb_path('moves.csv')):
        actor = NON_STATE.get(m['actor'], (m['actor'],))[0]
        targets = [t for t in re.findall(r'\b[A-Z]{3}\b', m['tile']) if t in ids]
        mtype = m['type'] if targets and m['tile'] != m['actor'] else 'Signal'
        if mtype == 'Signal':
            targets = []
        moves.append({'id': m['id'], 'edition': m['edition'], 'date': m['date'], 'actor': node_id('actor', actor),
                      'targets': [node_id('actor', t) for t in targets if t != actor], 'type': mtype,
                      'dimension': m['dimension'], 'channel': m.get('channel', ''), 'status': m['status'],
                      'decisive': m.get('decisive', '').upper() == 'Y', 'effect': m.get('effect', ''),
                      'sources': [{'url': u.strip(), 'publisher': '', 'perspective': '', 'rating': ''}
                                  for u in m['sources'].split('|') if u.strip().startswith('http')],
                      'notes': (m.get('notes', '') + (' | migrated as Signal: not a move between two tiles' if mtype == 'Signal' else '')).strip(' |')})
    g.record_moves(moves)
    return len(nodes), len(g.edges_log), len(moves)
