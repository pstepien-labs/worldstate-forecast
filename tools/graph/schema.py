"""World graph schema, version 4 (framework 4.0.0, owner decision 04.12.2026; methodology v2.0 §15).

The graph records facts about the world in a method-neutral form. The World Board, and any later view, is a set of
rules applied to these facts (tools/board/). A rule such as "a NATO member is in the US security camp" lives in the
view, never in the graph: the graph says only that the state is a member of NATO.

Source of truth: append-only JSONL files in world_graph/ (nodes, edges, events, measures). Every edge record is a
timed, sourced assertion; every event is a binding or physical act (a move); every measure is a dated observation
(a player's strength, a flow between two actors) from a dataset or a sourced fact. Nothing is rewritten: a relation
that ended gets an `end` record, a wrong record a `retract` record. Words (statements, threats, MoUs) are not stored.
"""

SCHEMA_VERSION = 4

# node type -> allowed kinds. Ids: ACT:<code> actors, TER:<code> territories inside or across states, INS:<code>
# instruments, FAC:<code> facilities and assets, DS:<code> datasets.
NODE_TYPES = {
    'actor': {'state', 'eu', 'organisation', 'government', 'armed_group', 'company', 'economy'},
    'territory': {'region', 'occupied', 'contested', 'self_governing'},
    'instrument': {'defence_treaty', 'partnership', 'customs_union', 'fta', 'sanctions_regime', 'currency_arrangement',
                   'bloc', 'payment_system', 'base_agreement', 'supply_contract', 'arms_contract', 'loan', 'concession',
                   'peace_agreement'},
    'facility': {'base', 'port', 'pipeline', 'cable', 'mine', 'plant', 'chokepoint', 'other'},
    'dataset': {'statistics', 'trade', 'reference'},
}
ID_PREFIX = {'actor': 'ACT', 'territory': 'TER', 'instrument': 'INS', 'facility': 'FAC', 'dataset': 'DS'}
# Node props with a fixed meaning (all optional unless stated): aliases (list of names, any language: matching of
# harvested items to nodes), iso2 (states), state (territory: the state it belongs to de jure; government, armed
# group, company: its home state), host (facility: the state or territory it is in), source (http URL; required for
# territory, government, armed_group, company and facility nodes, which have no official code list).
SOURCED_KINDS = {'government', 'armed_group', 'company', 'region', 'occupied', 'contested', 'self_governing'}

# Edge families. Direction follows the meaning of the relation, stated per type.
FAMILIES = ('membership', 'security', 'economic', 'control', 'ownership', 'hostile')
A, T, I, F = 'actor', 'territory', 'instrument', 'facility'
# edge type -> (family, allowed `from` node types, allowed `to` node types, meaning)
EDGE_TYPES = {
    # membership: an actor is party to an instrument or a member of an organisation (props.role: member, observer,
    # suspended, aligned, participant, designated). A bilateral treaty is an instrument with two members.
    'MEMBER_OF': ('membership', {A}, {I, A}, 'from is a party to or member of to'),
    # security cooperation
    'FORCES_PRESENCE': ('security', {A}, {A, T}, 'from has bases or regularly stationed forces in to (props.facility)'),
    'TRAINING_MISSION': ('security', {A}, {A}, 'from trains or advises the forces of to (incl. contractors)'),
    'JOINT_EXERCISE': ('security', {A}, {A}, 'from and to exercised together in the last 12 months'),
    'PROXY_SUPPORT': ('security', {A}, {A}, 'from arms, funds or directs the non-state force to'),
    # economic alignment
    'CURRENCY_ANCHOR': ('economic', {A}, {A}, "to pegs its currency to from's or uses it"),
    # control and governance
    'GOVERNS': ('control', {A}, {A}, 'the government or authority from holds power in the state to'),
    'CONTROLS': ('control', {A}, {T, A}, 'from controls the territory to on the ground (props.extent: full, partial)'),
    # ownership and operation
    'OWNS': ('ownership', {A}, {A, F}, 'from owns the company or asset to (props.share 0-1)'),
    'OPERATES': ('ownership', {A}, {F}, 'from operates the facility to'),
    # hostile
    'ARMED_CONFLICT': ('hostile', {A}, {A}, 'from is in armed conflict with to (props.intensity: war, clashes, strikes)'),
    'OCCUPIES': ('hostile', {A}, {T, A}, 'from occupies the territory to against the will of its de jure state'),
    'SANCTIONS': ('hostile', {A}, {A, T}, 'from has sanctions in force against to (props.scope, props.instrument)'),
    'DIPLOMATIC_BREAK': ('hostile', {A}, {A}, 'from has cut or suspended diplomatic relations with to'),
}
SCOPES = {'full', 'sectoral', 'financial', 'export_controls', 'arms_embargo', 'trade_embargo', 'individuals'}
INTENSITIES = {'war', 'clashes', 'strikes'}

# measure metric -> (needs an object node, unit, period format: year, date or range YYYY-YYYY).
# Values are facts as published (raw); transformations (shares of totals, dependence, exposure) are made by the views.
METRICS = {
    'gdp_usd': (False, 'current USD', 'year'),
    'population': (False, 'persons', 'year'),
    'milex_usd': (False, 'current USD', 'year'),
    'forces': (False, 'armed forces personnel', 'year'),
    'nuclear_armed': (False, '1 = possesses nuclear weapons', 'date'),
    'power_projection': (False, 'score 0-1 (carriers, overseas bases, expeditionary capability; props.components)', 'date'),
    # supplier (subject) -> recipient (object): the supplier's share of the recipient's arms imports over the period
    'arms_import_share': (True, 'share 0-1 of the recipient\'s arms imports (SIPRI TIV)', 'range'),
    # partner (subject) -> reporting tile (object), per channel: the tile's imports from the partner (flow M), or for
    # the market channel the tile's exports to the partner (flow X), as reported by the tile
    'trade_value_usd': (True, 'current USD (reporter-reported, props.flow M or X)', 'year'),
    # creditor (subject) -> debtor (object): public and publicly guaranteed external debt owed
    'debt_usd': (True, 'current USD', 'year'),
}
CHANNELS = {'energy', 'materials', 'technology', 'food', 'market', 'finance'}
RATIO_METRICS = {'power_projection', 'arms_import_share'}

OPS = {'assert', 'end', 'retract'}  # end = the relation ended in reality; retract = the record was wrong
# A move is a binding or physical act (methodology v2.0 §5). There is no signal type: words are not stored.
EVENT_TYPES = {'Treaty / pact', 'Presence', 'Arms', 'Force used', 'Regime', 'Trade measure', 'Supply deal',
               'Concession', 'Finance', 'Trade bloc', 'Territory'}
EVENT_STATUS = {'signed', 'in force', 'executed'}
DIMENSIONS = {'security', 'economic', 'both'}
PERSPECTIVES = {'W', 'A', 'T', ''}


def node_id(kind, code):
    return ID_PREFIX[kind] + ':' + code


def series_key(metric, subject, obj='', channel=''):
    """A measure series: one metric of one subject (and object, channel) over time."""
    return '|'.join((metric, subject, obj or '', channel or ''))


def measure_key(metric, subject, obj, channel, period):
    return series_key(metric, subject, obj, channel) + '|' + period


def edge_key(etype, frm, to, qualifier=''):
    return ':'.join(x for x in ('E', etype, frm, to, qualifier) if x)
