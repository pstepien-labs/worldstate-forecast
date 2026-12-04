"""Claims: the staging layer between research and the world graph (framework 4.0.0).

Refinement (stages G, BB, MS) never writes the graph directly. It files claims: a proposed record, the harvest items
it came from, and the run that made it (`python3 -m tools.graph claim ...`). A claim is checked for its structure
when it is filed. `python3 -m tools.graph promote` then applies the evidence standard (methodology v2.0 §5.2: a primary
source, or two independent sources from different sides), fills publisher and perspective from the source domains, and
writes what passes through the validating store. Every claim ends with one decision: promoted (with the record id)
or rejected (with the reason). Nothing is deleted.

staging/claims.jsonl: {kind: claim, cid, op, record, items, run, at} and {kind: decision, cid, decision, reason, rid, at}
A `checked` claim records that a node was reviewed on a date with nothing new: it writes nothing to the graph but
keeps the coverage report honest about what was looked at.
"""
import json
import os
import re
from collections import defaultdict

from . import sources as src
from .schema import edge_key
from .store import DATE, ROOT, Graph, GraphError, now

STAGING = os.path.join(ROOT, 'staging')
OPS = ('add-node', 'assert-edge', 'end-edge', 'retract-edge', 'record-move', 'retract-move', 'measure', 'checked')
NEEDS_EVIDENCE = {'assert-edge', 'end-edge', 'record-move', 'measure'}


def path():
    return os.path.join(STAGING, 'claims.jsonl')


def load():
    p = path()
    if not os.path.exists(p):
        return []
    with open(p, encoding='utf-8') as f:
        return [json.loads(l) for l in f if l.strip()]


def _append(recs):
    os.makedirs(STAGING, exist_ok=True)
    with open(path(), 'a', encoding='utf-8') as f:
        for r in recs:
            f.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + '\n')
        f.flush()
        os.fsync(f.fileno())


def pending(log=None):
    log = load() if log is None else log
    decided = {r['cid'] for r in log if r['kind'] == 'decision'}
    return [r for r in log if r['kind'] == 'claim' and r['cid'] not in decided]


def _next_cid(log):
    n = 0
    for r in log:
        m = re.match(r'^C-(\d+)$', r.get('cid', ''))
        if m:
            n = max(n, int(m.group(1)))
    return n + 1


def parties(record, nodes):
    """ISO alpha-2 codes of the states a record is about (for the perspective of its sources)."""
    ids = [record.get(k) for k in ('from', 'to', 'actor', 'subject', 'object', 'id')] + list(record.get('targets') or [])
    out = set()
    for i in ids:
        n = nodes.get(i or '')
        if not n:
            continue
        p = n.get('props') or {}
        iso = p.get('iso2') or (nodes.get(p.get('state', ''), {}).get('props') or {}).get('iso2')
        if iso:
            out.add(iso)
    return out


def _simulated(g, log):
    """Nodes and moves of the graph plus those of pending claims: a claim may refer to an earlier pending claim."""
    nodes, moves = dict(g.nodes()), dict(g.moves())
    for c in pending(log):
        if c['op'] == 'add-node':
            nodes[c['record']['id']] = dict(c['record'], op='assert')
        elif c['op'] == 'record-move':
            moves[c['record']['id']] = c['record']
    return nodes, moves


def _shape(op, rec, g, nodes, moves):
    """Structural check of a claim against the graph and the pending claims (no evidence standard yet)."""
    r = dict(rec)
    if r.get('sources'):
        r['sources'] = src.complete(r['sources'], parties(r, nodes))
    if op == 'add-node':
        g._check_node(dict({'op': 'assert', 'props': {}}, **r), nodes)
    elif op in ('assert-edge', 'end-edge', 'retract-edge'):
        cur = g.current_records()
        if op == 'assert-edge':
            r = dict({'op': 'assert', 'props': {}, 'valid_from': ''}, **r)
            r['key'] = edge_key(r.get('type', ''), r.get('from', ''), r.get('to', ''), (r.get('props') or {}).get('qualifier', ''))
        else:
            r['op'] = 'end' if op == 'end-edge' else 'retract'
        g._check_edge(r, nodes, set(moves), cur)
    elif op in ('record-move', 'retract-move'):
        r = dict({'op': 'assert' if op == 'record-move' else 'retract', 'targets': []}, **r)
        g._check_move(r, nodes, moves)
    elif op == 'measure':
        g._check_measure(dict({'op': 'assert', 'object': '', 'channel': '', 'props': {}}, **r), nodes, g.current_measures())
    elif op == 'checked':
        if r.get('node') not in nodes:
            raise GraphError(f"checked: node {r.get('node')!r} does not exist")
        bad = set(r.get('topics') or []) - REVIEW_TOPICS
        if bad:
            raise GraphError(f'checked: unknown topics {sorted(bad)}; allowed: {sorted(REVIEW_TOPICS)}')
        if not DATE.match(r.get('date', '')):
            raise GraphError('checked: date must be YYYY-MM-DD')
    return r


def file_claim(op, record, items=(), run='', graph=None):
    """Check a claim's structure and append it to staging/claims.jsonl. Returns the claim id."""
    if op not in OPS:
        raise GraphError(f'unknown claim op {op!r}; allowed: {OPS}')
    if op in NEEDS_EVIDENCE and not record.get('sources'):
        raise GraphError(f'{op}: at least one source is required')
    g = graph or Graph()
    log = load()
    nodes, moves = _simulated(g, log)
    _shape(op, record, g, nodes, moves)
    cid = f'C-{_next_cid(log):06d}'
    _append([{'kind': 'claim', 'cid': cid, 'op': op, 'record': record, 'items': list(items), 'run': run, 'at': now()}])
    return cid


class Unreachable(Exception):
    """The network did not answer: the claim stays pending, it is not rejected."""


def link_status(url, timeout=15):
    """HTTP status of a source URL (HEAD, then GET), or raise Unreachable when there is no answer at all."""
    import urllib.error
    import urllib.request
    headers = {'User-Agent': 'Mozilla/5.0 (compatible; worldstate-forecast link check; +https://pstepien-labs.github.io/worldstate-forecast/)'}
    for method in ('HEAD', 'GET'):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, method=method, headers=headers), timeout=timeout) as r:
                return r.status
        except urllib.error.HTTPError as e:
            if method == 'HEAD' and e.code in (400, 403, 405, 501):
                continue  # some servers refuse HEAD: try GET
            return e.code
        except Exception as e:  # DNS failure, timeout, refused connection
            if 'Name or service not known' in str(e) or 'nodename nor servname' in str(e):
                return 0  # the domain does not exist: a broken link, not an outage
            raise Unreachable(str(e))
    return 0


DEAD = {0, 404, 410}  # 401, 402, 403, 429 and 451 mean the page exists behind a login, paywall or bot block


def promote(run=None, graph=None, check_links=True):
    """Decide every pending claim (of one run, or all), in the order filed. Returns (promoted, rejected) lists.
    With check_links, every source URL is opened: a dead link (404, 410, no such domain) rejects the claim, so a
    truncated or invented URL never reaches the public graph; no answer at all leaves the claim pending."""
    g = graph or Graph()
    log = load()
    todo = [c for c in pending(log) if run is None or c.get('run') == run]
    done, rejected, decisions = [], [], []
    for c in todo:
        op, rec = c['op'], dict(c['record'])
        rid, reason = '', ''
        try:
            nodes = g.nodes()
            if rec.get('sources'):
                rec['sources'] = src.complete(rec['sources'], parties(rec, nodes))
            if check_links:
                for x in rec.get('sources') or []:
                    code = link_status(x.get('url', ''))
                    if code in DEAD:
                        raise GraphError(f"dead source link (HTTP {code or 'no such domain'}): {x.get('url')}; "
                                         'file the claim again with the full, working URL')
            bad = [x['url'] for x in rec.get('sources') or [] if src.not_linkable(x.get('url', ''))]
            if bad:
                raise GraphError(f'source never linked in public outputs (no_republish.txt): {bad[0]}; use it as a lead only')
            if op in NEEDS_EVIDENCE and not (op == 'measure' and rec.get('dataset')):
                ok, why = src.meets_standard(rec.get('sources'))
                if not ok:
                    raise GraphError(why)
            by = rec.pop('by', '') or c.get('run') or 'claim'
            if op != 'checked' and c.get('items'):
                rec['items'] = c['items']
            if op == 'add-node':
                rid = g.add_nodes([rec], by)[0]['rid']
            elif op == 'assert-edge':
                rid = g.assert_edges([dict(rec, by=by)], by)[0]['rid']
            elif op == 'end-edge':
                rid = g.assert_edges([dict(rec, op='end', by=by)], by)[0]['rid']
            elif op == 'retract-edge':
                rid = g.assert_edges([dict(rec, op='retract', by=by)], by)[0]['rid']
            elif op == 'record-move':
                rid = g.record_moves([rec], by)[0]['rid']
            elif op == 'retract-move':
                rid = g.record_moves([dict(rec, op='retract')], by)[0]['rid']
            elif op == 'measure':
                w = g.record_measures([rec], by)
                rid = w[0]['rid'] if w else 'unchanged'
            elif op == 'checked':
                rid = 'checked'
            done.append((c['cid'], rid))
            decisions.append({'kind': 'decision', 'cid': c['cid'], 'decision': 'promoted', 'rid': rid, 'reason': '', 'at': now()})
        except Unreachable:
            continue  # network down: decide this claim on the next promote
        except GraphError as e:
            reason = str(e)
            rejected.append((c['cid'], reason))
            decisions.append({'kind': 'decision', 'cid': c['cid'], 'decision': 'rejected', 'rid': '', 'reason': reason, 'at': now()})
    if decisions:
        _append(decisions)
    return done, rejected


REVIEW_TOPICS = {'security', 'economic', 'governance', 'conflict'}


def reviewed_topics():
    """node id -> {topic: latest date} from promoted `checked` claims that name the topics they reviewed in full
    (--topics). A review of the day's leads names no topic: it says nothing about what does not exist."""
    log = load()
    ok = {r['cid'] for r in log if r['kind'] == 'decision' and r['decision'] == 'promoted'}
    out = defaultdict(dict)
    for c in log:
        if c['kind'] == 'claim' and c['op'] == 'checked' and c['cid'] in ok:
            for t in c['record'].get('topics') or []:
                out[c['record']['node']][t] = max(out[c['record']['node']].get(t, ''), c['record'].get('date', ''))
    return out


def last_checked():
    """node id -> the latest date it was reviewed (a promoted `checked` claim, or any promoted claim about it)."""
    log = load()
    ok = {r['cid'] for r in log if r['kind'] == 'decision' and r['decision'] == 'promoted'}
    out = {}
    for c in log:
        if c['kind'] != 'claim' or c['cid'] not in ok:
            continue
        rec = c['record']
        day = rec.get('date') if c['op'] == 'checked' else c['at'][:10]
        for k in ('node', 'from', 'to', 'actor', 'subject', 'object'):
            if rec.get(k):
                out[rec[k]] = max(out.get(rec[k], ''), day)
        for t in rec.get('targets') or []:
            out[t] = max(out.get(t, ''), day)
    return out
