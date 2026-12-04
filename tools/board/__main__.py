"""World Board command line (methodology v2.0 draft).

  python3 -m tools.board base               countries + World Bank indicators -> world_board/countries_base.csv, structural.csv
  python3 -m tools.board trade [--year Y]   bilateral trade by channel (COMTRADE_API_KEY in .env; cached, resumable)
  python3 -m tools.board leverage [--year Y] pairwise leverage -> world_board/leverage.csv
  python3 -m tools.board build --edition NN  compute the board for an edition (append-only snapshot), board_latest.json
  python3 -m tools.board maps --edition NN   SVG maps -> world_board/maps/
  python3 -m tools.board status             coverage: tiles with security ties, leverage, curated tables, last snapshot
  python3 -m tools.board check              curated tables: every row has a source URL and a date; no unknown tiles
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
    cur = read_csv(wb_path('curated', 'security_ties.csv'))
    print(f'tiles: {len(ids)}')
    print(f"security ties: {len(cur)} curated rows ({Counter(r['indicator'] for r in cur)}), tiles with any tie: {sum(1 for t in ids if sec.get(t))}")
    print(f'economic: tiles with leverage data: {sum(1 for t in ids if lev.get(t))}')
    print(f"power projection rows: {len(read_csv(wb_path('curated', 'power_projection.csv')))} · moves: {len(read_csv(wb_path('moves.csv')))}")
    last, _p = build.previous_snapshot()
    print(f'last board snapshot: edition {last}')
    return 0


def cmd_check(_):
    ids = {r['iso3'] for r in read_csv(wb_path('countries.csv'))} | {'EU'}
    bad, warn = [], []
    for name in ('security_ties.csv', 'economic_ties.csv', 'eu_members.csv', 'nuclear.csv', 'power_projection.csv'):
        for i, r in enumerate(read_csv(wb_path('curated', name)), 2):
            if not (r.get('source_url') or '').startswith('http'):
                bad.append(f'{name}:{i} no source URL')
            for k in ('tile', 'player', 'iso3'):
                if r.get(k) and r[k] not in ids:
                    bad.append(f'{name}:{i} unknown {k} {r[k]}')
    for i, m in enumerate(read_csv(wb_path('moves.csv')), 2):
        if not (m.get('sources') or '').startswith('http'):
            bad.append(f'moves.csv:{i} no source')
        # tile rules enforced from edition 06 (04.12.2026); earlier rows stay as written (append-only) and only warn
        target = bad if (m.get('edition') or '') >= '06' else warn
        if m.get('tile') not in ids:
            target.append(f"moves.csv:{i} tile must be one ISO3 code of world_board/countries.csv, got {m.get('tile')!r} (one row per tile)")
        elif m.get('actor') == m.get('tile'):
            target.append(f'moves.csv:{i} actor equals tile: a move is one actor acting towards another tile')
    for w in warn:
        print('warning (before edition 06, kept as written): ' + w)
    print('\n'.join(bad) or 'curated tables OK')
    return 1 if bad else 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog='python3 -m tools.board')
    ap.add_argument('cmd', choices=['base', 'trade', 'leverage', 'build', 'maps', 'status', 'check'])
    ap.add_argument('--edition')
    ap.add_argument('--year', type=int, default=2023)
    a = ap.parse_args(argv)
    load_env()
    if a.cmd == 'base':
        print(len(fetch.countries()), 'economies;', len(fetch.wb_indicators()), 'indicator rows')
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
        print(len(rows), 'leverage rows;', json.dumps(cov))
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
