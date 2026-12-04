"""Append-only JSONL store of the world graph, with validation at write time and bitemporal reads.

world_graph/nodes.jsonl   node records   {rid, op, id, type, kind, name, props, recorded_at, by}
world_graph/edges.jsonl   edge records   {rid, op, key, type, from, to, props, valid_from, valid_to, recorded_at,
                                           sources, confidence, by, notes}
world_graph/events.jsonl  move records   {rid, id, edition, date, actor, targets, type, dimension, channel, status,
                                           decisive, effect, sources, recorded_at, notes}
Records are never changed. A relation that ended in reality gets an `end` record (valid_to); a record that was wrong
gets a `retract` record. `state_at(T, R)` gives the relations valid at date T as known at recording time R.
"""
import json
import os
import re
from datetime import datetime, timezone

from .schema import EDGE_TYPES, EVENT_TYPES, NODE_TYPES, OPS, PERSPECTIVES, edge_key

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
GRAPH = os.path.join(ROOT, 'world_graph')
DATE = re.compile(r'^\d{4}-\d{2}-\d{2}$')


class GraphError(ValueError):
    pass


def path(name):
    return os.path.join(GRAPH, name)


def now():
    return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def load(name):
    p = path(name)
    if not os.path.exists(p):
        return []
    out = []
    with open(p, encoding='utf-8') as f:
        for i, line in enumerate(f, 1):
            line = line.strip()
            if line:
                try:
                    out.append(json.loads(line))
                except ValueError as e:
                    raise GraphError(f'{name}:{i} is not valid JSON: {e}')
    return out


def _append(name, records):
    os.makedirs(GRAPH, exist_ok=True)
    with open(path(name), 'a', encoding='utf-8') as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + '\n')
        f.flush()
        os.fsync(f.fileno())


def _next_rid(prefix, existing):
    n = 0
    for r in existing:
        m = re.match(rf'^{prefix}-(\d+)$', r.get('rid', ''))
        if m:
            n = max(n, int(m.group(1)))
    return n


class Graph:
    def __init__(self):
        self.nodes_log = load('nodes.jsonl')
        self.edges_log = load('edges.jsonl')
        self.events_log = load('events.jsonl')

    # ---------- nodes ----------
    def nodes(self):
        out = {}
        for r in self.nodes_log:
            if r['op'] == 'retract':
                out.pop(r['id'], None)
            else:
                out[r['id']] = r
        return out

    def _check_node(self, r, nodes):
        if r.get('type') not in NODE_TYPES:
            raise GraphError(f"node {r.get('id')}: unknown type {r.get('type')!r}")
        if r.get('kind') not in NODE_TYPES[r['type']]:
            raise GraphError(f"node {r['id']}: kind {r.get('kind')!r} not allowed for {r['type']}")
        if not re.match(r'^(ACT|INS|FAC):[A-Za-z0-9_\-]+$', r.get('id', '')):
            raise GraphError(f"node id {r.get('id')!r} must look like ACT:USA, INS:NATO or FAC:DJIBOUTI_CAMP_LEMONNIER")

    def add_nodes(self, recs, by):
        nodes = self.nodes()
        out = []
        n = _next_rid('N', self.nodes_log)
        for rec in recs:
            r = {'op': 'assert', 'props': {}, **rec, 'recorded_at': now(), 'by': by}
            self._check_node(r, nodes)
            n += 1
            r['rid'] = f'N-{n:06d}'
            nodes[r['id']] = r
            out.append(r)
        _append('nodes.jsonl', out)
        self.nodes_log += out
        return out

    # ---------- edges ----------
    def _check_sources(self, srcs, what):
        if not srcs:
            raise GraphError(f'{what}: at least one source is required')
        for s in srcs:
            if not str(s.get('url', '')).startswith('http'):
                raise GraphError(f"{what}: source url must start with http, got {s.get('url')!r}")
            if s.get('perspective', '') not in PERSPECTIVES:
                raise GraphError(f"{what}: perspective must be W, A or T")

    def current_records(self):
        """key -> last record of that key (any op)."""
        out = {}
        for r in self.edges_log:
            out[r['key']] = r
        return out

    def _check_edge(self, r, nodes, events):
        what = f"edge {r.get('key')}"
        if r.get('op') not in OPS:
            raise GraphError(f'{what}: op must be one of {sorted(OPS)}')
        if r['op'] == 'assert':
            t = r.get('type')
            if t not in EDGE_TYPES:
                raise GraphError(f'{what}: unknown edge type {t!r}; allowed: {sorted(EDGE_TYPES)}')
            _dim, ind, _b, ftypes, ttypes = EDGE_TYPES[t]
            for end, allowed in (('from', ftypes), ('to', ttypes)):
                nid = r.get(end)
                if nid not in nodes:
                    raise GraphError(f'{what}: {end} node {nid!r} does not exist (add it first)')
                if nodes[nid]['type'] not in allowed:
                    raise GraphError(f'{what}: {end} must be a {sorted(allowed)} node')
            if r['from'] == r['to']:
                raise GraphError(f'{what}: an actor has no tie to itself')
            if not DATE.match(r.get('valid_from', '')):
                raise GraphError(f'{what}: valid_from must be YYYY-MM-DD')
            props = r.get('props') or {}
            if ind == 'arms':
                try:
                    v = float(props.get('share'))
                except (TypeError, ValueError):
                    raise GraphError(f'{what}: ARMS_SUPPLY needs props.share (0-1)')
                if not 0 < v <= 1:
                    raise GraphError(f'{what}: share must be in (0, 1]')
            ins = props.get('instrument')
            if ins and (ins not in nodes or nodes[ins]['type'] != 'instrument'):
                raise GraphError(f'{what}: instrument {ins!r} is not an instrument node')
            self._check_sources(r.get('sources'), what)
        else:
            cur = self.current_records().get(r['key'])
            if not cur or cur['op'] == 'retract':
                raise GraphError(f"{what}: nothing to {r['op']} (no active record with this key)")
            if r['op'] == 'end':
                if not DATE.match(r.get('valid_to', '')):
                    raise GraphError(f'{what}: end needs valid_to YYYY-MM-DD')
                self._check_sources(r.get('sources'), what)
            if r['op'] == 'retract' and not r.get('notes'):
                raise GraphError(f'{what}: retract needs a reason in notes')
        by = r.get('by', '')
        if by.startswith('MV-') and by not in events:
            raise GraphError(f'{what}: by {by!r} names a move that is not recorded (record the move first)')

    def assert_edges(self, recs, by):
        nodes = self.nodes()
        events = {e['id'] for e in self.events_log}
        out = []
        n = _next_rid('A', self.edges_log)
        for rec in recs:
            r = {'op': 'assert', 'props': {}, 'valid_to': '', 'confidence': '', 'notes': '', **rec,
                 'recorded_at': now(), 'by': rec.get('by') or by}
            if r['op'] == 'assert':
                r['key'] = r.get('key') or edge_key(r['type'], r['from'], r['to'], (r.get('props') or {}).get('qualifier', ''))
            else:
                cur = self.current_records().get(r.get('key'))
                if cur:
                    r = {**{k: cur[k] for k in ('type', 'from', 'to')}, **r}
            self._check_edge(r, nodes, events)
            n += 1
            r['rid'] = f'A-{n:06d}'
            out.append(r)
            self.edges_log.append(r)
        _append('edges.jsonl', out)
        return out

    # ---------- events (moves) ----------
    def record_moves(self, recs):
        nodes = self.nodes()
        ids = {e['id'] for e in self.events_log}
        out = []
        n = _next_rid('V', self.events_log)
        for rec in recs:
            r = {'targets': [], 'channel': '', 'decisive': False, 'effect': '', 'notes': '', **rec, 'recorded_at': now()}
            what = f"move {r.get('id')}"
            if not re.match(r'^MV-\d{2}-[A-Z0-9]+-\d{2,}$', r.get('id', '')):
                raise GraphError(f'{what}: id must look like MV-06-G1-01')
            if r['id'] in ids:
                raise GraphError(f'{what}: id already recorded')
            if r.get('type') not in EVENT_TYPES:
                raise GraphError(f'{what}: type must be one of {sorted(EVENT_TYPES)}')
            if not DATE.match(r.get('date', '')):
                raise GraphError(f'{what}: date must be YYYY-MM-DD')
            if r.get('actor') not in nodes:
                raise GraphError(f"{what}: actor {r.get('actor')!r} is not a node")
            if r['type'] != 'Signal':
                if not r['targets']:
                    raise GraphError(f'{what}: a move needs at least one target tile (one ACT:ISO3 each)')
                for t in r['targets']:
                    if t not in nodes or nodes[t]['kind'] != 'state':
                        raise GraphError(f'{what}: target {t!r} must be a state node (ACT:ISO3)')
                    if t == r['actor']:
                        raise GraphError(f'{what}: an actor does not move towards itself')
            self._check_sources(r.get('sources'), what)
            n += 1
            r['rid'] = f'V-{n:06d}'
            out.append(r)
            ids.add(r['id'])
        _append('events.jsonl', out)
        self.events_log += out
        return out

    # ---------- reads ----------
    def state_at(self, valid_at, recorded_by=None):
        """Active assert records at date `valid_at` (YYYY-MM-DD), as known at `recorded_by` (ISO time; default: all)."""
        last = {}
        for r in self.edges_log:
            if recorded_by and r['recorded_at'] > recorded_by:
                continue
            k = r['key']
            if r['op'] == 'assert':
                last[k] = dict(r)
            elif r['op'] == 'end' and k in last:
                last[k]['valid_to'] = r['valid_to']
            elif r['op'] == 'retract':
                last.pop(k, None)
        return [r for r in last.values()
                if r['valid_from'] <= valid_at and (not r.get('valid_to') or r['valid_to'] > valid_at)]

    def check(self):
        """Re-validate every record in order (as if written again). Returns a list of problems."""
        problems = []
        replay = Graph.__new__(Graph)
        replay.nodes_log, replay.edges_log, replay.events_log = [], [], []
        for r in self.nodes_log:
            try:
                replay._check_node(r, replay.nodes())
            except GraphError as e:
                problems.append(f"{r.get('rid')}: {e}")
            replay.nodes_log.append(r)
        replay.events_log = list(self.events_log)
        events = {e['id'] for e in self.events_log}
        for r in self.edges_log:
            try:
                replay._check_edge(r, replay.nodes(), events)
            except GraphError as e:
                problems.append(f"{r.get('rid')}: {e}")
            replay.edges_log.append(r)
        seen = set()
        for r in self.events_log:
            if r['id'] in seen:
                problems.append(f"{r['rid']}: duplicate move id {r['id']}")
            seen.add(r['id'])
        return problems
