"""World graph command line (methodology v2.0 §15). The only way stages write to the graph.

  python3 -m tools.graph add-node --id INS:SALDA --kind instrument:defence_treaty --name "..." [--lead SAU] --by BB-06-G2
  python3 -m tools.graph assert-edge --type DEFENCE_TREATY --from USA --to POL --valid-from 1999-03-12 \\
          --source URL [--publisher P --perspective W|A|T --rating A1] [--source URL2 ...] [--instrument NATO] \\
          [--share 0.44 --period 2021-2025] [--confidence high] --by BB-06-G1|MV-06-G1-01 [--notes "..."]
  python3 -m tools.graph end-edge --key E:FORCES_PRESENCE:ACT:FRA:ACT:TCD --valid-to 2025-01-31 --source URL --by MV-06-G3-02
  python3 -m tools.graph retract --key E:... --notes "why the record was wrong" --by BB-06-G1
  python3 -m tools.graph record-move --id MV-06-G1-01 --edition 06 --date 2026-12-10 --actor RUS --targets MLI[,BFA] \\
          --type Presence --dimension security --status executed [--decisive] --effect "..." --source URL [--source URL2]
  python3 -m tools.graph ties --tile POL [--at 2026-12-17]     active ties of a tile, with keys and sources
  python3 -m tools.graph check                                  re-validate every record (must print "graph OK")
  python3 -m tools.graph index                                  rebuild the SQLite index data/graph/index.sqlite
  python3 -m tools.graph sql "SELECT ..."                       read-only query on the index
  python3 -m tools.graph stats
Actor codes: ISO3 (USA), EU, or a node code (HOUTHIS). Edge types: python3 -m tools.graph types
"""
import argparse
import json
import os
import sqlite3
import sys
from collections import Counter
from datetime import date

from .schema import EDGE_TYPES, EVENT_TYPES, NODE_TYPES
from .store import ROOT, Graph, GraphError

INDEX = os.path.join(ROOT, 'data', 'graph', 'index.sqlite')


def act(c):
    return c if ':' in c else 'ACT:' + c


def ins(c):
    return c if ':' in c else 'INS:' + c


def sources(a):
    out = []
    for i, u in enumerate(a.source or []):
        out.append({'url': u, 'publisher': (a.publisher or [''] * 99)[i] if a.publisher and i < len(a.publisher) else '',
                    'perspective': a.perspective[i] if a.perspective and i < len(a.perspective) else '',
                    'rating': a.rating[i] if a.rating and i < len(a.rating) else ''})
    return out


def build_index(g):
    os.makedirs(os.path.dirname(INDEX), exist_ok=True)
    tmp = INDEX + '.tmp'
    if os.path.exists(tmp):
        os.remove(tmp)
    con = sqlite3.connect(tmp)
    con.executescript('''
      CREATE TABLE nodes (id TEXT PRIMARY KEY, type TEXT, kind TEXT, name TEXT, props TEXT);
      CREATE TABLE edge_records (rid TEXT PRIMARY KEY, op TEXT, key TEXT, type TEXT, frm TEXT, too TEXT, props TEXT,
                                 valid_from TEXT, valid_to TEXT, recorded_at TEXT, sources TEXT, by_ TEXT, notes TEXT);
      CREATE TABLE edges_now (key TEXT PRIMARY KEY, type TEXT, dimension TEXT, indicator TEXT, frm TEXT, too TEXT,
                              props TEXT, valid_from TEXT, valid_to TEXT, sources TEXT, by_ TEXT);
      CREATE TABLE moves (id TEXT PRIMARY KEY, edition TEXT, date TEXT, actor TEXT, targets TEXT, type TEXT,
                          dimension TEXT, status TEXT, decisive INTEGER, effect TEXT, sources TEXT);''')
    for n in g.nodes().values():
        con.execute('INSERT INTO nodes VALUES (?,?,?,?,?)', (n['id'], n['type'], n['kind'], n['name'], json.dumps(n.get('props', {}))))
    for r in g.edges_log:
        con.execute('INSERT INTO edge_records VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)',
                    (r['rid'], r['op'], r['key'], r.get('type'), r.get('from'), r.get('to'), json.dumps(r.get('props', {})),
                     r.get('valid_from', ''), r.get('valid_to', ''), r['recorded_at'], json.dumps(r.get('sources', [])),
                     r.get('by', ''), r.get('notes', '')))
    for r in g.state_at(date.today().isoformat()):
        dim, ind, *_ = EDGE_TYPES[r['type']]
        con.execute('INSERT INTO edges_now VALUES (?,?,?,?,?,?,?,?,?,?,?)',
                    (r['key'], r['type'], dim, ind, r['from'], r['to'], json.dumps(r.get('props', {})), r['valid_from'],
                     r.get('valid_to', ''), json.dumps(r.get('sources', [])), r.get('by', '')))
    for m in g.events_log:
        con.execute('INSERT INTO moves VALUES (?,?,?,?,?,?,?,?,?,?,?)',
                    (m['id'], m.get('edition', ''), m['date'], m['actor'], ','.join(m['targets']), m['type'],
                     m.get('dimension', ''), m.get('status', ''), int(bool(m.get('decisive'))), m.get('effect', ''),
                     json.dumps(m.get('sources', []))))
    con.commit()
    con.close()
    os.replace(tmp, INDEX)
    return INDEX


def main(argv=None):
    ap = argparse.ArgumentParser(prog='python3 -m tools.graph')
    sub = ap.add_subparsers(dest='cmd', required=True)
    n = sub.add_parser('add-node')
    n.add_argument('--id', required=True)
    n.add_argument('--kind', required=True, help='type:kind, e.g. instrument:defence_treaty, actor:armed_group, facility:base')
    n.add_argument('--name', required=True)
    n.add_argument('--lead')
    n.add_argument('--host', help='facility: the tile it is in (ISO3)')
    n.add_argument('--by', required=True)
    e = sub.add_parser('assert-edge')
    for x in ('--type', '--from', '--to', '--valid-from', '--by'):
        e.add_argument(x, required=True)
    for x in ('--instrument', '--share', '--period', '--confidence', '--notes', '--qualifier', '--valid-to'):
        e.add_argument(x)
    for p in (e,):
        p.add_argument('--source', action='append', required=True)
        p.add_argument('--publisher', action='append')
        p.add_argument('--perspective', action='append')
        p.add_argument('--rating', action='append')
    en = sub.add_parser('end-edge')
    en.add_argument('--key', required=True)
    en.add_argument('--valid-to', required=True)
    en.add_argument('--source', action='append', required=True)
    en.add_argument('--publisher', action='append')
    en.add_argument('--perspective', action='append')
    en.add_argument('--rating', action='append')
    en.add_argument('--by', required=True)
    en.add_argument('--notes', default='')
    rt = sub.add_parser('retract')
    rt.add_argument('--key', required=True)
    rt.add_argument('--notes', required=True)
    rt.add_argument('--by', required=True)
    mv = sub.add_parser('record-move')
    for x in ('--id', '--edition', '--date', '--actor', '--type', '--dimension', '--status'):
        mv.add_argument(x, required=True)
    mv.add_argument('--targets', default='')
    mv.add_argument('--channel', default='')
    mv.add_argument('--decisive', action='store_true')
    mv.add_argument('--effect', default='')
    mv.add_argument('--notes', default='')
    mv.add_argument('--source', action='append', required=True)
    mv.add_argument('--publisher', action='append')
    mv.add_argument('--perspective', action='append')
    mv.add_argument('--rating', action='append')
    t = sub.add_parser('ties')
    t.add_argument('--tile', required=True)
    t.add_argument('--at', default=date.today().isoformat())
    sub.add_parser('check')
    sub.add_parser('index')
    q = sub.add_parser('sql')
    q.add_argument('query')
    sub.add_parser('stats')
    sub.add_parser('types')
    sub.add_parser('migrate')
    a = ap.parse_args(argv)
    g = Graph()
    try:
        if a.cmd == 'add-node':
            typ, kind = a.kind.split(':', 1)
            props = {}
            if a.lead:
                props['lead'] = act(a.lead)
            if a.host:
                props['host'] = act(a.host)
            print(g.add_nodes([{'id': a.id, 'type': typ, 'kind': kind, 'name': a.name, 'props': props}], a.by)[0]['rid'])
        elif a.cmd == 'assert-edge':
            props = {}
            if a.instrument:
                props['instrument'] = ins(a.instrument)
            if a.share:
                props['share'] = float(a.share)
            if a.period:
                props['period'] = a.period
            if a.qualifier:
                props['qualifier'] = a.qualifier
            r = g.assert_edges([{'type': a.type, 'from': act(getattr(a, 'from')), 'to': act(a.to), 'props': props,
                                 'valid_from': a.valid_from, 'valid_to': a.valid_to or '', 'sources': sources(a),
                                 'confidence': a.confidence or '', 'notes': a.notes or '', 'by': a.by}], a.by)[0]
            print(r['rid'], r['key'])
        elif a.cmd == 'end-edge':
            print(g.assert_edges([{'op': 'end', 'key': a.key, 'valid_to': a.valid_to, 'sources': sources(a),
                                   'notes': a.notes, 'by': a.by}], a.by)[0]['rid'])
        elif a.cmd == 'retract':
            print(g.assert_edges([{'op': 'retract', 'key': a.key, 'notes': a.notes, 'by': a.by}], a.by)[0]['rid'])
        elif a.cmd == 'record-move':
            targets = [act(x.strip()) for x in a.targets.split(',') if x.strip()]
            print(g.record_moves([{'id': a.id, 'edition': a.edition, 'date': a.date, 'actor': act(a.actor),
                                   'targets': targets, 'type': a.type, 'dimension': a.dimension, 'channel': a.channel,
                                   'status': a.status, 'decisive': a.decisive, 'effect': a.effect,
                                   'sources': sources(a), 'notes': a.notes}])[0]['rid'])
        elif a.cmd == 'ties':
            for r in sorted(g.state_at(a.at), key=lambda r: r['type']):
                if r['to'] == act(a.tile) or r['from'] == act(a.tile):
                    print(f"{r['type']:20} {r['from']:>9} -> {r['to']:<9} from {r['valid_from']} {json.dumps(r.get('props', {}))} "
                          f"{r['sources'][0]['url'][:70] if r.get('sources') else ''}  [{r['key']}]")
        elif a.cmd == 'check':
            problems = g.check()
            print('\n'.join(problems) or 'graph OK')
            return 1 if problems else 0
        elif a.cmd == 'index':
            print(build_index(g))
        elif a.cmd == 'sql':
            if not a.query.strip().lower().startswith(('select', 'with')):
                sys.exit('read-only: SELECT or WITH only')
            con = sqlite3.connect(f'file:{INDEX}?mode=ro', uri=True)
            for row in con.execute(a.query):
                print(' | '.join(str(x) for x in row))
        elif a.cmd == 'stats':
            now_ = g.state_at(date.today().isoformat())
            print(f"nodes {len(g.nodes())} ({Counter(x['type'] for x in g.nodes().values())}) · edge records {len(g.edges_log)} · "
                  f"active edges {len(now_)} ({Counter(r['type'] for r in now_)}) · moves {len(g.events_log)}")
        elif a.cmd == 'types':
            for k, v in EDGE_TYPES.items():
                print(f'{k:20} dimension={v[0]:9} indicator={v[1]:13} binding={v[2]}')
            print('node kinds:', {k: sorted(v) for k, v in NODE_TYPES.items()})
            print('move types:', sorted(EVENT_TYPES))
        elif a.cmd == 'migrate':
            from .migrate import run
            print('nodes, edge records, moves:', run())
    except GraphError as e:
        sys.exit(f'REFUSED: {e}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
