"""Refinement command line (framework 4.0.0).

  python3 -m tools.refine plan [--days 2] [--lead-tiles 8] [--gap-tiles 4]   today's work list -> data/refine/leads/<date>.json
  python3 -m tools.refine card TILE [--date YYYY-MM-DD]                      the graph card of a tile and its lead items
  python3 -m tools.refine completeness [--at DATE] [--days 14] [--csv PATH]  per-country coverage of the world (audit)
  python3 -m tools.refine tiles [--date DATE]                                the day's work list, one "lead|gap ACT:XXX" per line
  python3 -m tools.refine summary --run G-DATE                               write staging/runs/<run>.md from the claims
Lead items are harvested headlines: local only (data/ is git-ignored), never published, never evidence.
"""
import argparse
import json
import os
import sys
from datetime import date, timedelta

from tools.graph import queries

from . import leads


def main(argv=None):
    ap = argparse.ArgumentParser(prog='python3 -m tools.refine')
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('plan')
    p.add_argument('--days', type=int, default=2, help='harvest window: today and the days before')
    from tools.autopilot import load_conf
    conf = load_conf()
    p.add_argument('--lead-tiles', type=int, default=int(conf.get('GRAPH_REFRESH_LEAD_TILES') or 8))
    p.add_argument('--gap-tiles', type=int, default=int(conf.get('GRAPH_REFRESH_GAP_TILES') or 4))
    cp = sub.add_parser('completeness')
    cp.add_argument('--at', default=date.today().isoformat())
    cp.add_argument('--days', type=int, default=14, help='harvest window for visibility (0 = skip)')
    cp.add_argument('--csv')
    cp.add_argument('--publish', action='store_true',
                    help='write docs/data/coverage_world_<date>.csv and the maps in docs/coverage/ (the site shows the newest)')
    tl = sub.add_parser('tiles')
    tl.add_argument('--date', default=date.today().isoformat())
    sm = sub.add_parser('summary')
    sm.add_argument('--run', required=True)
    c = sub.add_parser('card')
    c.add_argument('tile')
    c.add_argument('--date', default=date.today().isoformat())
    a = ap.parse_args(argv)
    if a.cmd == 'plan':
        today = date.today()
        pl = leads.plan((today - timedelta(days=a.days - 1)).isoformat(), today.isoformat(), a.lead_tiles, a.gap_tiles)
        path = leads.write(pl, today.isoformat())
        print(f"window {pl['window'][0]}..{pl['window'][1]} -> {path}")
        print('lead tiles (score = log(1 + lead items) x staleness):')
        for r in pl['leads']:
            print(f"  {r['tile']:9} {r['name'][:30]:30} score {r['score']:6} items {r['n_items']:4} last reviewed {r['last_reviewed'] or 'never'}")
        print('gap tiles (never or longest unreviewed):')
        for r in pl['gaps']:
            print(f"  {r['tile']:9} {r['name'][:30]:30} last reviewed {r['last_reviewed'] or 'never'}")
    elif a.cmd == 'tiles':
        path = os.path.join(leads.OUT, f'{a.date}.json')
        if not os.path.exists(path):
            sys.exit(f'no plan for {a.date}: run python3 -m tools.refine plan first')
        pl = json.load(open(path, encoding='utf-8'))
        for r in pl['leads']:
            print('lead', r['tile'])
        for r in pl['gaps']:
            print('gap', r['tile'])
    elif a.cmd == 'summary':
        from . import summary
        print(summary.write(a.run))
    elif a.cmd == 'completeness':
        from . import completeness as cm
        rows = cm.audit(a.at, a.days)
        if a.csv:
            print('written', cm.write_csv(rows, a.csv))
        if a.publish:
            from tools.graph.store import ROOT
            print('written', cm.write_csv(rows, os.path.join(ROOT, 'docs', 'data', f'coverage_world_{a.at}.csv')))
            print('written', ', '.join(cm.write_maps(rows, a.at)))
        countries = [r for r in rows if r['node'].startswith('ACT:')]
        print(f"{len(countries)} countries, {len(rows) - len(countries)} de facto entities; entities missing: "
              f"{[r['node'] for r in rows if r['entity'] == 'no'] or 'none'}; mean score {sum(r['score'] for r in countries) / len(countries):.0f}/100")
        for t, cnt in cm.summary(rows).items():
            print(f'  {t:20} ' + ', '.join(f'{k} {v}' for k, v in sorted(cnt.items(), key=lambda kv: -kv[1])))
    elif a.cmd == 'card':
        tile = a.tile if ':' in a.tile else 'ACT:' + a.tile
        print('\n'.join(queries.tile_card(tile)))
        path = os.path.join(leads.OUT, f'{a.date}.json')
        if os.path.exists(path):
            pl = json.load(open(path, encoding='utf-8'))
            for r in pl['leads']:
                if r['tile'] == tile:
                    print(f"\n## lead items ({r['n_items']}, newest {len(r['items'])}) — leads, not evidence")
                    for it in r['items']:
                        print(f"  {it['id']} {it['published'][:10]} [{it['source_name']}, {it['role']}, {it['country']}] {it['title'][:110]}  {it['url']}")
    return 0


if __name__ == '__main__':
    sys.exit(main())
