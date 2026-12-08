"""Completeness audit: does the world graph cover every country, and how much does it know about each?
(framework 4.0.0; owner decision 04.12.2026: completeness and coverage first, then quality and consistency, then insight)

The reference list is sources/refine/world_countries.csv: 193 UN members, 2 UN observer states, Taiwan, Kosovo
(197 countries) and 6 de facto entities (territory nodes). For every country the audit checks eight topics:

  topic                 what counts                                              how "nothing recorded" is read
  military strength     military spending, armed forces (World Bank)             none
  security ties         alliance memberships, foreign forces in or by it,        unclear until the topic is reviewed in full
                        training, proxy support, arms-import shares              (checked --topics); then "no": none exists
  economy size          GDP, population (World Bank)                             none
  trade                 bilateral goods trade it reports (UN Comtrade), by       partner-only = only other countries'
                        channel; or only as others' partner (mirror)             reports mention it
  economic alignment    customs unions, trade pacts, blocs, currency, payment    unclear / no, as security ties
                        systems, sanctions regimes joined, EU
  governance            who governs it (GOVERNS)                                  unclear (every state has a government)
  conflict & coercion   armed conflict, occupation, control of territory,        "no" when absent from both complete datasets
                        sanctions imposed or suffered, broken relations          (UCDP: every state-based conflict with 25+
                                                                                 deaths a year; EU Sanctions Map: every EU and
                                                                                 UN regime); US/UK sanctions not covered
  connections           distinct countries it is tied to by any relation or      none
                        arms flow (trade excluded)

Levels: high / partial / minimal / none, plus yes-no-unclear for topics where absence can be true. Trust, per topic:
"official" (statistical dataset), "standard" (every record has a primary source, two independent sources from
different sides, or comes from an official register), "reference" (some rest on a reference dataset such as Wikidata
or UCDP, to be checked in phase 2), "mixed" (some fall short), "single source" (none meets the standard). Harvest visibility (items naming the country in the window,
and feeds based in it) is reported next to the graph coverage, because it limits what refinement can find.
The score (0-100) averages the eight topics: high or a reviewed "no" = 1, partial 0.5, minimal 0.25, else 0.
"""
import csv
import os
from collections import Counter, defaultdict
from datetime import date, timedelta

from tools.graph import claims
from tools.graph import sources as src
from tools.graph.store import ROOT, Graph

from . import leads

REF = os.path.join(ROOT, 'sources', 'refine', 'world_countries.csv')
FEEDS = os.path.join(ROOT, 'sources', 'harvest', 'feeds.csv')
TOPICS = ('military_strength', 'security_ties', 'economy_size', 'trade', 'economic_alignment', 'governance',
          'conflict_coercion', 'connections')
ALLIANCE = {'defence_treaty', 'partnership'}
ECON = {'customs_union', 'fta', 'bloc', 'currency_arrangement', 'payment_system', 'sanctions_regime'}
SECURITY_REL = {'FORCES_PRESENCE', 'TRAINING_MISSION', 'JOINT_EXERCISE', 'PROXY_SUPPORT'}
HOSTILE_REL = {'ARMED_CONFLICT', 'OCCUPIES', 'CONTROLS', 'SANCTIONS', 'DIPLOMATIC_BREAK'}
VALUE = {'high': 1.0, 'no': 1.0, 'partial': 0.5, 'minimal': 0.25}


def reference():
    with open(REF, encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader((l for l in f if not l.startswith('#')), delimiter=';'))


OFFICIAL_DS = {'DS:EU_SANCTIONS_MAP'}


def _trust(recs):
    """standard: every record has a primary source, two independent sources, or comes from an official register;
    reference: some rest on a reference dataset (Wikidata, UCDP), the rest are standard; mixed: some fall short;
    single source: none meets the standard."""
    if not recs:
        return ''
    def cat(r):
        ds = r.get('dataset') or (r.get('props') or {}).get('dataset')
        if ds in OFFICIAL_DS or r.get('dataset'):  # measures from official statistics carry `dataset`
            return 'standard'
        if ds:
            return 'reference'
        return 'standard' if src.meets_standard(src.complete(r.get('sources') or []))[0] else 'single'
    cats = {cat(r) for r in recs}
    if cats <= {'standard'}:
        return 'standard'
    if cats <= {'standard', 'reference'}:
        return 'reference'
    return 'mixed' if cats - {'single'} else 'single source'


def _presence(found, reviewed):
    return 'yes' if found else ('no' if reviewed else 'unclear')


def _complete_lists(g, nodes):
    """'UCDP 2025 and EU Sanctions Map 08.12.2026' when both complete datasets are loaded, else '' (no 'none' claims)."""
    years = {(r.get('props') or {}).get('year') for r in g.edges_log if (r.get('props') or {}).get('dataset') == 'DS:UCDP_ACD'}
    eu = [r['recorded_at'][:10] for r in g.edges_log if (r.get('props') or {}).get('dataset') == 'DS:EU_SANCTIONS_MAP']
    years.discard(None)
    if not years or not eu or 'DS:UCDP_ACD' not in nodes:
        return ''
    d = max(eu)
    return f'UCDP {max(years)} and EU Sanctions Map {d[8:10]}.{d[5:7]}.{d[:4]}'


def harvest_counts(day_from, day_to, g):
    """node id -> items naming it in the window (a non-state node counts for its state and for itself)."""
    nodes = g.nodes()
    ms = leads.matchers(nodes)
    out = Counter()
    for it in leads.items(day_from, day_to):
        for t in leads.tiles_of(f"{it.get('title') or ''} {it.get('summary') or ''}", ms, nodes, territories=True):
            out[t] += 1
    return out


def feed_counts():
    out = Counter()
    if os.path.exists(FEEDS):
        with open(FEEDS, encoding='utf-8-sig', newline='') as f:
            for r in csv.DictReader((l for l in f if not l.startswith('#')), delimiter=';'):
                if str(r.get('enabled') or '1').strip().lower() in ('1', 'y', 'yes', 'true') and r.get('country'):
                    out[r['country'].upper()] += 1
    return out


def audit(at=None, harvest_days=14, g=None):
    g = g or Graph()
    at = at or date.today().isoformat()
    year = int(at[:4])
    nodes = g.nodes()
    rels = g.state_at(at)
    by_node = defaultdict(list)
    for r in rels:
        by_node[r['from']].append(r)
        by_node[r['to']].append(r)
    m = {k: g.measures_at(k, at) for k in ('gdp_usd', 'population', 'milex_usd', 'forces', 'arms_import_share', 'trade_value_usd')}
    single = defaultdict(dict)
    for k in ('gdp_usd', 'population', 'milex_usd', 'forces'):
        for r in m[k].values():
            single[r['subject']][k] = r
    arms = defaultdict(list)
    for r in m['arms_import_share'].values():
        arms[r['object']].append(r)
        arms[r['subject']].append(r)
    rep_ch, partner_ch = defaultdict(set), defaultdict(set)
    for r in m['trade_value_usd'].values():
        rep_ch[r['object']].add(r['channel'])
        partner_ch[r['subject']].add(r['channel'])
    moves = Counter()
    for mv in g.moves().values():
        for t in [mv['actor']] + mv['targets']:
            moves[t] += 1
    reviewed = claims.last_checked()
    topics_done = claims.reviewed_topics()
    complete_lists = _complete_lists(g, nodes)
    harvest = harvest_counts((date.fromisoformat(at) - timedelta(days=harvest_days - 1)).isoformat(), at, g) if harvest_days else Counter()
    feeds = feed_counts()
    rows = []
    for ref in reference():
        nid = ref['node']
        n = nodes.get(nid)
        row = {'node': nid, 'name': ref['name'], 'status': ref['status'], 'region': ref.get('region', ''),
               'entity': 'yes' if n else 'no', 'last_reviewed': reviewed.get(nid, ''),
               'harvest_items': harvest.get(nid, 0), 'feeds_based': feeds.get(ref.get('iso2', '').upper(), 0) if ref.get('iso2') else 0,
               'moves': moves.get(nid, 0)}
        mine = by_node.get(nid, [])
        done = topics_done.get(nid, {})
        # military strength
        s = single.get(nid, {})
        recent = lambda k: k in s and int(str(s[k]['period'])[:4]) >= year - 2
        mil = [k for k in ('milex_usd', 'forces') if k in s]
        row['military_strength'] = 'high' if len(mil) == 2 and recent('milex_usd') else ('partial' if mil else 'none')
        row['military_strength_trust'] = 'official' if mil else ''
        row['military_strength_detail'] = ', '.join(f"{k.split('_')[0]} {s[k]['period']}" for k in mil)
        # security ties
        sec = [r for r in mine if (r['type'] == 'MEMBER_OF' and nodes.get(r['to'], {}).get('kind') in ALLIANCE and r['from'] == nid)
               or r['type'] in SECURITY_REL]
        kinds = {('alliance' if r['type'] == 'MEMBER_OF' else 'forces') for r in sec} | ({'arms'} if arms.get(nid) else set())
        found = sec or arms.get(nid)
        row['security_ties'] = {3: 'high', 2: 'partial', 1: 'minimal'}.get(len(kinds), _presence(False, 'security' in done))
        row['security_ties_trust'] = _trust(sec + arms.get(nid, []))
        row['security_ties_detail'] = f"{len(sec)} relations, {len(arms.get(nid, []))} arms shares" if found else ''
        # economy size
        eco = [k for k in ('gdp_usd', 'population') if k in s]
        row['economy_size'] = 'high' if len(eco) == 2 and recent('gdp_usd') else ('partial' if eco else 'none')
        row['economy_size_trust'] = 'official' if eco else ''
        row['economy_size_detail'] = ', '.join(f"{k.split('_')[0]} {s[k]['period']}" for k in eco)
        # trade
        rc, pc = rep_ch.get(nid, set()), partner_ch.get(nid, set())
        row['trade'] = ('high' if len(rc) >= 5 else 'partial' if len(rc) >= 3 else 'minimal' if rc or pc else 'none')
        row['trade_trust'] = 'official' if rc or pc else ''
        row['trade_detail'] = (f'reports {len(rc)}/5 channels' if rc else ('partner-only (mirror data)' if pc else ''))
        # economic alignment
        ea = [r for r in mine if r['from'] == nid and r['type'] == 'MEMBER_OF'
              and (nodes.get(r['to'], {}).get('kind') in ECON or r['to'] == 'ACT:EU')] + \
             [r for r in mine if r['type'] == 'CURRENCY_ANCHOR' and r['to'] == nid]
        row['economic_alignment'] = ('high' if len(ea) >= 2 else 'partial') if ea else _presence(False, 'economic' in done)
        row['economic_alignment_trust'] = _trust(ea)
        row['economic_alignment_detail'] = ', '.join(sorted({nodes.get(r['to'], {}).get('name', r['to'])[:24] for r in ea if r['type'] == 'MEMBER_OF'}))
        # governance
        gv = [r for r in mine if r['type'] == 'GOVERNS' and r['to'] == nid]
        row['governance'] = 'high' if gv else 'unclear'
        row['governance_trust'] = _trust(gv)
        row['governance_detail'] = ''
        # conflict and coercion
        cc = [r for r in mine if r['type'] in HOSTILE_REL]
        row['conflict_coercion'] = ('high' if len({r['type'] for r in cc}) >= 2 else 'partial') if cc else _presence(False, 'conflict' in done)
        row['conflict_coercion_trust'] = _trust(cc)
        row['conflict_coercion_detail'] = ', '.join(sorted({r['type'] for r in cc}))
        if not cc and complete_lists and nid.startswith('ACT:'):
            # complete datasets: absent from UCDP (every state-based conflict with 25+ battle deaths a year) and from
            # the EU Sanctions Map (every EU and UN regime) means none of those exists; US or UK sanctions not covered
            row['conflict_coercion'], row['conflict_coercion_trust'] = 'no', 'reference'
            row['conflict_coercion_detail'] = f'none per {complete_lists}'
        # connections (relations and arms; trade excluded)
        others = {x for r in mine for x in (r['from'], r['to']) if x != nid and nodes.get(x, {}).get('type') == 'actor'}
        others |= {x for r in arms.get(nid, []) for x in (r['subject'], r['object']) if x != nid}
        row['connections'] = 'high' if len(others) >= 5 else 'partial' if len(others) >= 2 else 'minimal' if others else 'none'
        row['connections_trust'] = ''
        row['connections_detail'] = f'{len(others)} counterparts' if others else ''
        if not ref['node'].startswith('ACT:'):  # de facto entities: only relations and visibility are meaningful
            for t in ('military_strength', 'economy_size', 'trade'):
                row[t], row[t + '_trust'], row[t + '_detail'] = 'none', '', 'not a statistical economy'
        row['score'] = round(100 * sum(VALUE.get(row[t], 0) for t in TOPICS) / len(TOPICS))
        rows.append(row)
    return rows


def summary(rows):
    """topic -> Counter of levels, over the 197 countries (de facto entities left out)."""
    out = {}
    for t in TOPICS:
        out[t] = Counter(r[t] for r in rows if r['node'].startswith('ACT:'))
    return out


COLUMNS = (['node', 'name', 'status', 'region', 'entity', 'score', 'last_reviewed', 'moves', 'harvest_items', 'feeds_based']
           + [c for t in TOPICS for c in (t, t + '_trust', t + '_detail')])


def write_csv(rows, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, delimiter=';', lineterminator='\n')
        w.writerow(COLUMNS)
        for r in rows:
            w.writerow([r.get(c, '') for c in COLUMNS])
    return path


def write_maps(rows, day, out_dir=None):
    """docs/coverage/coverage_score_<day>.svg and news_visibility_<day>.svg (band maps)."""
    from tools.board.maps import render_bands
    out_dir = out_dir or os.path.join(ROOT, 'docs', 'coverage')
    os.makedirs(out_dir, exist_ok=True)
    cs = [r for r in rows if r['node'].startswith('ACT:')]
    names = {r['node'][4:]: r['name'] for r in cs}
    teal = ['#e4f1f1', '#a8d3d5', '#4fa3a8', '#0b6970']
    sc = {r['node'][4:]: (0 if int(r['score']) < 20 else 1 if int(r['score']) < 40 else 2 if int(r['score']) < 60 else 3) for r in cs}
    when = f'{day[8:10]}.{day[5:7]}.{day[:4]}'
    paths = []
    p = os.path.join(out_dir, f'coverage_score_{day}.svg')
    with open(p, 'w', encoding='utf-8') as f:
        f.write(render_bands(sc, [('score under 20', teal[0]), ('20–39', teal[1]), ('40–59', teal[2]), ('60 and more', teal[3])],
                             f'What the world graph knows about each country · score 0–100 · {when}',
                             'Average of 8 topics: military strength, security ties, economy size, trade, economic alignment, '
                             'governance, conflict, connections.', names))
    paths.append(p)
    amber = ['#ffffff', '#f3dccb', '#dd9a6c', '#a8522a']
    hv = {r['node'][4:]: (0 if int(r['harvest_items']) == 0 else 1 if int(r['harvest_items']) < 20 else 2 if int(r['harvest_items']) < 100 else 3) for r in cs}
    p = os.path.join(out_dir, f'news_visibility_{day}.svg')
    with open(p, 'w', encoding='utf-8') as f:
        f.write(render_bands(hv, [('not named once', amber[0]), ('1–19 items', amber[1]), ('20–99', amber[2]), ('100 and more', amber[3])],
                             f'How often the harvest names each country · 14 days to {when}',
                             'Items whose title or summary names the country. Few items = little for refinement to find.', names))
    paths.append(p)
    return paths
