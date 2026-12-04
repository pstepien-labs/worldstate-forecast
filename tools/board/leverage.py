"""Pairwise economic leverage from cached Comtrade data (spec §3.2).

L_c(A->B) = s_c(A,B) x d_c(B) x conc_c, where
  s   = A's share of B's imports in channel c (market channel: A's share of B's exports),
  d   = B's dependence on the channel: imports (exports for market) / GDP, divided by the 90th percentile across
        tiles and capped at 1,
  conc = 1 by default. The normalised Herfindahl index of world supply in the channel is still computed and
         stored, but it multiplies only when weights.csv sets use_concentration = 1: as a constant per channel it
         acted as a hidden channel weight (technology and materials about 3x energy and markets) and put Japan,
         Korea, Australia and the UK in a locked China camp and Mexico in no camp (dry run 03.12.2026).
The criticality k_c and the concentration switch are rules: build.py applies them from world_board/weights.csv.
Framework 3.3.0: the result is recorded in the world graph as `trade_exposure` measures (s x d per supplier, tile,
channel and year; share, dependence and the raw concentration in props). A recomputation of the same year appends
only changed values and retracts pairs that dropped out; a new year adds a new matrix.
"""
from collections import defaultdict

from .common import CHANNELS
from .fetch import comtrade_codes, trade_rows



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


def compute(year=2023, min_leverage=1e-5, by='board-leverage'):
    from datetime import date

    from tools.graph import datasets
    from tools.graph.derive import strength_at
    from tools.graph.store import Graph
    m49 = comtrade_codes()
    m49[490] = 'TWN'  # Comtrade "Other Asia, nes" is Taiwan
    # GDP: the latest figure in the graph (as the former structural.csv did)
    gdp = {iso: float(d['gdp_usd']) for iso, d in strength_at(date.today().isoformat()).items() if d.get('gdp_usd')}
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
        dep_raw = {b: sum(d.values()) / gdp[b] for b, d in data.items() if gdp.get(b)}
        p90 = _p90(dep_raw.values())
        coverage[ch] = {'reporters': len(data), 'with_gdp': len(dep_raw), 'world_hhi_norm': round(conc_raw, 4)}
        for b, d in data.items():
            tot = sum(d.values())
            if not tot or b not in dep_raw:
                continue
            dep = min(1.0, dep_raw[b] / p90) if p90 else 0.0
            for a, v in d.items():
                s = v / tot
                exp = s * dep
                if exp >= min_leverage:
                    out.append({'metric': 'trade_exposure', 'subject': f'ACT:{a}', 'object': f'ACT:{b}', 'channel': ch,
                                'period': str(year), 'value': round(exp, 6), 'dataset': 'DS:UN_COMTRADE',
                                'props': {'share': round(s, 4), 'dependence': round(dep, 4), 'concentration': round(conc_raw, 4)}})
    g = datasets.ensure(Graph(), by)
    datasets.ensure_economies(g, [r[k][4:] for r in out for k in ('subject', 'object')], by)
    written = g.record_measures(out, by)
    keep = {(r['subject'], r['object'], r['channel']) for r in out}
    gone = [{'op': 'retract', 'key': k, 'notes': f'not in the {year} recomputation'}
            for k, r in g.current_measures().items()
            if r['metric'] == 'trade_exposure' and r['period'] == str(year) and (r['subject'], r['object'], r['channel']) not in keep]
    if gone:
        g.record_measures(gone, by)
    coverage['written'], coverage['retracted'] = len(written), len(gone)
    return out, coverage
