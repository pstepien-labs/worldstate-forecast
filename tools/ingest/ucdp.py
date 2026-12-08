"""UCDP/PRIO Armed Conflict Dataset (Uppsala Conflict Data Program, CC BY 4.0) -> world graph: the armed conflicts
active in the dataset's latest year (framework 4.2.0; roadmap phase 1).

Citation: Davies, Shawn, Therese Pettersson & Magnus Öberg (2025) Organized violence 1989-2024, and the challenges
of identifying civilian victims. Journal of Peace Research 62(4); Gleditsch, Nils Petter et al. (2002) Armed Conflict
1946-2001: A New Dataset. Journal of Peace Research 39(5). Dataset version as downloaded (e.g. 26.1).

Mapping, per active conflict (intensity 1 -> clashes, 25-999 battle deaths a year; 2 -> war, 1,000 or more):
  interstate (type 2):        ARMED_CONFLICT side-A government -> side-B government, and for each state fighting
                              alongside a side (2nd parties) -> the governments of the other side
  intrastate (types 3 and 4): ARMED_CONFLICT government -> each non-state side (an armed-group node, created if the
                              graph has none: ACT:UCDP_<id>); states with troops alongside the government (UCDP
                              secondary parties, often contributors to a UN or regional mission): FORCES_PRESENCE
                              state -> the host country, not ARMED_CONFLICT; states backing the group:
                              PROXY_SUPPORT state -> group
Direction follows UCDP's side A -> side B; it does not say who started the fighting. `observed` is the last day of the
dataset year (the conflict was active then); valid_from is the start of the current episode when given to the day.
Every record carries props.dataset = DS:UCDP_ACD (reference data; the year lags by about a year).
"""
import csv
import io
import os
import re
import zipfile
from datetime import date

from tools.graph.store import Graph
from tools.harvester.net import Fetcher

from . import datasets
from .fetch import raw_path

URL = 'https://ucdp.uu.se/downloads/ucdpprio/ucdp-prio-acd-{v}-csv.zip'
BY = 'ingest-ucdp'
PUB = 'Uppsala Conflict Data Program'


def download(version='261', f=None):
    path = raw_path('ucdp', f'ucdp-prio-acd-{version}.zip')
    if not os.path.exists(path):
        f = f or Fetcher(min_delay=2)
        r = f.get(URL.format(v=version))
        if not r.ok:
            raise SystemExit(f'UCDP download failed ({getattr(r, "status", "?")}): {URL.format(v=version)}')
        with open(path, 'wb') as out:
            out.write(r.body)
    with zipfile.ZipFile(path) as z:
        name = [n for n in z.namelist() if n.endswith('.csv')][0]
        return list(csv.DictReader(io.StringIO(z.read(name).decode('utf-8'))))


def _govs(text):
    """'Government of Russia (Soviet Union), Government of Belarus' -> ['Russia', 'Belarus']"""
    return [re.sub(r'\s*\(.*?\)', '', x).strip() for x in re.findall(r'Government of ([^,]+(?:\([^)]*\))?)', text or '')]


def remodel_secondary(g, rows, year, by=BY):
    """Retract ARMED_CONFLICT records an earlier run wrote for secondary parties of intrastate conflicts (04.12-08.12.2026
    model), so that the run can record them as FORCES_PRESENCE."""
    from tools.refine import leads
    nodes = g.nodes()
    ms = leads.matchers(nodes)
    sec = set()
    for r in rows:
        if int(r['year']) == year and r['type_of_conflict'] in ('3', '4'):
            for nm in _govs(r['side_a_2nd']):
                hits = [n for n in leads.tiles_of(nm, ms, nodes) if nodes[n]['kind'] == 'state']
                if len(hits) == 1:
                    sec.add((hits[0], r['conflict_id']))
    out = []
    for rec in g.state_at(f'{year}-12-31'):
        p = rec.get('props') or {}
        if rec['type'] == 'ARMED_CONFLICT' and p.get('dataset') == 'DS:UCDP_ACD' and (rec['from'], p.get('ucdp_conflict_id')) in sec:
            out.append({'op': 'retract', 'key': rec['key'], 'notes': 'secondary party of an intrastate conflict (troops alongside '
                        'the government, often a UN or regional mission): re-modelled as FORCES_PRESENCE in the host country'})
    if out:
        g.assert_edges(out, by)
    return len(out)


def run(version='261', today=None, by=BY):
    from tools.refine import leads
    rows = download(version)
    year = max(int(r['year']) for r in rows)
    active = [r for r in rows if int(r['year']) == year]
    g = datasets.ensure(Graph(), by)
    nodes = g.nodes()
    ms = leads.matchers(nodes)

    def state(name):
        hits = [n for n in leads.tiles_of(name, ms, nodes) if nodes[n]['kind'] == 'state']
        return hits[0] if len(hits) == 1 else None

    def group(name, gid, loc_state):
        hits = [h for h in ms.hits(name) if nodes.get(h[3], {}).get('kind') == 'armed_group']
        if hits:
            return hits[0][3]
        nid = 'ACT:UCDP_' + re.sub(r'[^0-9A-Za-z]', '_', gid)
        if nid not in nodes:
            props = {'source': f'https://ucdp.uu.se/actor/{gid.split(",")[0].strip()}', 'dataset': 'DS:UCDP_ACD', 'ucdp_id': gid,
                     'aliases': [name]}
            if loc_state:
                props['state'] = loc_state
            g.add_nodes([{'id': nid, 'type': 'actor', 'kind': 'armed_group', 'name': name, 'props': props}], by)
            nodes[nid] = g.nodes()[nid]
        return nid

    obs = f'{year}-12-31'
    retracted = remodel_secondary(g, rows, year, by)
    current = {r['key'] for r in g.state_at(obs)}
    edges, unmapped, seen = [], [], set()

    def add(t, a, b, r):
        key = f'E:{t}:{a}:{b}'
        if not a or not b or a == b or key in current or key in seen:
            return
        seen.add(key)
        start = r.get('start_date2') if r.get('start_prec2') == '1' else ''
        props = {'dataset': 'DS:UCDP_ACD', 'ucdp_conflict_id': r['conflict_id'], 'year': year}
        if t == 'ARMED_CONFLICT':
            props['intensity'] = 'war' if r['intensity_level'] == '2' else 'clashes'
        if t == 'FORCES_PRESENCE':
            props['role'] = 'troops alongside the government in an armed conflict (UCDP secondary party; may be a UN or regional mission)'
        edges.append({'type': t, 'from': a, 'to': b, 'observed': obs, 'valid_from': start if start and start <= obs else '',
                      'props': props, 'sources': [{'url': f"https://ucdp.uu.se/conflict/{r['conflict_id']}", 'publisher': PUB}]})

    for r in active:
        a = [state(x) for x in _govs(r['side_a'])]
        a2 = [state(x) for x in _govs(r['side_a_2nd'])]
        b2 = [state(x) for x in _govs(r['side_b_2nd'])]
        for nm, st in zip(_govs(r['side_a']) + _govs(r['side_a_2nd']) + _govs(r['side_b_2nd']), a + a2 + b2):
            if not st:
                unmapped.append(nm)
        if r['type_of_conflict'] == '2':
            b = [state(x) for x in _govs(r['side_b'])]
            for nm, st in zip(_govs(r['side_b']), b):
                if not st:
                    unmapped.append(nm)
            for x in a + a2:
                for y in b + b2:
                    add('ARMED_CONFLICT', x, y, r)
        elif r['type_of_conflict'] in ('3', '4'):
            loc = state(re.sub(r'\s*\(.*?\)', '', r['location'].split(',')[0]))
            names = [x.strip() for x in r['side_b'].split(',') if x.strip()]
            ids = [x.strip() for x in r['side_b_id'].split(',') if x.strip()]
            for nm, gid in zip(names, ids or [r['side_b_id']] * len(names)):
                grp = group(nm, gid, loc)
                for x in a:
                    add('ARMED_CONFLICT', x, grp, r)
                for x in a2:
                    add('FORCES_PRESENCE', x, loc, r)
                for y in b2:
                    add('PROXY_SUPPORT', y, grp, r)
    if edges:
        g.assert_edges(edges, by)
    return {'version': version, 'year': year, 'active_conflicts': len(active), 'relations_added': len(edges), 'retracted': retracted,
            'unmapped_governments': sorted(set(unmapped))}
