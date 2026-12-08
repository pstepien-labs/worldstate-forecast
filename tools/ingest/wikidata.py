"""Wikidata (CC0) -> world graph: who governs each country, and memberships of organisations and treaties
(framework 4.2.0; roadmap phase 1, completeness). Wikidata is a reference source, not an official one: every record
written here carries props.dataset = DS:WIKIDATA, counts as "reference" in the coverage audit, and is checked in
phase 2. Where the graph already holds a membership from an official member list, Wikidata is only compared with it.

Governance: per country the current head of government (P6), else head of state (P35), without an end date
(preferred rank first, then the latest start). A government node ACT:GOV_<ISO3> GOVERNS the state; valid_from is the
head's start date when Wikidata gives it to the day. Countries that already have a GOVERNS relation are left alone.
Memberships: P463 "member of", no end date, for the organisations in sources/ingest/organisations.csv.
"""
import csv
import os
from datetime import date

from tools.graph.store import ROOT, Graph

from . import datasets
from .sparql import qid, query

ORGS = os.path.join(ROOT, 'sources', 'ingest', 'organisations.csv')
REF = os.path.join(ROOT, 'sources', 'refine', 'world_countries.csv')
BY = 'ingest-wikidata'
WD = 'https://www.wikidata.org/wiki/'
MANUAL_QID = {'XKX': 'Q1246', 'TWN': 'Q865', 'PSE': 'Q219060', 'VAT': 'Q237'}


def _rows(path):
    with open(path, encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader((l for l in f if not l.startswith('#')), delimiter=';'))


def country_items():
    """ISO3 -> every Wikidata item carrying the code (Denmark and the Kingdom of Denmark, the Netherlands and the
    Kingdom of the Netherlands): memberships and heads are read from all of them."""
    isos = [r['node'][4:] for r in _rows(REF) if r['node'].startswith('ACT:')]
    q = 'SELECT ?c ?iso WHERE { VALUES ?iso { ' + ' '.join(f'"{i}"' for i in isos) + ' } ?c wdt:P298 ?iso . }'
    out = {}
    for b in query(q, 'country_items'):
        out.setdefault(b['iso'], set()).add(qid(b['c']))
    for k, v in MANUAL_QID.items():
        out.setdefault(k, set()).add(v)
    return out


def country_qids():
    """ISO3 -> Wikidata item of the country (a sovereign-state item first where several carry the code)."""
    isos = [r['node'][4:] for r in _rows(REF) if r['node'].startswith('ACT:')]
    q = ('SELECT ?c ?iso ?sov WHERE { VALUES ?iso { ' + ' '.join(f'"{i}"' for i in isos) + ' } ?c wdt:P298 ?iso . '
         'BIND(EXISTS { ?c wdt:P31 wd:Q3624078 } AS ?sov) }')
    best = {}
    for b in query(q, 'countries'):
        c, iso, sov = qid(b['c']), b['iso'], b.get('sov') == 'true'
        rank = (sov, -int(c[1:]))
        if iso not in best or rank > best[iso][0]:
            best[iso] = (rank, c)
    out = {iso: c for iso, (_r, c) in best.items()}
    out.update({k: v for k, v in MANUAL_QID.items() if k not in out})
    return out


def _day(b, prefix):
    """YYYY-MM-DD when the time value is precise to the day (precision 11), else ''."""
    v, p = b.get(prefix), b.get(prefix + 'Prec')
    return v[:10] if v and p and int(p) >= 11 else ''


def heads(cq):
    vals = ' '.join(f'wd:{q}' for q in cq.values())
    q = ('SELECT ?c ?prop ?p ?pLabel ?start ?startPrec ?rank WHERE { VALUES ?c { ' + vals + ' } '
         'VALUES (?prop ?pp ?ps) { ("P6" p:P6 ps:P6) ("P35" p:P35 ps:P35) } '
         '?c ?pp ?s . ?s ?ps ?p ; wikibase:rank ?rank . FILTER(?rank != wikibase:DeprecatedRank) '
         'FILTER NOT EXISTS { ?s pq:P582 ?end } '
         'OPTIONAL { ?s pqv:P580 ?v . ?v wikibase:timeValue ?start ; wikibase:timePrecision ?startPrec } '
         'SERVICE wikibase:label { bd:serviceParam wikibase:language "en". } }')
    by = {}
    for b in query(q, 'heads'):
        key = (qid(b['c']), b['prop'])
        rank = (b['rank'].endswith('PreferredRank'), b.get('start', ''))
        if key not in by or rank > by[key][0]:
            by[key] = (rank, {'qid': qid(b['p']), 'label': b.get('pLabel', ''), 'since': _day(b, 'start')})
    return {k: v for k, (_r, v) in by.items()}


def memberships(cq, orgs):
    vals = ' '.join(f'wd:{q}' for q in cq.values())
    ovals = ' '.join(f'wd:{o["qid"]}' for o in orgs)
    q = ('SELECT ?c ?org ?start ?startPrec WHERE { VALUES ?c { ' + vals + ' } VALUES ?org { ' + ovals + ' } '
         '?c p:P463 ?s . ?s ps:P463 ?org ; wikibase:rank ?rank . FILTER(?rank != wikibase:DeprecatedRank) '
         'FILTER NOT EXISTS { ?s pq:P582 ?end } '
         'OPTIONAL { ?s pqv:P580 ?v . ?v wikibase:timeValue ?start ; wikibase:timePrecision ?startPrec } }')
    out = {}
    for b in query(q, 'members'):
        out[(qid(b['c']), qid(b['org']))] = _day(b, 'start')
    return out


def run(today=None, by=BY):
    today = today or date.today().isoformat()
    g = datasets.ensure(Graph(), by)
    nodes = g.nodes()
    cq = country_qids()
    names = {r['node'][4:]: r['name'] for r in _rows(REF) if r['node'].startswith('ACT:')}
    report = {'countries_matched': len(cq), 'governments_added': 0, 'governs_skipped_existing': 0,
              'memberships_added': 0, 'official_list_differences': {}, 'instruments_added': 0, 'no_head_found': []}
    active = {r['key'] for r in g.state_at(today)}
    src = lambda q: [{'url': WD + q, 'publisher': 'Wikidata', 'perspective': ''}]

    # ---------- governance ----------
    hd = heads(cq)
    new_nodes, new_edges = [], []
    for iso, c in sorted(cq.items()):
        if f'ACT:{iso}' not in nodes:
            continue
        gov = f'ACT:GOV_{iso}'
        if f'E:GOVERNS:{gov}:ACT:{iso}' in active:
            report['governs_skipped_existing'] += 1
            continue
        hg, hs = hd.get((c, 'P6')), hd.get((c, 'P35'))
        head = hg or hs
        if not head:
            report['no_head_found'].append(iso)
            continue
        props = {'state': f'ACT:{iso}', 'source': WD + c, 'dataset': 'DS:WIKIDATA'}
        if hg:
            props['head_of_government'] = f"{hg['label']} ({hg['qid']})"
        if hs:
            props['head_of_state'] = f"{hs['label']} ({hs['qid']})"
        if gov not in nodes:
            new_nodes.append({'id': gov, 'type': 'actor', 'kind': 'government',
                              'name': f"Government of {names.get(iso, iso)} ({head['label']})", 'props': props})
        since = head['since'] if head['since'] and head['since'] <= today else ''
        new_edges.append({'type': 'GOVERNS', 'from': gov, 'to': f'ACT:{iso}', 'observed': today, 'valid_from': since,
                          'props': {'dataset': 'DS:WIKIDATA', 'head': head['label'],
                                    'role': 'head of government' if hg else 'head of state'},
                          'sources': src(head['qid']) + src(c)})
    if new_nodes:
        g.add_nodes(new_nodes, by)
        nodes = g.nodes()
    report['governments_added'] = len(new_edges)

    # ---------- memberships ----------
    orgs = _rows(ORGS)
    items = country_items()
    item_iso = {q: iso for iso, qs in items.items() for q in qs}
    mem = memberships({q: q for q in item_iso}, orgs)
    inst = []
    for o in orgs:  # multilateral: an organisation, not a bilateral treaty (the board needs a named lead to tie members)
        n = nodes.get(o['node'])
        if o['node'].startswith('INS:') and (not n or not (n.get('props') or {}).get('multilateral')):
            props = dict((n or {}).get('props') or {}, source=(n or {}).get('props', {}).get('source') or WD + o['qid'],
                         multilateral=True, wikidata=o['qid'])
            props.setdefault('aliases', [o['name'].split(' (')[0]])
            inst.append({'id': o['node'], 'type': 'instrument', 'kind': (n or {}).get('kind') or o['kind'],
                         'name': (n or {}).get('name') or o['name'], 'props': props})
    if inst:
        g.add_nodes(inst, by)
        nodes = g.nodes()
    report['instruments_added'] = len(inst)
    current = {(r['from'], r['to']) for r in g.state_at(today) if r['type'] == 'MEMBER_OF'}
    for o in orgs:
        wd_members = {f'ACT:{item_iso[c]}' for (c, org), _s in mem.items() if org == o['qid'] and c in item_iso}
        if o.get('official_list') == 'Y':  # compare only: the official list in the graph wins
            graph_members = {f for (f, t) in current if t == o['node']}
            report['official_list_differences'][o['node']] = {
                'only_in_wikidata': sorted(wd_members - graph_members), 'only_in_official_list': sorted(graph_members - wd_members)}
            continue
        for m in sorted(wd_members):
            if m not in nodes or (m, o['node']) in current:
                continue
            cs = [c for c in items.get(m[4:], ()) if (c, o['qid']) in mem]
            since = max((mem[(c, o['qid'])] for c in cs), default='')
            new_edges.append({'type': 'MEMBER_OF', 'from': m, 'to': o['node'], 'observed': today,
                              'valid_from': since if since and since <= today else '',
                              'props': {'dataset': 'DS:WIKIDATA'}, 'sources': src(cs[0]) + src(o['qid'])})
            report['memberships_added'] += 1
    if new_edges:
        g.assert_edges(new_edges, by)
    return report
