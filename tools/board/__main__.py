"""World Board command line (methodology v2.0 draft).

  python3 -m tools.board base               countries -> world_board/countries_base.csv; World Bank indicators -> graph measures
  python3 -m tools.board trade [--year Y]   bilateral trade by channel (COMTRADE_API_KEY in .env; cached, resumable)
  python3 -m tools.board leverage [--year Y] pairwise trade exposure -> graph measures (trade_exposure)
  python3 -m tools.board build --edition NN  compute the board for an edition (append-only snapshot), board_latest.json
  python3 -m tools.board maps --edition NN   SVG maps -> world_board/maps/
  python3 -m tools.board status             coverage: tiles with security ties, leverage, curated tables, last snapshot
  python3 -m tools.board check              curated table (EU members) and the whole world graph re-validated
"""
import argparse
import json
import os
import sys
from collections import Counter

from tools.harvester.config import load_env

from . import build, fetch, leverage, maps
from .common import read_csv, read_json, raw_path, wb_path


def cmd_status(_):
    tl = build.tiles()
    ids = {r['iso3'] for r in tl}
    sec, _f = build.security_ties(ids)
    lev = build.leverage(ids)
    from tools.graph.schema import EDGE_TYPES
    from tools.graph.store import Graph
    g = Graph()
    now_ = g.state_at(build.state_date())
    print(f'tiles: {len(ids)} · state date {build.state_date()}')
    print(f"graph edges active: {len(now_)} ({Counter(EDGE_TYPES[r['type']][1] for r in now_)}), "
          f"tiles with any security tie: {sum(1 for t in ids if sec.get(t))}")
    print(f'leverage: tiles with trade data: {sum(1 for t in ids if lev.get(t))}')
    from tools.graph.derive import exposure_at, nuclear_at, projection_at, strength_at
    at = build.state_date()
    st = strength_at(at)
    ex = exposure_at(at)
    print(f"strength (graph measures): GDP for {sum(1 for t in ids if st.get(t, {}).get('gdp_usd'))} tiles, military spending for "
          f"{sum(1 for t in ids if st.get(t, {}).get('milex_usd'))}, forces for {sum(1 for t in ids if st.get(t, {}).get('forces'))}")
    print(f"nuclear-armed: {len(nuclear_at(at))} · power projection rows: {len(projection_at(at))} · trade exposure: "
          f"{len(ex)} pairs (year {ex[0]['year'] if ex else '-'}) · moves (graph): {len(g.events_log)}")
    last, _p = build.previous_snapshot()
    print(f'last board snapshot: edition {last}')
    return 0


def cmd_check(_):
    ids = {r['iso3'] for r in read_csv(wb_path('countries.csv'))} | {'EU'}
    bad = []
    for name in ('eu_members.csv',):
        for i, r in enumerate(read_csv(wb_path('curated', name)), 2):
            if not (r.get('source_url') or '').startswith('http'):
                bad.append(f'{name}:{i} no source URL')
            for k in ('tile', 'player', 'iso3'):
                if r.get(k) and r[k] not in ids:
                    bad.append(f'{name}:{i} unknown {k} {r[k]}')
    # ties and moves live in the world graph from 04.12.2026 (§15); the old tables are frozen
    from tools.graph.store import Graph
    bad += ['graph: ' + p for p in Graph().check()]
    print('\n'.join(bad) or 'curated tables OK · graph OK')
    return 1 if bad else 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog='python3 -m tools.board')
    ap.add_argument('cmd', choices=['base', 'trade', 'leverage', 'build', 'maps', 'status', 'check'])
    ap.add_argument('--edition')
    ap.add_argument('--year', type=int, default=2023)
    a = ap.parse_args(argv)
    load_env()
    if a.cmd == 'base':
        print(len(fetch.countries()), 'economies;', len(fetch.wb_indicators()), 'new or changed World Bank observations recorded')
    elif a.cmd == 'trade':
        key = os.environ.get('COMTRADE_API_KEY', '')
        if not key:
            sys.exit('COMTRADE_API_KEY missing in .env (free key: https://comtradedeveloper.un.org/, product "comtrade - v1")')
        rep = read_json(raw_path('comtrade', 'Reporters.json'), {}) or {}
        code = {r['reporterCodeIsoAlpha3']: r['reporterCode'] for r in rep.get('results', []) if not r.get('isGroup')}
        code.setdefault('TWN', 490)
        reporters = [(t['iso3'], code[t['iso3']]) for t in read_csv(wb_path('countries_base.csv')) if t['iso3'] in code]
        print('calls:', fetch.trade_keyed(reporters, key, year=a.year))
    elif a.cmd == 'leverage':
        rows, cov = leverage.compute(a.year)
        print(len(rows), 'trade exposure pairs;', json.dumps(cov))
    elif a.cmd == 'build':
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
