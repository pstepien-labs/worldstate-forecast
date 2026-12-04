"""Downloads of structural datasets (methodology v2.0 §6): countries, World Bank indicators, bilateral trade by channel.

All downloads go through the harvester's polite fetcher (robots.txt, identified user agent, per-host delay) and are
cached as raw JSON under data/board_raw/ (git-ignored), so a fetch can be interrupted and resumed. Recording the
figures in the world graph is done by tools/ingest/ (worldbank.py, comtrade.py), never here.
"""
import json
import os
import time

from tools.harvester.net import Fetcher


ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
RAW = os.path.join(ROOT, 'data', 'board_raw')
COUNTRIES_BASE = os.path.join(ROOT, 'world_board', 'countries_base.csv')
# Economic channels: the HS codes whose trade measures a tile's dependence (methodology v2.0 §3.2). The criticality
# of each channel is a rule of the board (world_board/weights.csv, k_<channel>), not part of the data.
CHANNELS = {
    'energy': {'hs': ['2709', '2710', '2711', '2716']},
    'materials': {'hs': ['2805', '2846', '2844', '8105', '282520', '283691', '2504', '8112']},
    'technology': {'hs': ['8541', '8542', '8517', '8486']},
    'food': {'hs': ['1001', '1005', '1006', '3102', '3103', '3104', '3105']},
    'market': {'hs': ['TOTAL']},
}


def read_json(path, default=None):
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def write_json(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1, sort_keys=True)
    os.replace(tmp, path)


def write_csv(path, header, rows):
    import csv
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, delimiter=';', quoting=csv.QUOTE_MINIMAL, lineterminator='\n')
        w.writerow(header)
        for r in rows:
            w.writerow([r.get(k, '') for k in header])
    os.replace(tmp, path)


def raw_path(*p):
    path = os.path.join(RAW, *p)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    return path

WB_API = 'https://api.worldbank.org/v2'
CT_PREVIEW = 'https://comtradeapi.un.org/public/v1/preview/C/A/HS'
CT_PARTNERS = 'https://comtradeapi.un.org/files/v1/app/reference/partnerAreas.json'
# States the World Bank does not list as economies but that have their own authority (spec §13).
M49_ISO = {}
EXTRA = [{'iso3': 'TWN', 'name': 'Taiwan', 'region': 'East Asia & Pacific', 'note': 'not a World Bank economy; recognition flag'}]


def _get_json(f, url, cache, retries=4):
    if cache and os.path.exists(cache):
        return read_json(cache)
    for attempt in range(retries):
        r = f.get(url)
        if r.ok:
            try:
                data = json.loads(r.text())
            except ValueError:
                data = None
            if data is not None:
                if cache:
                    write_json(cache, data)
                return data
        if r.status in (429, 503) or r.skipped:
            time.sleep(20 * (attempt + 1))
            continue
        time.sleep(3)
    return None


def countries(f=None):
    """World Bank economies (not aggregates) + EXTRA -> world_board/countries_base.csv."""
    f = f or Fetcher(min_delay=1)
    data = _get_json(f, f'{WB_API}/country?format=json&per_page=400', raw_path('wb', 'countries.json'))
    rows = []
    for c in (data or [None, []])[1]:
        if (c.get('region') or {}).get('id') == 'NA':
            continue
        rows.append({'iso3': c['id'], 'name': c['name'], 'region': c['region']['value'],
                     'income': (c.get('incomeLevel') or {}).get('value', ''), 'note': ''})
    rows += [dict(r, income='') for r in EXTRA if r['iso3'] not in {x['iso3'] for x in rows}]
    write_csv(COUNTRIES_BASE, ['iso3', 'name', 'region', 'income', 'note'], rows)
    return rows


def comtrade_codes(f=None):
    """M49 partner code -> ISO3 (Comtrade reference)."""
    f = f or Fetcher(min_delay=1)
    data = _get_json(f, CT_PARTNERS, raw_path('comtrade', 'partnerAreas.json'))
    m = {}
    for r in (data or {}).get('results', []):
        iso = r.get('PartnerCodeIsoAlpha3')
        if iso and not r.get('isGroup') and iso not in ('W00',):
            m[int(r['id'])] = iso
    return m


def trade(reporters, year=2023, flows=('M',), channels=None, f=None, echo=print):
    """Bilateral trade by channel from the Comtrade public preview, one cached call per reporter, flow and channel.
    `reporters`: list of (iso3, m49). Resumable: cached calls are not repeated. Returns the number of calls made."""
    f = f or Fetcher(min_delay=2)
    calls = 0
    for ch, spec in (channels or CHANNELS).items():
        flow_list = ('X',) if ch == 'market' else flows
        for flow in flow_list:
            for iso, m49 in reporters:
                cache = raw_path('comtrade', str(year), ch, flow, f'{iso}.json')
                if os.path.exists(cache):
                    continue
                url = f"{CT_PREVIEW}?reporterCode={m49}&period={year}&cmdCode={','.join(spec['hs'])}&flowCode={flow}&includeDesc=false"
                data = _get_json(f, url, cache)
                calls += 1
                if data is None:
                    write_json(cache, {'error': 'no data', 'url': url})
                if calls % 25 == 0:
                    echo(f'comtrade: {calls} calls ({ch} {flow} {iso})')
    return calls


def trade_rows(year=2023):
    global M49_ISO
    if not M49_ISO:
        rep = read_json(raw_path('comtrade', 'Reporters.json'), {}) or {}
        M49_ISO = {r['reporterCode']: r['reporterCodeIsoAlpha3'] for r in rep.get('results', []) if r.get('reporterCodeIsoAlpha3')}
        M49_ISO[490] = 'TWN'
    """All cached Comtrade rows: (channel, flow, reporter_iso, partner_m49, cmd, value)."""
    base = os.path.join(RAW, 'comtrade', str(year))
    out = []
    if not os.path.isdir(base):
        return out
    for ch in os.listdir(base):
        for flow in os.listdir(os.path.join(base, ch)):
            for fn in os.listdir(os.path.join(base, ch, flow)):
                d = read_json(os.path.join(base, ch, flow, fn), {}) or {}
                for r in d.get('data') or []:
                    if r.get('partner2Code') not in (0, None) or r.get('motCode') not in (0, None) or r.get('customsCode') not in ('C00', None):
                        continue
                    rep = M49_ISO.get(int(r.get('reporterCode') or -1)) if fn.startswith('batch_') else fn[:-5]
                    if rep:
                        out.append((ch, flow, rep, int(r.get('partnerCode') or 0), str(r.get('cmdCode')), float(r.get('primaryValue') or 0)))
    return out


CT_DATA = 'https://comtradeapi.un.org/data/v1/get/C/A/HS'


def trade_keyed(reporters, key, year=2023, channels=None, batch=60, f=None, echo=print, prefix='batch_'):
    """Full Comtrade data API with a free subscription key (COMTRADE_API_KEY in .env): many reporters per call.
    Cached per channel, flow and batch under data/board_raw/comtrade/<year>/<channel>/<flow>/batch_NN.json."""
    f = f or Fetcher(min_delay=3)
    calls = 0
    for ch, spec in (channels or CHANNELS).items():
        flow = 'X' if ch == 'market' else 'M'
        for i in range(0, len(reporters), batch):
            part = reporters[i:i + batch]
            cache = raw_path('comtrade', str(year), ch, flow, f'{prefix}{i // batch:02d}.json')
            if os.path.exists(cache):
                continue
            url = (f"{CT_DATA}?reporterCode={','.join(str(m) for _, m in part)}&period={year}"
                   f"&cmdCode={','.join(spec['hs'])}&flowCode={flow}&partner2Code=0&motCode=0&customsCode=C00"
                   f"&maxRecords=100000&includeDesc=false")
            r = None
            for attempt in range(4):
                r = f.get(url, headers={'Ocp-Apim-Subscription-Key': key})
                if r.ok:
                    break
                time.sleep(30 * (attempt + 1))
            calls += 1
            if r is not None and r.ok:
                data = json.loads(r.text())
                write_json(cache, data)
                echo(f"comtrade {ch} {flow} batch {i // batch}: {data.get('count')} rows")
            else:
                echo(f"comtrade {ch} {flow} batch {i // batch}: FAILED {getattr(r, 'status', None)} {getattr(r, 'error', '')}")
    return calls
