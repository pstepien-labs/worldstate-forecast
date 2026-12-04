"""Ingest of structured datasets into the world graph (framework 4.0.0).

  python3 -m tools.ingest countries                 World Bank economies -> world_board/countries_base.csv
  python3 -m tools.ingest worldbank                 GDP, military spending, forces, population -> graph measures
  python3 -m tools.ingest comtrade-download [--year Y]   bilateral trade by channel (COMTRADE_API_KEY in .env; cached)
  python3 -m tools.ingest comtrade [--year Y]       cached trade -> graph measures trade_value_usd (raw flows)
"""
import argparse
import json
import os
import sys

from tools.harvester.config import load_env

from . import comtrade, fetch, worldbank


def main(argv=None):
    ap = argparse.ArgumentParser(prog='python3 -m tools.ingest')
    ap.add_argument('cmd', choices=['countries', 'worldbank', 'comtrade-download', 'comtrade'])
    ap.add_argument('--year', type=int, default=2023)
    a = ap.parse_args(argv)
    load_env()
    if a.cmd == 'countries':
        print(len(fetch.countries()), 'economies -> world_board/countries_base.csv')
    elif a.cmd == 'worldbank':
        print(len(worldbank.run()), 'new or changed World Bank observations recorded')
    elif a.cmd == 'comtrade-download':
        key = os.environ.get('COMTRADE_API_KEY', '')
        if not key:
            sys.exit('COMTRADE_API_KEY missing in .env (free key: https://comtradedeveloper.un.org/, product "comtrade - v1")')
        rep = fetch.read_json(fetch.raw_path('comtrade', 'Reporters.json'), {}) or {}
        code = {r['reporterCodeIsoAlpha3']: r['reporterCode'] for r in rep.get('results', []) if not r.get('isGroup')}
        code.setdefault('TWN', 490)
        import csv
        with open(fetch.COUNTRIES_BASE, encoding='utf-8-sig', newline='') as f:
            tiles = [r['iso3'] for r in csv.DictReader(f, delimiter=';')]
        print('calls:', fetch.trade_keyed([(t, code[t]) for t in tiles if t in code], key, year=a.year))
    elif a.cmd == 'comtrade':
        print(json.dumps(comtrade.run(a.year)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
