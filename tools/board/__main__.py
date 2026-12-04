"""World Board command line (methodology v2.0). The board only reads the world graph; it never writes to it.

  python3 -m tools.board build --edition NN  compute the board for an edition (append-only snapshot), board_latest.json
  python3 -m tools.board maps --edition NN   SVG maps -> world_board/maps/
  python3 -m tools.board status             coverage: tiles with ties, strength, trade flows, last snapshot
  python3 -m tools.board check              the rule tables (instrument leads) and the whole world graph re-validated
Data into the graph: python3 -m tools.ingest (datasets), python3 -m tools.graph claim / promote (researched facts).
"""
import argparse
import json
import sys
from collections import Counter

from . import build, maps
from .common import read_csv, wb_path


def cmd_status(_):
    from tools.graph.reads import nuclear_at, projection_at, strength_at
    from tools.graph.store import Graph

    from .leverage import exposure_at
    tl = build.tiles()
    ids = {r['iso3'] for r in tl}
    at = build.state_date()
    sec, _f = build.security_ties(ids)
    eco, _e = build.economic_ties(ids)
    g = Graph()
    now_ = g.state_at(at)
    print(f'tiles: {len(ids)} · state date {at}')
    print(f"graph relations active: {len(now_)} ({dict(Counter(r['type'] for r in now_))})")
    print(f'tiles with any security tie: {sum(1 for t in ids if sec.get(t))} · with any economic alignment tie: '
          f'{sum(1 for t in ids if eco.get(t))}')
    st = strength_at(at)
    ex = exposure_at(at)
    print(f"strength (graph measures): GDP for {sum(1 for t in ids if st.get(t, {}).get('gdp_usd'))} tiles, military spending for "
          f"{sum(1 for t in ids if st.get(t, {}).get('milex_usd'))}, forces for {sum(1 for t in ids if st.get(t, {}).get('forces'))}")
    print(f"nuclear-armed: {len(nuclear_at(at))} · power projection rows: {len(projection_at(at))} · trade exposure: "
          f"{len(ex)} pairs (year {ex[0]['year'] if ex else '-'}) · moves (graph): {len(g.moves())}")
    last, _p = build.previous_snapshot()
    print(f'last board snapshot: edition {last}')
    return 0


def cmd_check(_):
    from tools.graph.store import Graph
    g = Graph()
    nodes = g.nodes()
    bad = []
    for i, r in enumerate(read_csv(wb_path('instrument_leads.csv')), 2):
        if r['instrument'] not in nodes or nodes[r['instrument']]['type'] != 'instrument':
            bad.append(f"instrument_leads.csv:{i} {r['instrument']} is not an instrument node of the graph")
        if r.get('lead') not in nodes:
            bad.append(f"instrument_leads.csv:{i} lead {r.get('lead')} is not a node of the graph")
        if not (r.get('source_url') or '').startswith('http'):
            bad.append(f'instrument_leads.csv:{i} no source URL')
    bad += ['graph: ' + p for p in g.check()]
    print('\n'.join(bad) or 'rule tables OK · graph OK')
    return 1 if bad else 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog='python3 -m tools.board')
    ap.add_argument('cmd', choices=['build', 'maps', 'status', 'check'])
    ap.add_argument('--edition')
    a = ap.parse_args(argv)
    if a.cmd == 'build':
        if not a.edition:
            sys.exit('--edition NN required')
        rows, sb = build.run(a.edition.zfill(2))
        print(json.dumps({k: v for k, v in sb.items() if k in ('security', 'economic')}, indent=1)[:3000])
    elif a.cmd == 'maps':
        if not a.edition:
            sys.exit('--edition NN required')
        print('\n'.join(maps.write_maps(a.edition.zfill(2))))
    elif a.cmd == 'status':
        return cmd_status(a)
    elif a.cmd == 'check':
        return cmd_check(a)
    return 0


if __name__ == '__main__':
    sys.exit(main())
