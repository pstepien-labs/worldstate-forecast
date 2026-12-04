"""UN Comtrade bilateral trade (cached downloads) -> raw graph measures `trade_value_usd`, one per partner, reporting
tile, channel and year. The board derives shares, dependence and leverage from these figures (tools/board/leverage.py):
a change of the leverage formula never rewrites the data."""
from collections import defaultdict

from tools.graph.store import Graph

from . import datasets
from .fetch import CHANNELS, comtrade_codes, trade_rows


def flows(year):
    """(channel, reporter, partner) -> value: imports (flow M) per channel, total exports (flow X) for the market."""
    m49 = comtrade_codes()
    m49[490] = 'TWN'  # Comtrade "Other Asia, nes" is Taiwan
    out = defaultdict(float)
    for ch, flow, rep, partner, _cmd, val in trade_rows(year):
        if partner == 0 or val <= 0 or ch not in CHANNELS:
            continue
        a = m49.get(partner)
        if not a or a == rep or not a.isalpha() or a.startswith('_'):  # 'areas not specified' and similar codes
            continue
        if (ch == 'market' and flow == 'X') or (ch != 'market' and flow == 'M'):
            out[(ch, rep, a)] += val
    return out


def records(year):
    return [{'metric': 'trade_value_usd', 'subject': f'ACT:{a}', 'object': f'ACT:{rep}', 'channel': ch,
             'period': str(year), 'value': round(v, 2), 'dataset': 'DS:UN_COMTRADE',
             'props': {'flow': 'X' if ch == 'market' else 'M'}}
            for (ch, rep, a), v in sorted(flows(year).items())]


def run(year=2023, by='ingest-comtrade'):
    """Record the year's flows: new or changed figures are appended; pairs gone from the data are retracted."""
    recs = records(year)
    g = datasets.ensure(Graph(), by)
    datasets.ensure_economies(g, [r[k][4:] for r in recs for k in ('subject', 'object')], by)
    written = g.record_measures(recs, by)
    keep = {(r['subject'], r['object'], r['channel']) for r in recs}
    gone = [{'op': 'retract', 'key': k, 'notes': f'not in the {year} Comtrade data any more'}
            for k, r in g.current_measures().items()
            if r['metric'] == 'trade_value_usd' and r['period'] == str(year)
            and (r['subject'], r.get('object', ''), r.get('channel', '')) not in keep]
    if gone:
        g.record_measures(gone, by)
    return {'pairs': len(recs), 'written': len(written), 'retracted': len(gone)}
