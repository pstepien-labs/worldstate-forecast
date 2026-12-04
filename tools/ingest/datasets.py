"""Dataset nodes: where measures come from (methodology v2.0 §15)."""
DATASETS = {
    'DS:WORLD_BANK_WDI': ('statistics', 'World Bank World Development Indicators',
                          {'url': 'https://api.worldbank.org/v2/', 'publisher': 'World Bank', 'licence': 'CC BY 4.0',
                           'indicators': {'gdp_usd': 'NY.GDP.MKTP.CD', 'milex_usd': 'MS.MIL.XPND.CD',
                                          'forces': 'MS.MIL.TOTL.P1', 'population': 'SP.POP.TOTL'}}),
    'DS:UN_COMTRADE': ('trade', 'UN Comtrade data API, HS (importer-reported; market channel exporter-reported)',
                       {'url': 'https://comtradeapi.un.org/data/v1/get/C/A/HS', 'publisher': 'United Nations Statistics Division',
                        'method': 'trade_value_usd: the reporting tile\'s imports from the partner in the channel\'s HS codes '
                                  '(flow M), or for the market channel its total exports to the partner (flow X); '
                                  'partner "areas not specified" left out'}),
}


def ensure(graph, by):
    """Add the dataset nodes the graph does not have yet."""
    have = graph.nodes()
    new = [{'id': k, 'type': 'dataset', 'kind': v[0], 'name': v[1], 'props': v[2]} for k, v in DATASETS.items() if k not in have]
    if new:
        graph.add_nodes(new, by)
    return graph


def ensure_economies(graph, codes, by):
    """Actor nodes (kind economy) for ISO3 codes that appear in a dataset but are not nodes yet."""
    have = graph.nodes()
    new = [{'id': f'ACT:{c}', 'type': 'actor', 'kind': 'economy', 'name': c, 'props': {'note': 'added from dataset partner codes'}}
           for c in sorted(set(codes)) if c and f'ACT:{c}' not in have]
    if new:
        graph.add_nodes(new, by)
    return [n['id'] for n in new]
