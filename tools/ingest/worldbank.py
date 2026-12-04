"""World Bank indicators -> graph measures (gdp_usd, milex_usd, forces, population; every year the API returns)."""
from tools.graph.store import Graph
from tools.harvester.net import Fetcher

from . import datasets
from .fetch import WB_API, _get_json, raw_path

INDICATORS = {'gdp_usd': 'NY.GDP.MKTP.CD', 'milex_usd': 'MS.MIL.XPND.CD', 'forces': 'MS.MIL.TOTL.P1',
              'population': 'SP.POP.TOTL'}


def measures(key, code, rows, nodes):
    """World Bank API rows -> measure records for actors that are graph nodes (aggregates such as WLD are skipped)."""
    out = []
    for row in rows:
        iso, v = row.get('countryiso3code'), row.get('value')
        if not iso or v is None or f'ACT:{iso}' not in nodes:
            continue
        out.append({'metric': key, 'subject': f'ACT:{iso}', 'period': str(row['date']), 'value': float(v),
                    'dataset': 'DS:WORLD_BANK_WDI', 'props': {'indicator': code}})
    return out


def run(f=None, by='ingest-worldbank'):
    """Download (cached) and record; only observations that are new or changed are appended."""
    f = f or Fetcher(min_delay=1)
    g = datasets.ensure(Graph(), by)
    nodes = g.nodes()
    recs = []
    for key, code in INDICATORS.items():
        data = _get_json(f, f'{WB_API}/country/all/indicator/{code}?format=json&per_page=20000&mrv=6',
                         raw_path('wb', f'{code}.json'))
        if not data or len(data) < 2 or not data[1]:
            raise SystemExit(f'World Bank indicator {code} could not be downloaded; rerun `python3 -m tools.ingest worldbank`')
        recs += measures(key, code, data[1], nodes)
    return g.record_measures(recs, by)
