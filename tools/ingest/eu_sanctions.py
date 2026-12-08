"""EU Sanctions Map (European Commission; official) -> world graph: sanctions regimes in force against states and
occupied territories (framework 4.2.0; roadmap phase 1).

Each regime of https://www.sanctionsmap.eu lists its measures. A regime counts as a sanction against the state it
concerns only when it restricts more than named persons:
  sectoral        any restriction on trade, finance, investment, services, transport or a sector
  arms_embargo    arms export, import or procurement bans (with or without equipment bans)
  export_controls only equipment for internal repression, telecommunications surveillance or dual-use goods
Regimes made only of asset freezes, travel bans or claims bans target persons, not the state, and are not recorded as
SANCTIONS (they are counted in the run report). Thematic regimes (terrorism, cyber, human rights, chemical weapons) and
the EU blocking statute are left out. Issuer: the EU for EU regimes, the UN Security Council for UN regimes the EU
implements, both for "UN and EU". Two regimes concern occupied parts of Ukraine; they target territory nodes.
A regime "in view of the situation in" a country may in fact target non-state actors there (UN arms embargoes on
Somalia, Yemen, Lebanon, Haiti): the relation is recorded against the state, with that caveat in props.note.
"""
import json
import os
import time
from datetime import date

from tools.graph.store import Graph
from tools.harvester.net import Fetcher

from . import datasets
from .fetch import raw_path

API = 'https://www.sanctionsmap.eu/api/v1/regime'
PAGE = 'https://www.sanctionsmap.eu/#/main/details/{id}/'
BY = 'ingest-eu-sanctions'
PUB = 'EU Sanctions Map (European Commission)'
PERSONS = {'Asset freeze and prohibition to make funds available', 'Restrictions on admission', 'Prohibition to satisfy claims'}
ARMS = {'Arms export', 'Arms import', 'Arms embargo', 'Arms procurement', 'Firearms, their parts and essential components and ammunition',
        'Restrictions on military training and military cooperation', 'Inspections', 'Vigilance'}
EQUIPMENT = {'Restrictions on equipment used for internal repression', 'Telecommunications equipment', 'Dual-use goods export',
             'Embargo on dual-use goods'}
IGNORE = {'Cultural property', 'Other items', "Protection against the effects of the extra-territorial application of third-country's legislation"}
TERRITORIES = {  # regime id -> territory node (occupied parts of Ukraine)
    37: ('TER:CRIMEA', 'Crimea and Sevastopol', ['Crimea', 'Sevastopol', 'Крым', 'Крим']),
    52: ('TER:UKR_OCCUPIED_REGIONS', 'Russian-occupied parts of the Donetsk, Luhansk, Zaporizhzhia and Kherson oblasts',
         ['Donetsk', 'Luhansk', 'Zaporizhzhia', 'Kherson', 'Донецк', 'Луганск', 'Запорож', 'Херсон']),
}


def _get(f, url, cache):
    if os.path.exists(cache):
        return json.load(open(cache, encoding='utf-8'))
    r = f.get(url, headers={'Accept': 'application/json'})
    if not r.ok:
        raise SystemExit(f'EU Sanctions Map: {url} -> {getattr(r, "status", "?")}')
    data = json.loads(r.text())
    with open(cache, 'w', encoding='utf-8') as out:
        json.dump(data, out)
    return data


def regimes(f=None, refresh_day=None):
    f = f or Fetcher(min_delay=1)
    day = refresh_day or date.today().isoformat()
    lst = _get(f, API, raw_path('eu_sanctions', day, 'regimes.json'))['data']
    out = []
    for x in lst:
        out.append(_get(f, f"{API}/{x['id']}", raw_path('eu_sanctions', day, f"regime_{x['id']}.json"))['data'])
        time.sleep(0.2)
    return out


def scope(d):
    types = {(m.get('type') or {}).get('data', {}).get('title') for m in d['measures']['data']
             if isinstance(m.get('type'), dict) and isinstance(m['type'].get('data'), dict)} - {None}
    rest = types - PERSONS - ARMS - EQUIPMENT - IGNORE
    if rest:
        return 'sectoral'
    if types & ARMS:
        return 'arms_embargo'
    if types & EQUIPMENT:
        return 'export_controls'
    return 'individuals'


def run(today=None, by=BY):
    today = today or date.today().isoformat()
    g = datasets.ensure(Graph(), by)
    nodes = g.nodes()
    iso2 = {(n.get('props') or {}).get('iso2'): nid for nid, n in nodes.items() if n['kind'] == 'state'}
    add_nodes, edges, report = [], [], {'regimes': 0, 'recorded': 0, 'persons_only': [], 'not_state': [], 'unmapped': []}
    if 'ACT:UN' not in nodes:
        add_nodes.append({'id': 'ACT:UN', 'type': 'actor', 'kind': 'organisation', 'name': 'United Nations Security Council',
                          'props': {'aliases': ['UN Security Council', 'Security Council']}})
    current = {r['key'] for r in g.state_at(today)}
    for d in regimes():
        report['regimes'] += 1
        spec = d['specification']
        c = d['country']['data'] if isinstance(d['country']['data'], dict) else {}
        if not c.get('code') or spec.startswith(('Prohibiting the satisfying', 'Measures protecting against')):
            report['not_state'].append(d['id'])
            continue
        sc = scope(d)
        if sc == 'individuals':
            report['persons_only'].append(f"{d['id']} {c.get('code')}")
            continue
        target = None
        if d['id'] in TERRITORIES:
            tid, name, aliases = TERRITORIES[d['id']]
            if tid not in nodes and tid not in [n['id'] for n in add_nodes]:
                add_nodes.append({'id': tid, 'type': 'territory', 'kind': 'occupied', 'name': name,
                                  'props': {'state': 'ACT:UKR', 'aliases': aliases, 'source': PAGE.format(id=d['id'])}})
            target = tid
        else:
            target = iso2.get(c['code'])
        if not target:
            report['unmapped'].append(f"{d['id']} {c.get('code')}")
            continue
        ins = f"INS:EU_SANCTIONS_{d['id']}"
        if ins not in nodes:
            add_nodes.append({'id': ins, 'type': 'instrument', 'kind': 'sanctions_regime', 'name': spec[:160],
                              'props': {'source': PAGE.format(id=d['id']), 'dataset': 'DS:EU_SANCTIONS_MAP',
                                        'adopted_by': d['adopted_by']['data']['title']}})
        by_whom = {'EU': ['ACT:EU'], 'UN': ['ACT:UN'], 'UN and EU': ['ACT:UN', 'ACT:EU']}.get(d['adopted_by']['data']['title'], ['ACT:EU'])
        acts = [a for a in (d['legal_acts']['data'] or []) if str(a.get('url', '')).startswith('http')]
        srcs = [{'url': PAGE.format(id=d['id']), 'publisher': PUB}] + [{'url': acts[0]['url'], 'publisher': 'EUR-Lex'}] if acts else \
               [{'url': PAGE.format(id=d['id']), 'publisher': PUB}]
        note = '' if sc == 'sectoral' or target.startswith('TER:') else \
            'regime concerns the situation in the country; it may target non-state actors there'
        for issuer in by_whom:
            key = f'E:SANCTIONS:{issuer}:{target}:R{d["id"]}'
            if key in current:
                continue
            props = {'scope': sc, 'instrument': ins, 'qualifier': f'R{d["id"]}', 'dataset': 'DS:EU_SANCTIONS_MAP'}
            if note:
                props['note'] = note
            edges.append({'type': 'SANCTIONS', 'from': issuer, 'to': target, 'observed': today, 'props': props, 'sources': srcs})
            report['recorded'] += 1
    if add_nodes:
        g.add_nodes(add_nodes, by)
    if edges:
        g.assert_edges(edges, by)
    return report
