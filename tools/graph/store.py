"""Append-only JSONL store of the world graph (schema version 4), with validation at write time and bitemporal reads.

world_graph/nodes.jsonl    {rid, op, id, type, kind, name, props, recorded_at, by}
world_graph/edges.jsonl    {rid, op, key, type, from, to, props, valid_from, observed, valid_to, recorded_at, sources,
                            confidence, by, notes}
world_graph/events.jsonl   {rid, op, id, edition, date, actor, targets, type, dimension, channel, status, decisive,
                            responds_to, instruments, facilities, effect, sources, items, recorded_at, by, notes}
world_graph/measures.jsonl {rid, op, key, metric, subject, object, channel, period, value, props, dataset, sources,
                            recorded_at, by, notes}

Two times. `valid_from` is the date a relation started in reality, when a source gives it (else empty); `observed`
is the date the sources attest that it holds (always present). A relation counts from `valid_from`, or from
`observed` when the start is unknown: history is built forward from what the project has seen, never guessed.
`recorded_at` is when the project learned it, so `state_at(T, R)` rebuilds what was known at R about date T.
Records are never changed: `end` closes a relation that ended in reality, `retract` withdraws a record that was wrong.
Every source carries a URL and a publisher (filled from the domain when the writer leaves it out: tools/graph/sources.py).
"""
import json
import math
import os
import re
from datetime import datetime, timezone

from .schema import (CHANNELS, DIMENSIONS, EDGE_TYPES, EVENT_STATUS, EVENT_TYPES, ID_PREFIX, INTENSITIES, METRICS,
                     NODE_TYPES, OPS, PERSPECTIVES, RATIO_METRICS, SCOPES, SOURCED_KINDS, edge_key, measure_key,
                     series_key)

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
GRAPH = os.path.join(ROOT, 'world_graph')
DATE = re.compile(r'^\d{4}-\d{2}-\d{2}$')
PERIOD = {'year': re.compile(r'^\d{4}$'), 'date': DATE, 'range': re.compile(r'^\d{4}-\d{4}$')}
MOVE_ID = re.compile(r'^MV-(\d{2}-[A-Z0-9]+|\d{8})-\d{2,}$')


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


def _append(name, records, compact=False):
    os.makedirs(GRAPH, exist_ok=True)
    with open(path(name), 'a', encoding='utf-8') as f:
        for r in records:
            if compact:  # measures: no empty optional fields, no spaces (tens of thousands of records)
                r = {k: v for k, v in r.items() if v not in ('', [], {}, None)}
                f.write(json.dumps(r, ensure_ascii=False, sort_keys=True, separators=(',', ':')) + '\n')
            else:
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


def start(r):
    """The date a relation counts from: its real start when known, else the date it was first attested."""
    return r.get('valid_from') or r.get('observed') or ''


class Graph:
    def __init__(self):
        self.nodes_log = load('nodes.jsonl')
        self.edges_log = load('edges.jsonl')
        self.events_log = load('events.jsonl')
        self._measures = None  # loaded on first use (tens of thousands of records)

    @property
    def measures_log(self):
        if self._measures is None:
            self._measures = load('measures.jsonl')
        return self._measures

    # ---------- sources ----------
    def _check_sources(self, srcs, what):
        if not srcs:
            raise GraphError(f'{what}: at least one source is required')
        for s in srcs:
            if not str(s.get('url', '')).startswith('http'):
                raise GraphError(f"{what}: source url must start with http, got {s.get('url')!r}")
            if not str(s.get('publisher', '')).strip():
                raise GraphError(f"{what}: every source needs a publisher ({s.get('url')})")
            if s.get('perspective', '') not in PERSPECTIVES:
                raise GraphError(f'{what}: perspective must be W, A or T')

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
        what = f"node {r.get('id')}"
        if r.get('op') == 'retract':
            if r.get('id') not in nodes:
                raise GraphError(f'{what}: nothing to retract')
            if not r.get('notes'):
                raise GraphError(f'{what}: retract needs a reason in notes')
            return
        if r.get('op') != 'assert':
            raise GraphError(f'{what}: op must be assert or retract')
        t = r.get('type')
        if t not in NODE_TYPES:
            raise GraphError(f'{what}: unknown type {t!r}')
        if r.get('kind') not in NODE_TYPES[t]:
            raise GraphError(f"{what}: kind {r.get('kind')!r} not allowed for {t}; allowed: {sorted(NODE_TYPES[t])}")
        if not re.match(rf'^{ID_PREFIX[t]}:[A-Za-z0-9_\-]+$', r.get('id', '')):
            raise GraphError(f"{what}: a {t} id looks like {ID_PREFIX[t]}:CODE (letters, digits, _ and -)")
        if not str(r.get('name', '')).strip():
            raise GraphError(f'{what}: name is required')
        props = r.get('props') or {}
        if (r['kind'] in SOURCED_KINDS or t == 'facility') and not str(props.get('source', '')).startswith('http'):
            raise GraphError(f"{what}: a {r['kind']} node needs props.source (http URL)")
        for k in ('state', 'host'):
            v = props.get(k)
            if v and (v not in nodes or nodes[v]['type'] not in ('actor', 'territory')):
                raise GraphError(f'{what}: props.{k} {v!r} is not an actor or territory node')
        if not isinstance(props.get('aliases', []), list):
            raise GraphError(f'{what}: props.aliases must be a list of names')

    def add_nodes(self, recs, by):
        nodes = self.nodes()
        out = []
        n = _next_rid('N', self.nodes_log)
        for rec in recs:
            r = {'op': 'assert', 'props': {}, **rec, 'recorded_at': now(), 'by': rec.get('by') or by}
            if r['op'] == 'retract' and r.get('id') in nodes:
                r = {**{k: nodes[r['id']][k] for k in ('type', 'kind', 'name')}, **r}
            self._check_node(r, nodes)
            n += 1
            r['rid'] = f'N-{n:06d}'
            if r['op'] == 'retract':
                nodes.pop(r['id'], None)
            else:
                nodes[r['id']] = r
            out.append(r)
        _append('nodes.jsonl', out)
        self.nodes_log += out
        return out

    # ---------- edges ----------
    def current_records(self):
        """key -> last record of that key (any op)."""
        out = {}
        for r in self.edges_log:
            out[r['key']] = r
        return out

    def _check_edge(self, r, nodes, moves, cur):
        what = f"edge {r.get('key')}"
        if r.get('op') not in OPS:
            raise GraphError(f'{what}: op must be one of {sorted(OPS)}')
        if r['op'] == 'assert':
            t = r.get('type')
            if t not in EDGE_TYPES:
                raise GraphError(f'{what}: unknown edge type {t!r}; allowed: {sorted(EDGE_TYPES)}')
            _fam, ftypes, ttypes, _meaning = EDGE_TYPES[t]
            for end, allowed in (('from', ftypes), ('to', ttypes)):
                nid = r.get(end)
                if nid not in nodes:
                    raise GraphError(f'{what}: {end} node {nid!r} does not exist (add it first)')
                if nodes[nid]['type'] not in allowed:
                    raise GraphError(f'{what}: {end} must be a {sorted(allowed)} node, not {nodes[nid]["type"]}')
            if r['from'] == r['to']:
                raise GraphError(f'{what}: a node has no relation to itself')
            if not DATE.match(r.get('observed', '')):
                raise GraphError(f'{what}: observed (the date the sources attest the relation) must be YYYY-MM-DD')
            if r.get('valid_from') and not DATE.match(r['valid_from']):
                raise GraphError(f'{what}: valid_from must be YYYY-MM-DD or empty (start unknown)')
            if r.get('valid_from') and r['valid_from'] > r['observed']:
                raise GraphError(f'{what}: valid_from is after observed (a relation is attested only once it holds)')
            props = r.get('props') or {}
            for k, kind in (('instrument', 'instrument'), ('facility', 'facility')):
                v = props.get(k)
                if v and (v not in nodes or nodes[v]['type'] != kind):
                    raise GraphError(f'{what}: props.{k} {v!r} is not a {kind} node')
            if t == 'SANCTIONS' and props.get('scope') and props['scope'] not in SCOPES:
                raise GraphError(f'{what}: scope must be one of {sorted(SCOPES)}')
            if t == 'ARMED_CONFLICT' and props.get('intensity') not in INTENSITIES:
                raise GraphError(f'{what}: ARMED_CONFLICT needs props.intensity, one of {sorted(INTENSITIES)}')
            if t == 'OWNS':
                try:
                    v = float(props.get('share'))
                except (TypeError, ValueError):
                    raise GraphError(f'{what}: OWNS needs props.share (0-1)')
                if not 0 < v <= 1:
                    raise GraphError(f'{what}: share must be in (0, 1]')
            self._check_sources(r.get('sources'), what)
        else:
            c = cur.get(r.get('key'))
            if not c or c['op'] == 'retract':
                raise GraphError(f"{what}: nothing to {r['op']} (no active record with this key)")
            if r['op'] == 'end':
                if not DATE.match(r.get('valid_to', '')):
                    raise GraphError(f'{what}: end needs valid_to YYYY-MM-DD')
                if r['valid_to'] < (c.get('valid_from') or ''):
                    raise GraphError(f'{what}: valid_to is before the relation started')
                self._check_sources(r.get('sources'), what)
            if r['op'] == 'retract' and not r.get('notes'):
                raise GraphError(f'{what}: retract needs a reason in notes')
        by = r.get('by', '')
        if by.startswith('MV-') and by not in moves:
            raise GraphError(f'{what}: by {by!r} names a move that is not recorded (record the move first)')

    def assert_edges(self, recs, by):
        nodes = self.nodes()
        moves = set(self.moves())
        cur = self.current_records()
        out = []
        n = _next_rid('A', self.edges_log)
        for rec in recs:
            r = {'op': 'assert', 'props': {}, 'valid_from': '', 'valid_to': '', 'confidence': '', 'notes': '', **rec,
                 'recorded_at': now(), 'by': rec.get('by') or by}
            if r['op'] == 'assert':
                r['key'] = r.get('key') or edge_key(r.get('type', ''), r.get('from', ''), r.get('to', ''),
                                                    (r.get('props') or {}).get('qualifier', ''))
            else:
                c = cur.get(r.get('key'))
                if c:
                    r = {**{k: c[k] for k in ('type', 'from', 'to')}, **r}
            self._check_edge(r, nodes, moves, cur)
            n += 1
            r['rid'] = f'A-{n:06d}'
            cur[r['key']] = r
            out.append(r)
        _append('edges.jsonl', out)
        self.edges_log += out
        return out

    # ---------- events (moves) ----------
    def moves(self, recorded_by=None):
        """move id -> its record (retracted moves left out)."""
        out = {}
        for r in self.events_log:
            if recorded_by and r['recorded_at'] > recorded_by:
                continue
            if r.get('op', 'assert') == 'retract':
                out.pop(r['id'], None)
            else:
                out[r['id']] = r
        return out

    def _check_move(self, r, nodes, moves):
        what = f"move {r.get('id')}"
        if r.get('op') == 'retract':
            if r.get('id') not in moves:
                raise GraphError(f'{what}: nothing to retract')
            if not r.get('notes'):
                raise GraphError(f'{what}: retract needs a reason in notes')
            return
        if not MOVE_ID.match(r.get('id', '')):
            raise GraphError(f'{what}: id must look like MV-06-G1-01 (edition sweep) or MV-20261210-01 (daily refresh)')
        if r['id'] in moves:
            raise GraphError(f'{what}: id already recorded')
        if r.get('type') not in EVENT_TYPES:
            raise GraphError(f'{what}: type must be one of {sorted(EVENT_TYPES)} (words are not moves)')
        if r.get('status') not in EVENT_STATUS:
            raise GraphError(f'{what}: status must be one of {sorted(EVENT_STATUS)}')
        if r.get('dimension') not in DIMENSIONS:
            raise GraphError(f'{what}: dimension must be one of {sorted(DIMENSIONS)}')
        if r.get('channel') and r['channel'] not in CHANNELS:
            raise GraphError(f'{what}: channel must be one of {sorted(CHANNELS)}')
        if not DATE.match(r.get('date', '')):
            raise GraphError(f'{what}: date must be YYYY-MM-DD')
        if r.get('actor') not in nodes or nodes[r['actor']]['type'] != 'actor':
            raise GraphError(f"{what}: actor {r.get('actor')!r} is not an actor node")
        if not r.get('targets'):
            raise GraphError(f'{what}: a move acts on at least one target (actor or territory); words with no target are not moves')
        for t in r['targets']:
            if t not in nodes or nodes[t]['type'] not in ('actor', 'territory'):
                raise GraphError(f'{what}: target {t!r} must be an actor or territory node')
            if t == r['actor']:
                raise GraphError(f'{what}: an actor does not move towards itself')
        for k, kind in (('instruments', 'instrument'), ('facilities', 'facility')):
            for v in r.get(k) or []:
                if v not in nodes or nodes[v]['type'] != kind:
                    raise GraphError(f'{what}: {k}: {v!r} is not a {kind} node')
        for v in r.get('responds_to') or []:
            if v not in moves:
                raise GraphError(f'{what}: responds_to {v!r} is not a recorded move')
        self._check_sources(r.get('sources'), what)

    def record_moves(self, recs, by=''):
        nodes = self.nodes()
        moves = self.moves()
        out = []
        n = _next_rid('V', self.events_log)
        for rec in recs:
            r = {'op': 'assert', 'targets': [], 'channel': '', 'decisive': False, 'responds_to': [], 'instruments': [],
                 'facilities': [], 'items': [], 'effect': '', 'notes': '', 'edition': '', **rec, 'recorded_at': now(),
                 'by': rec.get('by') or by}
            self._check_move(r, nodes, moves)
            n += 1
            r['rid'] = f'V-{n:06d}'
            if r['op'] == 'retract':
                moves.pop(r['id'], None)
            else:
                moves[r['id']] = r
            out.append(r)
        _append('events.jsonl', out)
        self.events_log += out
        return out

    # ---------- measures (dated observations) ----------
    def current_measures(self):
        out = {}
        for r in self.measures_log:
            if r['op'] == 'retract':
                out.pop(r['key'], None)
            else:
                out[r['key']] = r
        return out

    def _check_measure(self, r, nodes, cur):
        what = f"measure {r.get('key')}"
        if r.get('op') == 'retract':
            if r.get('key') not in cur:
                raise GraphError(f'{what}: nothing to retract')
            if not r.get('notes'):
                raise GraphError(f'{what}: retract needs a reason in notes')
            return
        if r.get('op') != 'assert':
            raise GraphError(f'{what}: op must be assert or retract')
        m = r.get('metric')
        if m not in METRICS:
            raise GraphError(f'{what}: unknown metric {m!r}; allowed: {sorted(METRICS)}')
        needs_obj, _unit, pfmt = METRICS[m]
        if r.get('subject') not in nodes or nodes[r['subject']]['type'] != 'actor':
            raise GraphError(f"{what}: subject {r.get('subject')!r} is not an actor node")
        if needs_obj:
            if r.get('object') not in nodes or nodes[r['object']]['type'] != 'actor':
                raise GraphError(f"{what}: object {r.get('object')!r} is not an actor node")
            if r['object'] == r['subject']:
                raise GraphError(f'{what}: subject and object are the same actor')
        elif r.get('object'):
            raise GraphError(f'{what}: {m} takes no object')
        if not PERIOD[pfmt].match(str(r.get('period', ''))):
            raise GraphError(f"{what}: period must be {dict(year='YYYY', date='YYYY-MM-DD', range='YYYY-YYYY')[pfmt]}")
        try:
            v = float(r.get('value'))
        except (TypeError, ValueError):
            raise GraphError(f'{what}: value must be a number')
        if math.isnan(v) or math.isinf(v) or v < 0:
            raise GraphError(f'{what}: value must be a finite number >= 0')
        if m in RATIO_METRICS and v > 1:
            raise GraphError(f'{what}: {m} must be in [0, 1]')
        if m == 'nuclear_armed' and v not in (0, 1):
            raise GraphError(f'{what}: nuclear_armed is 0 or 1')
        if m == 'trade_value_usd':
            if r.get('channel') not in CHANNELS:
                raise GraphError(f'{what}: trade_value_usd needs a channel, one of {sorted(CHANNELS)}')
            if (r.get('props') or {}).get('flow') not in ('M', 'X'):
                raise GraphError(f'{what}: trade_value_usd needs props.flow M or X')
        ds = r.get('dataset')
        if ds:
            if ds not in nodes or nodes[ds]['type'] != 'dataset':
                raise GraphError(f'{what}: dataset {ds!r} is not a dataset node')
        else:
            self._check_sources(r.get('sources'), what)

    def record_measures(self, recs, by, skip_unchanged=True):
        """Append observations. With skip_unchanged, an observation equal to the current one for its key is not
        written again (a refresh adds only what is new or changed)."""
        nodes = self.nodes()
        cur = self.current_measures()
        out = []
        n = _next_rid('M', self.measures_log)
        for rec in recs:
            r = {'op': 'assert', 'object': '', 'channel': '', 'props': {}, 'dataset': '', 'sources': [], 'notes': '',
                 **rec, 'recorded_at': now(), 'by': rec.get('by') or by}
            if r['op'] == 'retract':
                old = cur.get(r.get('key'))
                if old:
                    r = {**{k: old.get(k, '') for k in ('metric', 'subject', 'object', 'channel', 'period')}, **r}
            else:
                r['period'] = str(r.get('period', ''))
                r['key'] = measure_key(r.get('metric', ''), r.get('subject', ''), r['object'], r['channel'], r['period'])
                old = cur.get(r['key'])
                if skip_unchanged and old and float(old['value']) == float(r.get('value', 'nan')) \
                        and (old.get('props') or {}) == (r['props'] or {}) and (old.get('dataset') or '') == (r['dataset'] or ''):
                    continue
            self._check_measure(r, nodes, cur)
            n += 1
            r['rid'] = f'M-{n:06d}'
            out.append(r)
            if r['op'] == 'retract':
                cur.pop(r['key'], None)
            else:
                cur[r['key']] = r
        if out:
            _append('measures.jsonl', out, compact=True)
            self.measures_log.extend({k: v for k, v in r.items() if v not in ('', [], {}, None)} for r in out)
        return out

    def measures_at(self, metric, at, recorded_by=None):
        """series key -> the observation with the latest period not after `at` (YYYY-MM-DD), as known at
        `recorded_by`. A year counts from that year; a range (2021-2025) from its last year."""
        pfmt = METRICS[metric][2]
        limit = at[:4] if pfmt in ('year', 'range') else at
        cur = {}
        for r in self.measures_log:
            if r.get('metric') != metric or (recorded_by and r['recorded_at'] > recorded_by):
                continue
            if r['op'] == 'retract':
                cur.pop(r['key'], None)
            else:
                cur[r['key']] = r
        best = {}
        for r in cur.values():
            p = r['period'][-4:] if pfmt == 'range' else r['period']
            if p > limit:
                continue
            sk = series_key(r['metric'], r['subject'], r.get('object', ''), r.get('channel', ''))
            if sk not in best or r['period'] > best[sk]['period']:
                best[sk] = r
        return best

    # ---------- reads ----------
    def state_at(self, valid_at, recorded_by=None):
        """Active relations at date `valid_at` (YYYY-MM-DD), as known at `recorded_by` (ISO time; default: all)."""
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
                if start(r) <= valid_at and (not r.get('valid_to') or r['valid_to'] > valid_at)]

    def check(self):
        """Re-validate every record in order (as if written again). Returns a list of problems."""
        problems = []
        replay = Graph.__new__(Graph)
        replay.nodes_log, replay.edges_log, replay.events_log, replay._measures = [], [], [], []
        for r in self.nodes_log:
            try:
                replay._check_node(r, replay.nodes())
            except GraphError as e:
                problems.append(f"{r.get('rid')}: {e}")
            replay.nodes_log.append(r)
        nodes_now = replay.nodes()
        for r in self.events_log:
            try:
                replay._check_move(r, nodes_now, replay.moves())
            except GraphError as e:
                problems.append(f"{r.get('rid')}: {e}")
            replay.events_log.append(r)
        moves = set(replay.moves())
        cur = {}
        for r in self.edges_log:
            try:
                replay._check_edge(r, nodes_now, moves, cur)
            except GraphError as e:
                problems.append(f"{r.get('rid')}: {e}")
            cur[r['key']] = r
        mcur = {}
        for r in self.measures_log:
            try:
                replay._check_measure(r, nodes_now, mcur)
            except GraphError as e:
                problems.append(f"{r.get('rid')}: {e}")
            if r.get('op') == 'retract':
                mcur.pop(r.get('key'), None)
            else:
                mcur[r.get('key')] = r
        return problems
