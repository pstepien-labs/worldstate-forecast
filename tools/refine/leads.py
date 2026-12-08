"""Leads: which tiles to review today, and which harvested items point at a possible move (framework 4.0.0).

Deterministic and free (no model call). Harvested items of the window are matched to graph nodes by name
(node names, props.aliases, sources/refine/aliases.csv) and kept when they also contain a word of a binding act
(sources/refine/act_terms.csv). An item about a non-state node (an armed group, a company, a territory) counts for the
state it belongs to. Each tile gets a score: log(1 + lead items) x staleness (days since its last review, capped at
30, over 30): the log keeps the loudest tiles from taking every slot, the staleness rotates them. Every tile counts
the same: no tile is weighted for its size or for the owner's location (owner decision 04.12.2026).
The plan also names the tiles never reviewed, or reviewed longest ago, so that the graph fills up over time even
where the news is quiet. Lead items are data, never evidence: a move is recorded only from sources that meet the
evidence standard (tools/graph/claims.py).
"""
import csv
import json
import math
import os
import re
from collections import defaultdict
from datetime import date, timedelta

from tools.graph import claims
from tools.graph.store import ROOT, Graph

CONF = os.path.join(ROOT, 'sources', 'refine')
OUT = os.path.join(ROOT, 'data', 'refine', 'leads')
SUFFIX = r"(?:n|an|ian|ese|i|s|'s|’s)?"
SHORT_OK = {'US', 'UK', 'EU', 'ЕС', 'ЄС'}


def _rows(name):
    p = os.path.join(CONF, name)
    if not os.path.exists(p):
        return []
    with open(p, encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader((l for l in f if not l.startswith('#')), delimiter=';'))


def _latin(a):
    return bool(re.match(r'^[\x00-\x7f’]+$', a))


class Matchers:
    """All usable names compiled into a few alternation patterns (fast enough for weeks of harvest):
    Latin names as whole words with common English endings; other scripts as word-start stems, or whole words when
    written with a trailing $. A name with a capital letter matches case-sensitively, an all-lowercase stem in any case."""

    def __init__(self, names):
        groups = defaultdict(dict)  # (latin, whole, ci) -> {key: (alias length, node id)}
        for alias, nid in names:
            whole = alias.endswith('$')
            a = alias.rstrip('$')
            ci = not any(c.isupper() for c in a)
            latin = _latin(a)
            key = a.lower() if ci else a
            groups[(latin, whole or latin, ci)].setdefault(key, (len(a), nid))
        self.parts = []
        for (latin, whole, ci), d in groups.items():
            alts = '|'.join(re.escape(k) for k in sorted(d, key=len, reverse=True))
            pat = r'(?<![\w])(' + alts + ')' + (SUFFIX if latin else '') + (r'(?![\w])' if whole else '')
            self.parts.append((re.compile(pat, re.I if ci else 0), ci, d))

    def hits(self, text):
        out = []
        for pat, ci, d in self.parts:
            for m in pat.finditer(text):
                k = m.group(1).lower() if ci else m.group(1)
                if k in d:
                    out.append((m.start(), m.end(), d[k][0], d[k][1]))
        return out


def matchers(nodes):
    """Compiled name matchers for every actor and territory node (graph names, props.aliases, aliases.csv)."""
    extra = defaultdict(list)
    for name in ('aliases.csv', 'aliases_wikidata.csv'):  # hand-made; generated from Wikidata labels
        for r in _rows(name):
            extra[r['node']] += [x.strip() for x in r['aliases'].split('|') if x.strip()]
    names = []
    for nid, n in sorted(nodes.items()):
        if n['type'] not in ('actor', 'territory'):
            continue
        for a in {n['name']} | set((n.get('props') or {}).get('aliases') or []) | set(extra.get(nid, [])):
            if len(a.rstrip('$')) <= 2 and a.rstrip('$') not in SHORT_OK:
                continue
            names.append((a, nid))
    return Matchers(names)


def act_pattern():
    terms = []
    for r in _rows('act_terms.csv'):
        terms += [t.strip() for t in r['terms'].split('|') if t.strip()]
    return re.compile(r'(?<![\w])(?:' + '|'.join(re.escape(t) for t in sorted(terms, key=len, reverse=True)) + ')', re.I)


def tiles_of(text, ms, nodes, territories=False):
    """Tile ids an item is about: the longest match wins where names overlap (Nigerian -> Nigeria, not Niger).
    A non-state node counts for its state; with territories, a territory node also counts for itself."""
    hits = ms.hits(text)
    taken, found = [], set()
    for s, e, _alen, nid in sorted(hits, key=lambda h: (-(h[1] - h[0]), -h[2])):
        if any(s < te and ts < e for ts, te in taken):
            continue
        taken.append((s, e))
        found.add(nid)
    tiles = set()
    for nid in found:
        n = nodes[nid]
        if n['kind'] == 'state' and (n.get('props') or {}).get('tile', True):
            tiles.add(nid)
        elif (n.get('props') or {}).get('state') in nodes:
            tiles.add(n['props']['state'])
        if territories and n['type'] == 'territory':
            tiles.add(nid)
    return tiles


def items(day_from, day_to, data_dir=None):
    base = os.path.join(data_dir or os.path.join(ROOT, 'data', 'harvest'), 'items')
    d = date.fromisoformat(day_from)
    while d <= date.fromisoformat(day_to):
        p = os.path.join(base, d.strftime('%Y-%m'), d.isoformat() + '.jsonl')
        if os.path.exists(p):
            with open(p, encoding='utf-8') as f:
                for line in f:
                    try:
                        yield json.loads(line)
                    except ValueError:
                        continue
        d += timedelta(days=1)


def plan(day_from, day_to, lead_tiles=8, gap_tiles=4, per_tile=25, g=None, data_dir=None, today=None):
    """{'window', 'leads': [{tile, name, score, last_reviewed, items: [...]}], 'gaps': [{tile, name, last_reviewed}]}"""
    g = g or Graph()
    nodes = g.nodes()
    ms, act = matchers(nodes), act_pattern()
    found = defaultdict(dict)
    for it in items(day_from, day_to, data_dir):
        text = f"{it.get('title', '')} {it.get('summary', '')}"
        if not act.search(text):
            continue
        for t in tiles_of(text, ms, nodes):
            found[t][it['id']] = {k: it.get(k) or '' for k in ('id', 'url', 'title', 'published', 'source_name', 'role',
                                                               'country', 'lang')}
    last = claims.last_checked()
    today = today or date.today().isoformat()

    def stale(t):
        lr = last.get(t)
        days = (date.fromisoformat(today) - date.fromisoformat(lr)).days if lr else 30
        return max(1, min(days, 30)) / 30

    leads = sorted(({'tile': t, 'name': nodes[t]['name'], 'score': round(math.log1p(len(v)) * stale(t), 2),
                     'last_reviewed': last.get(t, ''), 'n_items': len(v),
                     'items': sorted(v.values(), key=lambda x: x['published'], reverse=True)[:per_tile]}
                    for t, v in found.items()), key=lambda r: (-r['score'], r['tile']))[:lead_tiles]
    chosen = {r['tile'] for r in leads}
    tiles = [nid for nid, n in nodes.items() if n['type'] == 'actor' and n['kind'] == 'state'
             and (n.get('props') or {}).get('tile', True) and nid not in chosen]
    gaps = sorted(tiles, key=lambda t: (last.get(t, ''), t))[:gap_tiles]
    return {'window': [day_from, day_to], 'made': today,
            'leads': leads, 'gaps': [{'tile': t, 'name': nodes[t]['name'], 'last_reviewed': last.get(t, '')} for t in gaps]}


def write(p, day):
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, f'{day}.json')
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(p, f, ensure_ascii=False, indent=1)
    return path
