"""Rules that turn the facts of the world graph into the ties of the World Board (methodology v2.0 §3, §15).

The graph says who is a member of what, whose forces are where, who supplies whose arms. These rules decide what that
means for the board: which player a membership ties a member to (world_board/instrument_leads.csv), which instrument
kinds count on which dimension, and that a non-state force counts as the presence of the state that backs it (§2).
Changing a rule never touches the data.
"""
from collections import defaultdict

from tools.graph.reads import arms_shares_at, code
from tools.graph.store import Graph

from .common import read_csv, wb_path

# instrument kind -> (dimension, tie indicator): a membership of such an instrument is a tie on that dimension
MEMBERSHIP = {
    'defence_treaty': ('security', 'treaty'),
    'partnership': ('security', 'mnna'),
    'customs_union': ('economic', 'customs_union'),
    'currency_arrangement': ('economic', 'currency'),
    'sanctions_regime': ('economic', 'sanctions'),
    'fta': ('economic', 'fta'),
    'payment_system': ('economic', 'payments'),
    'bloc': ('economic', 'bloc'),
}
# a direct relation -> (dimension, tie indicator); direction player -> tile as in the graph
DIRECT = {
    'FORCES_PRESENCE': ('security', 'bases'),
    'TRAINING_MISSION': ('security', 'trainers'),
    'JOINT_EXERCISE': ('security', 'exercises'),
    'CURRENCY_ANCHOR': ('economic', 'currency'),
}
# An instrument without a lead in instrument_leads.csv ties its members to each other only when it is a treaty with at
# most this many parties (bilateral and trilateral treaties). A multilateral organisation (props.multilateral: the
# African Union, the GCC, BRICS...) or any larger instrument without a named lead creates no patron ties: membership
# alone does not say who the patron is, and naming one is a board rule for the quarterly review (framework 4.2.0).
MAX_UNLED = 3
COUNTED_ROLES = {'', 'member', 'aligned', 'designated', 'participant', 'party'}  # not: observer, suspended, applicant


def leads():
    """instrument node id -> lead actor node id (board rule table)."""
    return {r['instrument']: r['lead'] for r in read_csv(wb_path('instrument_leads.csv')) if r.get('lead')}


def eu_members(at, graph=None):
    """ISO3 codes of the states with an active membership of the EU at `at` (graph relations MEMBER_OF -> ACT:EU)."""
    g = graph or Graph()
    return {code(r['from']) for r in g.state_at(at) if r['type'] == 'MEMBER_OF' and r['to'] == 'ACT:EU'
            and (r.get('props') or {}).get('role', '') in COUNTED_ROLES}


def ties_at(dimension, at, tile_ids, pts, graph=None, recorded_by=None):
    """tile -> {player: points}, (tile, player) -> {indicators} on one dimension at date `at`."""
    g = graph or Graph()
    nodes = g.nodes()
    rels = g.state_at(at, recorded_by)
    ties = defaultdict(lambda: defaultdict(float))
    flags = defaultdict(set)

    def add(player, tile, ind, v=1.0):
        if tile not in tile_ids or player == tile or ind not in pts:
            return
        if ind in flags[(tile, player)] and ind != 'arms':
            return  # one treaty / one presence per pair counts once
        ties[tile][player] += pts[ind] * v
        flags[(tile, player)].add(ind)

    # memberships: lead -> each member, or every member -> every other member when the instrument has no lead
    lead = leads()
    members = defaultdict(set)
    for r in rels:
        if r['type'] == 'MEMBER_OF' and r['to'] in nodes and nodes[r['to']]['type'] == 'instrument' \
                and (r.get('props') or {}).get('role', '') in COUNTED_ROLES:
            members[r['to']].add(r['from'])
    for ins, ms in sorted(members.items()):
        dim, ind = MEMBERSHIP.get(nodes[ins]['kind'], (None, None))
        if dim != dimension:
            continue
        if ins in lead:
            for m in sorted(ms):
                add(code(lead[ins]), code(m), ind)
        elif len(ms) <= MAX_UNLED and not (nodes[ins].get('props') or {}).get('multilateral'):
            # a bilateral or trilateral treaty: every party to every other
            for a in sorted(ms):
                for b in sorted(ms):
                    if a != b:
                        add(code(a), code(b), ind)
    # direct relations; a non-state force counts as the presence of the states that back it (methodology §2)
    backers = defaultdict(set)
    for r in rels:
        if r['type'] == 'PROXY_SUPPORT':
            backers[r['to']].add(r['from'])
    for r in sorted(rels, key=lambda r: r['key']):
        dim, ind = DIRECT.get(r['type'], (None, None))
        if dim != dimension or nodes.get(r['to'], {}).get('kind') not in ('state', 'eu'):
            continue
        frm = nodes.get(r['from'], {})
        players = sorted(backers.get(r['from'], ())) if frm.get('kind') == 'armed_group' else [r['from']]
        for p in players:
            add(code(p), code(r['to']), ind)
    # arms: the supplier's share of the tile's arms imports (measure)
    if dimension == 'security':
        for (supplier, recipient), share in sorted(arms_shares_at(at, g, recorded_by).items()):
            add(supplier, recipient, 'arms', share)
    return ties, flags
