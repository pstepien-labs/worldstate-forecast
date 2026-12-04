"""World graph schema (methodology v2.0 §15, owner decision 04.12.2026).

Source of truth: append-only JSONL files in world_graph/ (nodes, edges, events). Every edge record is a timed,
sourced assertion; the board is a query over the graph at a date. Numeric datasets (trade, GDP, military spending)
stay observations in world_board/ and are not edges.
"""

NODE_TYPES = {
    'actor': {'state', 'eu', 'organisation', 'armed_group'},
    'instrument': {'defence_treaty', 'customs_union', 'fta', 'sanctions_regime', 'currency_arrangement',
                   'bloc', 'payment_system', 'base_agreement', 'partnership'},
    'facility': {'base', 'port', 'pipeline', 'cable', 'mine', 'other'},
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
    return {'actor': 'ACT', 'instrument': 'INS', 'facility': 'FAC'}[kind] + ':' + code


def edge_key(etype, frm, to, qualifier=''):
    return ':'.join(x for x in ('E', etype, frm, to, qualifier) if x)
