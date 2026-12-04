"""Pairwise trade exposure, derived from the raw trade flows in the world graph (methodology v2.0 §3.2).

E_c(A->B) = s_c(A,B) x d_c(B) [x conc_c], where
  s    = A's share of B's imports in channel c (market channel: A's share of B's exports), from `trade_value_usd`;
  d    = B's dependence on the channel: its imports (market: exports) in c divided by its GDP, divided by the 90th
         percentile of that ratio across reporting tiles and capped at 1;
  conc = the normalised Herfindahl index of world supply in the channel, applied only when weights.csv sets
         use_concentration = 1 (as one constant per channel it acted as a hidden channel weight; dry run 03.12.2026).
Pairs below `min_exposure` are left out. The criticality k_c is applied by build.leverage(). All of this is a rule
of the board: the graph holds only the flows and GDP, so the formula can change without touching the data.
"""
from collections import defaultdict

from tools.graph.reads import strength_at, trade_flows_at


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


def exposure_at(at, min_exposure=1e-5, graph=None, recorded_by=None):
    """Rows {supplier, tile, channel, share, dependence, concentration, exposure, year} for the latest trade year up
    to `at`, with GDP as of `at`."""
    flows = defaultdict(lambda: defaultdict(dict))  # channel -> tile -> partner -> value
    year = ''
    for r in trade_flows_at(at, graph, recorded_by):
        flows[r['channel']][r['tile']][r['partner']] = r['value']
        year = r['year']
    gdp = {iso: float(d['gdp_usd']) for iso, d in strength_at(at, graph, recorded_by).items() if d.get('gdp_usd')}
    out = []
    for ch in sorted(flows):
        data = flows[ch]
        supply = defaultdict(float)
        for d in data.values():
            for a, v in d.items():
                supply[a] += v
        conc = _hhi_norm(supply)
        dep_raw = {b: sum(d.values()) / gdp[b] for b, d in data.items() if gdp.get(b)}
        p90 = _p90(dep_raw.values())
        for b, d in data.items():
            tot = sum(d.values())
            if not tot or b not in dep_raw:
                continue
            dep = min(1.0, dep_raw[b] / p90) if p90 else 0.0
            for a, v in d.items():
                s = v / tot
                e = s * dep
                if e >= min_exposure:
                    out.append({'supplier': a, 'tile': b, 'channel': ch, 'share': s, 'dependence': dep,
                                'concentration': conc, 'exposure': e, 'year': year})
    return out
