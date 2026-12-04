"""SVG world maps of the board (spec §4): one per dimension.

Encoding (dataviz method; validated palette, all-pairs, light surface, 3 hues max):
  fill hue  = top-level bloc: US blue, China orange, Russia aqua; EU (economic map) = US blue + horizontal lines;
              any other top-level bloc = neutral grey; non-aligned = light grey; no data = white with grey outline
  opacity   = firmness 0..3 -> 0.35 / 0.55 / 0.78 / 1.0
  45° hatch = the direct patron is a regional player (not the bloc itself); named in the tooltip and the table
Every country carries a <title> tooltip (name, patron, bloc, firmness). The report shows the table view.
"""
import json
import os

from .common import read_csv, wb_path

W, H = 1000, 470
TOP = 34  # room for the title above the map
LAT_TOP, LAT_BOT = 84.0, -58.0
HUE = {'USA': '#2a78d6', 'CHN': '#eb6834', 'RUS': '#1baf7a', 'EU': '#2a78d6'}
OTHER, NONE, SURFACE, INK = '#8a8f98', '#e3e5e8', '#fcfcfb', '#52514e'
OPACITY = {0: 0.35, 1: 0.55, 2: 0.78, 3: 1.0}
# Natural Earth ADM0_A3 codes that differ from the tile codes (or belong to a sovereign tile)
NE_TO_TILE = {'CYN': 'CYP', 'KOS': 'XKX', 'PSX': 'PSE', 'SOL': 'SOM', 'SDS': 'SSD', 'FLK': 'GBR', 'ATF': 'FRA'}
LABEL = {'USA': 'US camp', 'CHN': 'China camp', 'RUS': 'Russia camp', 'EU': 'EU camp', 'OTHER': 'regional bloc',
         'NONE': 'non-aligned'}


def _xy(lon, lat):
    lat = max(LAT_BOT, min(LAT_TOP, lat))
    return (lon + 180) / 360 * W, TOP + (LAT_TOP - lat) / (LAT_TOP - LAT_BOT) * H


def _path(geom):
    polys = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]
    out = []
    for poly in polys:
        for ring in poly:
            pts = [_xy(x, y) for x, y in ring]
            out.append('M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + 'Z')
    return ''.join(out)


def _esc(s):
    return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


def render(dimension, board_rows, names, title):
    geo = json.load(open(wb_path('geo', 'ne_110m_admin_0_countries.geojson'), encoding='utf-8'))
    rows = {r['tile']: r for r in board_rows if r['dimension'] == dimension}
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H + TOP + 70}" role="img" aria-label="{_esc(title)}" '
             f'font-family="system-ui, -apple-system, Segoe UI, sans-serif">',
             '<defs>'
             f'<pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
             f'<line x1="0" y1="0" x2="0" y2="6" stroke="#0b0b0b" stroke-opacity="0.45" stroke-width="1.6"/></pattern>'
             f'<pattern id="eu" width="6" height="5" patternUnits="userSpaceOnUse">'
             f'<line x1="0" y1="2.5" x2="6" y2="2.5" stroke="{SURFACE}" stroke-width="1.6"/></pattern>'
             '</defs>', f'<rect width="{W}" height="{H + TOP + 70}" fill="{SURFACE}"/>',
             f'<text x="12" y="22" font-size="17" font-weight="600" fill="#0b0b0b">{_esc(title)}</text>']
    for f in geo['features']:
        code = f['properties'].get('ADM0_A3')
        if code == 'ATA':
            continue
        tile = NE_TO_TILE.get(code, code)
        r = rows.get(tile)
        d = _path(f['geometry'])
        if not r:
            parts.append(f'<path d="{d}" fill="#ffffff" stroke="#b8bcc2" stroke-width="0.5"><title>{_esc(f["properties"].get("ADMIN", code))}: no data</title></path>')
            continue
        bloc, patron, firm = r['bloc'], r['patron'], int(r['firmness'] or 0)
        fill = NONE if bloc == 'NONE' else HUE.get(bloc, OTHER)
        op = 1.0 if bloc == 'NONE' else OPACITY[firm]
        tip = (f"{names.get(tile, tile)}: {LABEL.get(bloc, bloc + ' bloc')}"
               + (f" via {names.get(patron, patron)}" if patron not in (bloc, 'NONE') else '')
               + f", firmness {firm}" + (f" · change: {r['change']}" if r.get('change') else ''))
        parts.append(f'<g><title>{_esc(tip)}</title><path d="{d}" fill="{fill}" fill-opacity="{op}" stroke="{SURFACE}" stroke-width="0.6"/>')
        if bloc == 'EU':
            parts.append(f'<path d="{d}" fill="url(#eu)" stroke="none"/>')
        if patron not in (bloc, 'NONE', 'EU') and bloc != 'NONE':
            parts.append(f'<path d="{d}" fill="url(#hatch)" stroke="none"/>')
        parts.append('</g>')
    # legend
    present = sorted({r['bloc'] if r['bloc'] in HUE or r['bloc'] == 'NONE' else 'OTHER' for r in rows.values()},
                     key=lambda b: ['USA', 'EU', 'CHN', 'RUS', 'OTHER', 'NONE'].index(b))
    x, y = 12, H + TOP + 30
    for b in present:
        col = NONE if b == 'NONE' else (OTHER if b == 'OTHER' else HUE[b])
        parts.append(f'<rect x="{x}" y="{y - 11}" width="14" height="14" rx="2" fill="{col}"/>')
        if b == 'EU':
            parts.append(f'<rect x="{x}" y="{y - 11}" width="14" height="14" rx="2" fill="url(#eu)"/>')
        parts.append(f'<text x="{x + 20}" y="{y}" font-size="13" fill="#0b0b0b">{LABEL[b]}</text>')
        x += 30 + 8 * len(LABEL[b])
    parts.append(f'<rect x="{x}" y="{y - 11}" width="14" height="14" rx="2" fill="{OTHER}"/><rect x="{x}" y="{y - 11}" width="14" height="14" rx="2" fill="url(#hatch)"/>'
                 f'<text x="{x + 20}" y="{y}" font-size="13" fill="#0b0b0b">via a regional patron</text>')
    parts.append(f'<text x="12" y="{y + 24}" font-size="12" fill="{INK}">Shade = firmness (pale: contested or leaning; solid: locked). '
                 f'Only moves change the board; statements do not. Hover a country for details.</text>')
    parts.append('</svg>')
    return '\n'.join(parts)


HOLDER_LABEL = {'CHN': 'China', 'USA': 'the US', 'EU': 'the EU', 'RUS': 'Russia'}


def render_leverage(holder, board_rows, names, title):
    """One holder per map (spec §4, amendment 04.12.2026): countries where `holder` holds the biggest economic
    leverage, i.e. could hurt them most. Single hue (the holder's), shade = how far ahead of the second holder."""
    geo = json.load(open(wb_path('geo', 'ne_110m_admin_0_countries.geojson'), encoding='utf-8'))
    rows = {r['tile']: r for r in board_rows if r['dimension'] == 'leverage'}
    hue = HUE.get(holder, OTHER)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H + TOP + 84}" role="img" aria-label="{_esc(title)}" '
             f'font-family="system-ui, -apple-system, Segoe UI, sans-serif">',
             f'<rect width="{W}" height="{H + TOP + 84}" fill="{SURFACE}"/>',
             f'<text x="12" y="22" font-size="17" font-weight="600" fill="#0b0b0b">{_esc(title)}</text>']
    n = 0
    for f in geo['features']:
        code = f['properties'].get('ADM0_A3')
        if code == 'ATA':
            continue
        tile = NE_TO_TILE.get(code, code)
        r = rows.get(tile)
        d = _path(f['geometry'])
        if r and r['patron'] == holder:
            n += 1
            firm = int(r['firmness'] or 0)
            tip = (f"{names.get(tile, tile)}: biggest leverage held by {HOLDER_LABEL.get(holder, holder)}"
                   + (f", ahead of {names.get(r['second'], r['second'])}" if r.get('second') else '') + f" (strength {firm})")
            parts.append(f'<g><title>{_esc(tip)}</title><path d="{d}" fill="{hue}" fill-opacity="{OPACITY[firm]}" stroke="{SURFACE}" stroke-width="0.6"/></g>')
        else:
            label = 'no data' if not r else f"biggest leverage held by {names.get(r['patron'], r['patron'])}"
            parts.append(f'<path d="{d}" fill="{NONE}" stroke="{SURFACE}" stroke-width="0.6"><title>{_esc(names.get(tile, tile))}: {_esc(label)}</title></path>')
    y = H + TOP + 30
    parts.append(f'<rect x="12" y="{y - 11}" width="14" height="14" rx="2" fill="{hue}"/>'
                 f'<text x="32" y="{y}" font-size="13" fill="#0b0b0b">{n} countries where {_esc(HOLDER_LABEL.get(holder, holder))} could hurt them most</text>')
    parts.append(f'<text x="12" y="{y + 22}" font-size="12" fill="{INK}">Leverage = dependence on supplies or a market that is hard to replace '
                 f'(energy, critical materials, technology, food, export market).</text>')
    parts.append(f'<text x="12" y="{y + 38}" font-size="12" fill="{INK}">Shade = lead over the next holder. Exposure, not alignment. '
                 f'For EU members, only holders outside the EU count.</text>')
    parts.append('</svg>')
    return '\n'.join(parts)


def write_maps(edition, out_dir=None):
    latest = json.load(open(wb_path('board_latest.json'), encoding='utf-8'))
    out_dir = out_dir or wb_path('maps')
    os.makedirs(out_dir, exist_ok=True)
    paths = []
    names = latest.get('names', {})
    for dim, title in (('security', f'Security camps · edition {edition}'), ('economic', f'Economic camps (alignment) · edition {edition}')):
        if not any(r['dimension'] == dim and r['bloc'] != 'NONE' for r in latest['tiles']):
            continue
        p = os.path.join(out_dir, f'{dim}_{edition}.svg')
        with open(p, 'w', encoding='utf-8') as fh:
            fh.write(render(dim, latest['tiles'], names, title))
        paths.append(p)
    lev_rows = [r for r in latest['tiles'] if r['dimension'] == 'leverage'] or latest.get('leverage_view', [])
    for holder in ('CHN', 'USA', 'EU', 'RUS'):
        if not any(r['patron'] == holder for r in lev_rows):
            continue
        p = os.path.join(out_dir, f'leverage_{holder}_{edition}.svg')
        with open(p, 'w', encoding='utf-8') as fh:
            fh.write(render_leverage(holder, lev_rows, names, f'Biggest goods-trade leverage held by {HOLDER_LABEL[holder]} · edition {edition} (finance, services, technology control not measured)'))
        paths.append(p)
    return paths


def render_bands(values, bands, title, note, names=None):
    """A sequential map for audits: values = tile -> band index (0 = lowest), bands = [(label, colour)];
    tiles without a value are white. Used by the coverage audit (tools/refine/completeness.py)."""
    names = names or {}
    geo = json.load(open(wb_path('geo', 'ne_110m_admin_0_countries.geojson'), encoding='utf-8'))
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H + TOP + 70}" role="img" aria-label="{_esc(title)}" '
             f'font-family="system-ui, -apple-system, Segoe UI, sans-serif">', f'<rect width="{W}" height="{H + TOP + 70}" fill="{SURFACE}"/>',
             f'<text x="12" y="22" font-size="17" font-weight="600" fill="#0b0b0b">{_esc(title)}</text>']
    for f in geo['features']:
        code = f['properties'].get('ADM0_A3')
        if code == 'ATA':
            continue
        tile = NE_TO_TILE.get(code, code)
        d = _path(f['geometry'])
        b = values.get(tile)
        label = bands[b][0] if b is not None else 'not assessed'
        fill = bands[b][1] if b is not None else '#ffffff'
        parts.append(f'<path d="{d}" fill="{fill}" stroke="#b8bcc2" stroke-width="0.4"><title>{_esc(names.get(tile, f["properties"].get("ADMIN", tile)))}: {_esc(label)}</title></path>')
    x, y = 12, H + TOP + 30
    for label, col in bands:
        parts.append(f'<rect x="{x}" y="{y - 11}" width="14" height="14" rx="2" fill="{col}" stroke="#b8bcc2" stroke-width="0.4"/>'
                     f'<text x="{x + 20}" y="{y}" font-size="13" fill="#0b0b0b">{_esc(label)}</text>')
        x += 34 + 7 * len(label)
    parts.append(f'<text x="12" y="{y + 24}" font-size="12" fill="{INK}">{_esc(note)}</text>')
    parts.append('</svg>')
    return '\n'.join(parts)
