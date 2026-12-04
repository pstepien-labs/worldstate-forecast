"""Generic reads of the world graph at a date (no rules: views such as the World Board apply theirs on top)."""
from collections import defaultdict

from .store import Graph


def code(node_id):
    return node_id.split(':', 1)[1]


def moves_since(edition, graph=None):
    """Moves recorded by the sweeps of editions after `edition` (daily-refresh moves have no edition: use
    moves_between for a date window)."""
    g = graph or Graph()
    return [m for m in g.moves().values() if (m.get('edition') or '') > (edition or '')]


def moves_between(date_from, date_to, graph=None):
    """Moves whose act date is in (date_from, date_to]."""
    g = graph or Graph()
    return [m for m in g.moves().values() if date_from < m['date'] <= date_to]


STRENGTH = ('gdp_usd', 'milex_usd', 'forces', 'population')


def strength_at(at, graph=None, recorded_by=None):
    """iso3 -> {metric: value, metric + '_year': period}: the latest figure per metric up to `at`."""
    g = graph or Graph()
    out = defaultdict(dict)
    for m in STRENGTH:
        for r in g.measures_at(m, at, recorded_by).values():
            out[code(r['subject'])][m] = r['value']
            out[code(r['subject'])][m + '_year'] = r['period']
    return out


def nuclear_at(at, graph=None, recorded_by=None):
    g = graph or Graph()
    return {code(r['subject']) for r in g.measures_at('nuclear_armed', at, recorded_by).values() if float(r['value']) == 1}


def projection_at(at, graph=None, recorded_by=None):
    g = graph or Graph()
    return {code(r['subject']): float(r['value']) for r in g.measures_at('power_projection', at, recorded_by).values()}


def arms_shares_at(at, graph=None, recorded_by=None):
    """(supplier, recipient) -> share of the recipient's arms imports: the latest period up to `at`."""
    g = graph or Graph()
    return {(code(r['subject']), code(r['object'])): float(r['value'])
            for r in g.measures_at('arms_import_share', at, recorded_by).values()}


def trade_flows_at(at, graph=None, recorded_by=None):
    """Raw bilateral trade of the latest year up to `at`, one year only (never years mixed):
    rows {partner, tile, channel, flow, value, year}."""
    g = graph or Graph()
    recs = list(g.measures_at('trade_value_usd', at, recorded_by).values())
    if not recs:
        return []
    year = max(r['period'] for r in recs)
    return [{'partner': code(r['subject']), 'tile': code(r['object']), 'channel': r['channel'],
             'flow': (r.get('props') or {}).get('flow'), 'value': float(r['value']), 'year': year}
            for r in recs if r['period'] == year]
