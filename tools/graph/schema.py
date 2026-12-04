"""World graph schema (methodology v2.0 §15, owner decision 04.12.2026).

Source of truth: append-only JSONL files in world_graph/ (nodes, edges, events, measures). Every edge record is a
timed, sourced assertion; every measure is a dated observation (a player's strength, a pair's trade exposure) taken
from a dataset or a sourced fact. A refresh adds records, it never replaces them. The board is a query over the
graph at a date (framework 3.3.0: strength and leverage inputs moved into the graph).
"""

NODE_TYPES = {
    'actor': {'state', 'eu', 'organisation', 'armed_group', 'economy'},  # economy: in trade/statistics data, not a tile
    'instrument': {'defence_treaty', 'customs_union', 'fta', 'sanctions_regime', 'currency_arrangement',
                   'bloc', 'payment_system', 'base_agreement', 'partnership'},
    'facility': {'base', 'port', 'pipeline', 'cable', 'mine', 'other'},
    'dataset': {'statistics', 'trade', 'reference'},  # where measures come from (url, publisher, licence in props)
}

# measure metric -> (dimension, needs an object node, unit, period format 'year' or 'date')
# Values are facts or plain transformations of facts; rule weights (k_c, concentration, points) stay in weights.csv
# and are applied by the board build.
METRICS = {
    'gdp_usd': ('economic', False, 'current USD', 'year'),
    'population': ('economic', False, 'persons', 'year'),
    'milex_usd': ('security', False, 'current USD', 'year'),
    'forces': ('security', False, 'armed forces personnel', 'year'),
    'nuclear_armed': ('security', False, '1 = possesses nuclear weapons', 'date'),
    'power_projection': ('security', False, 'score 0-1 (carriers, overseas bases, expeditionary capability)', 'date'),
    # supplier (subject) -> tile (object), per channel: share of the tile's imports (market: exports) x the tile's
    # dependence on the channel (p90-normalised, capped at 1). props: channel, share, dependence, concentration.
    'trade_exposure': ('leverage', True, 'share x dependence (0-1)', 'year'),
}

# edge type -> (dimension, tie indicator, binding, allowed `from` node types, allowed `to` node types)
# Direction is always player -> tile: the player provides protection, presence, arms, a market regime, a currency.
EDGE_TYPES = {
    'DEFENCE_TREATY': ('security', 'treaty', True, {'actor'}, {'actor'}),
    'FORCES_PRESENCE': ('security', 'bases', True, {'actor'}, {'actor'}),
    'ARMS_SUPPLY': ('security', 'arms', False, {'actor'}, {'actor'}),
    'TRAINING_MISSION': ('security', 'trainers', False, {'actor'}, {'actor'}),
    'JOINT_EXERCISE': ('security', 'exercises', False, {'actor'}, {'actor'}),
    'DESIGNATED_PARTNER': ('security', 'mnna', False, {'actor'}, {'actor'}),
    'CUSTOMS_UNION': ('economic', 'customs_union', True, {'actor'}, {'actor'}),
    'CURRENCY_ANCHOR': ('economic', 'currency', True, {'actor'}, {'actor'}),
    'SANCTIONS_ALIGNMENT': ('economic', 'sanctions', False, {'actor'}, {'actor'}),
    'FREE_TRADE': ('economic', 'fta', False, {'actor'}, {'actor'}),
    'PAYMENT_SYSTEM': ('economic', 'payments', False, {'actor'}, {'actor'}),
    'BLOC_MEMBERSHIP': ('economic', 'bloc', False, {'actor'}, {'actor'}),
}
INDICATOR_TO_EDGE = {v[1]: k for k, v in EDGE_TYPES.items()}

OPS = {'assert', 'end', 'retract'}  # end = the relation ended in reality; retract = the record was wrong
EVENT_TYPES = {'Treaty / pact', 'Presence', 'Arms', 'Force used', 'Regime', 'Trade measure', 'Supply deal',
               'Concession', 'Finance', 'Trade bloc', 'Signal'}
PERSPECTIVES = {'W', 'A', 'T', ''}


def node_id(kind, code):
    return {'actor': 'ACT', 'instrument': 'INS', 'facility': 'FAC', 'dataset': 'DS'}[kind] + ':' + code


def series_key(metric, subject, obj='', channel=''):
    """A measure series: one metric of one subject (and object, channel) over time."""
    return '|'.join((metric, subject, obj or '', channel or ''))


def measure_key(metric, subject, obj, channel, period):
    return series_key(metric, subject, obj, channel) + '|' + period


def edge_key(etype, frm, to, qualifier=''):
    return ':'.join(x for x in ('E', etype, frm, to, qualifier) if x)
