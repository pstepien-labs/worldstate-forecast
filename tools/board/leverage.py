"""Pairwise economic leverage from cached Comtrade data (spec §3.2).

L_c(A->B) = s_c(A,B) x d_c(B) x conc_c, where
  s   = A's share of B's imports in channel c (market channel: A's share of B's exports),
  d   = B's dependence on the channel: imports (exports for market) / GDP, divided by the 90th percentile across
        tiles and capped at 1,
  conc = 1 by default. The normalised Herfindahl index of world supply in the channel is still computed and
         stored, but it multiplies only when weights.csv sets use_concentration = 1: as a constant per channel it
         acted as a hidden channel weight (technology and materials about 3x energy and markets) and put Japan,
         Korea, Australia and the UK in a locked China camp and Mexico in no camp (dry run 03.12.2026).
The criticality k_c is applied in build.py from world_board/weights.csv.
"""
from collections import defaultdict

from .common import CHANNELS, params, read_csv, wb_path, write_csv
from .fetch import comtrade_codes, trade_rows

HDR = ['supplier', 'tile', 'channel', 'share', 'dependence', 'concentration', 'leverage', 'year', 'source']


def _p90(vals):
    v = sorted(x for x in vals if x > 0)
    return v[int(0.9 * (len(v) - 1))] if v else 1.0


def _hhi_norm(totals):
    tot = sum(totals.values())
    n = len([x for x in totals.values() if x > 0])
    if not tot or n < 2:
        return 1.0
    h = sum((x / tot) ** 2 for x in totals.values())
    return max(0.0, (h - 1 / n) / (1 - 1 / n))


def compute(year=2023, min_leverage=1e-5):
    m49 = comtrade_codes()
    m49[490] = 'TWN'  # Comtrade "Other Asia, nes" is Taiwan
    gdp = {}
    for r in read_csv(wb_path('structural.csv')):
        try:
            gdp[r['iso3']] = float(r['gdp_usd'])
        except (TypeError, ValueError):
            pass
    flows = defaultdict(lambda: defaultdict(lambda: defaultdict(float)))  # ch -> B -> A -> value
    for ch, flow, rep, partner, cmd, val in trade_rows(year):
        if partner == 0 or val <= 0:
            continue
        a = m49.get(partner)
        if not a or a == rep or not a.isalpha() or a.startswith('_'):  # 'areas not specified' and similar codes
            continue
        if (ch == 'market' and flow == 'X') or (ch != 'market' and flow == 'M'):
            flows[ch][rep][a] += val
    out, coverage = [], {}
    for ch in CHANNELS:
        data = flows.get(ch, {})
        supply = defaultdict(float)
        for b, d in data.items():
            for a, v in d.items():
                supply[a] += v
        conc_raw = _hhi_norm(supply)
        conc = conc_raw if params().get('use_concentration', 0) else 1.0
        dep_raw = {b: sum(d.values()) / gdp[b] for b, d in data.items() if gdp.get(b)}
        p90 = _p90(dep_raw.values())
        coverage[ch] = {'reporters': len(data), 'with_gdp': len(dep_raw), 'world_hhi_norm': round(conc_raw, 4), 'applied': conc}
        for b, d in data.items():
            tot = sum(d.values())
            if not tot or b not in dep_raw:
                continue
            dep = min(1.0, dep_raw[b] / p90) if p90 else 0.0
            for a, v in d.items():
                s = v / tot
                lev = s * dep * conc
                if lev >= min_leverage:
                    out.append({'supplier': a, 'tile': b, 'channel': ch, 'share': round(s, 4), 'dependence': round(dep, 4),
                                'concentration': round(conc_raw, 4), 'leverage': round(lev, 6), 'year': year,
                                'source': 'UN Comtrade data API, HS (importer-reported; market channel exporter-reported)'})
    write_csv(wb_path('leverage.csv'), HDR, out)
    return out, coverage
