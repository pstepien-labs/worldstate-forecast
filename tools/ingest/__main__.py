"""Ingest of structured datasets into the world graph (framework 4.0.0).

  python3 -m tools.ingest countries                 World Bank economies -> world_board/countries_base.csv
  python3 -m tools.ingest worldbank                 GDP, military spending, forces, population -> graph measures
  python3 -m tools.ingest comtrade-download [--year Y]   bilateral trade by channel (COMTRADE_API_KEY in .env; cached)
  python3 -m tools.ingest comtrade [--year Y]       cached trade -> graph measures trade_value_usd (raw flows)
  python3 -m tools.ingest wikidata                  who governs each country; memberships of organisations (reference)
  python3 -m tools.ingest ucdp [--version 261]      armed conflicts active in the latest UCDP year (reference)
  python3 -m tools.ingest eu-sanctions              EU and UN sanctions regimes against states and territories (official)
  python3 -m tools.ingest reference                 the three above, in that order
  python3 -m tools.ingest names                     country names in 6 more languages for news matching (Wikidata labels)
  python3 -m tools.ingest base-candidates           foreign bases from Wikidata as leads to verify, never as facts
"""
import argparse
import json
import os
import sys

from tools.harvester.config import load_env

from . import comtrade, fetch, worldbank


def main(argv=None):
    ap = argparse.ArgumentParser(prog='python3 -m tools.ingest')
    ap.add_argument('cmd', choices=['countries', 'worldbank', 'comtrade-download', 'comtrade', 'wikidata', 'ucdp',
                                    'eu-sanctions', 'reference', 'names', 'base-candidates'])
    ap.add_argument('--year', type=int, default=2023)
    ap.add_argument('--version', default='261')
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
        # current codes only: an expired code of the same country (USA 841, India 356, Belgium-Luxembourg 58) has no
        # recent data, and taking it silently left those countries without their own reports (found 04.12.2026)
        code = {r['reporterCodeIsoAlpha3']: r['reporterCode'] for r in rep.get('results', [])
                if not r.get('isGroup') and not r.get('entryExpiredDate')}
        code.setdefault('TWN', 490)
        import csv
        with open(fetch.COUNTRIES_BASE, encoding='utf-8-sig', newline='') as f:
            tiles = [r['iso3'] for r in csv.DictReader(f, delimiter=';')]
        reporters = [(t, code[t]) for t in tiles if t in code]
        print('calls:', fetch.trade_keyed(reporters, key, year=a.year))
        have = {r[2] for r in fetch.trade_rows(a.year)}
        missing = [x for x in reporters if x[0] not in have]
        if missing:  # reporters the cached batches do not contain (e.g. a code fixed later): one extra batch
            print('missing reporters, fetched again:', [x[0] for x in missing])
            print('calls:', fetch.trade_keyed(missing, key, year=a.year, prefix='batch_fix_'))
    elif a.cmd == 'comtrade':
        print(json.dumps(comtrade.run(a.year)))
    if a.cmd in ('wikidata', 'reference'):
        from . import wikidata
        print('wikidata', json.dumps(wikidata.run(), ensure_ascii=False))
    if a.cmd in ('ucdp', 'reference'):
        from . import ucdp
        print('ucdp', json.dumps(ucdp.run(a.version), ensure_ascii=False))
    if a.cmd == 'names':
        from . import candidates
        print('country names written:', candidates.names())
    if a.cmd == 'base-candidates':
        from . import candidates
        print('base candidates written:', candidates.bases(), '-> data/refine/base_candidates.csv')
    if a.cmd in ('eu-sanctions', 'reference'):
        from . import eu_sanctions
        print('eu-sanctions', json.dumps(eu_sanctions.run(), ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
