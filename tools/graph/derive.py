"""Ties for the board from the graph at a date (methodology v2.0 §3, §15): edge -> (tile, player, indicator)."""
from collections import defaultdict

from .schema import EDGE_TYPES
from .store import Graph


def code(node_id):
    return node_id.split(':', 1)[1]


def ties_at(dimension, valid_at, tile_ids, pts, graph=None, recorded_by=None):
    """tile -> {player: points}, (tile, player) -> {indicators}: the same shape as the curated-table reader it replaces."""
    g = graph or Graph()
    ties = defaultdict(lambda: defaultdict(float))
    flags = defaultdict(set)
    for r in g.state_at(valid_at, recorded_by):
        dim, ind, _binding, _f, _t = EDGE_TYPES[r['type']]
        if dim != dimension or ind not in pts:
            continue
        player, tile = code(r['from']), code(r['to'])
        if tile not in tile_ids or player == tile:
            continue
        v = float((r.get('props') or {}).get('share', 1.0)) if ind == 'arms' else 1.0
        if ind in flags[(tile, player)] and ind != 'arms':
            continue  # one treaty / one presence per pair counts once
        ties[tile][player] += pts[ind] * v
        flags[(tile, player)].add(ind)
    return ties, flags


def moves_since(edition, graph=None):
    """Moves recorded for editions after `edition`: list of event records."""
    g = graph or Graph()
    return [e for e in g.events_log if (e.get('edition') or '') > (edition or '')]


# ---------- measures (framework 3.3.0): strength and exposure as dated observations ----------
STRENGTH = ('gdp_usd', 'milex_usd', 'forces', 'population')


def strength_at(at, graph=None, recorded_by=None):
    """iso3 -> {metric: value, metric + '_year': period}, the latest figure per metric up to `at`
    (the shape of the former world_board/structural.csv)."""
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


def exposure_at(at, graph=None, recorded_by=None):
    """Trade exposure of the latest trade year up to `at`, one matrix from one year (never years mixed):
    rows {supplier, tile, channel, share, dependence, concentration, exposure, year}."""
    g = graph or Graph()
    recs = list(g.measures_at('trade_exposure', at, recorded_by).values())
    if not recs:
        return []
    year = max(r['period'] for r in recs)
    return [{'supplier': code(r['subject']), 'tile': code(r['object']), 'channel': r['channel'],
             'share': (r.get('props') or {}).get('share'), 'dependence': (r.get('props') or {}).get('dependence'),
             'concentration': (r.get('props') or {}).get('concentration', 1.0), 'exposure': float(r['value']),
             'year': year} for r in recs if r['period'] == year]
