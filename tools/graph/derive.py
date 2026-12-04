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
