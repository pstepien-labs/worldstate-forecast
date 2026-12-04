"""Compute the World Board (spec §3–§4): tiles, military weight, security ties, leverage, camps, firmness, scoreboard.

Inputs (world_board/): countries.csv, structural.csv, weights.csv, curated/security_ties.csv, curated/eu_members.csv,
curated/nuclear.csv, curated/power_projection.csv, leverage.csv (from `leverage`), moves.csv.
Output: one snapshot per edition appended to board.csv, plus board_latest.json (for the report, the site and the maps).
"""
import math
from collections import defaultdict

from .common import append_csv, params, read_csv, read_json, wb_path, write_csv, write_json

BOARD_HDR = ['edition', 'tile', 'dimension', 'patron', 'bloc', 'firmness', 'top_tie', 'second', 'second_tie', 'margin',
             'challenger', 'challenger_streak', 'change', 'moves']
# Territories listed as economies by the World Bank: counted with their sovereign (spec §2).
TERRITORIES = {'ABW': 'NLD', 'ASM': 'USA', 'BMU': 'GBR', 'CHI': 'GBR', 'CUW': 'NLD', 'CYM': 'GBR', 'FRO': 'DNK',
               'GIB': 'GBR', 'GRL': 'DNK', 'GUM': 'USA', 'HKG': 'CHN', 'IMN': 'GBR', 'MAC': 'CHN', 'MAF': 'FRA',
               'MNP': 'USA', 'NCL': 'FRA', 'PRI': 'USA', 'PYF': 'FRA', 'SXM': 'NLD', 'TCA': 'GBR', 'VGB': 'GBR',
               'VIR': 'USA'}
EU = 'EU'


def fnum(x, default=0.0):
    try:
        v = float(x)
        return v if not math.isnan(v) else default
    except (TypeError, ValueError):
        return default


def tiles():
    """countries.csv rows that are tiles (states, not territories)."""
    rows = read_csv(wb_path('countries.csv'))
    if not rows:
        rows = [dict(r, tile='N' if r['iso3'] in TERRITORIES else 'Y', sovereign=TERRITORIES.get(r['iso3'], ''))
                for r in read_csv(wb_path('countries_base.csv'))]
    return [r for r in rows if r.get('tile', 'Y') == 'Y']


def eu_members():
    return {r['iso3'] for r in read_csv(wb_path('curated', 'eu_members.csv'))}


def military_weight(tile_ids, p=None):
    """Spec §3.1: share of spending, of forces and power projection, x nuclear multiplier, normalised to sum 1."""
    p = p or params()
    st = {r['iso3']: r for r in read_csv(wb_path('structural.csv'))}
    proj = {r['iso3']: fnum(r.get('score')) for r in read_csv(wb_path('curated', 'power_projection.csv'))}
    nuc = {r['iso3'] for r in read_csv(wb_path('curated', 'nuclear.csv'))}
    spend = {t: fnum(st.get(t, {}).get('milex_usd')) for t in tile_ids}
    forces = {t: fnum(st.get(t, {}).get('forces')) for t in tile_ids}
    # the projection table counts only once it covers the expeditionary powers (weights.csv min_projection_rows):
    # with one row (USA, edition 05) the whole 0.3 weight went to the US and gave it 74% of world military weight
    if len([v for v in proj.values() if v > 0]) < p.get('min_projection_rows', 5):
        proj = {}
    ts, tf, tp = sum(spend.values()) or 1, sum(forces.values()) or 1, sum(proj.values())
    w_s, w_f, w_p = p.get('mw_spending', .5), p.get('mw_forces', .2), p.get('mw_projection', .3)
    if not tp:  # no projection table yet: its weight goes to spending and forces in proportion
        w_s, w_f, w_p = w_s / (w_s + w_f), w_f / (w_s + w_f), 0.0
    mw = {}
    for t in tile_ids:
        v = w_s * spend[t] / ts + w_f * forces[t] / tf + (w_p * proj.get(t, 0) / tp if tp else 0)
        mw[t] = v * (p.get('mw_nuclear', 1.5) if t in nuc else 1.0)
    s = sum(mw.values()) or 1
    return {t: v / s for t, v in mw.items()}


def _ties(fname, pts, tile_ids):
    """tile -> {player: points} and (tile, player) -> indicators, from a curated, sourced tie table.
    Only verified rows count; a later row for the same (tile, player, indicator) supersedes (value 0 ends a tie)."""
    ties = defaultdict(lambda: defaultdict(float))
    flags = defaultdict(set)
    latest = {}
    for r in read_csv(wb_path('curated', fname)):
        if r.get('verified', 'Y').upper() != 'Y':
            continue
        t, pl, ind = r.get('tile'), r.get('player'), r.get('indicator')
        if t in tile_ids and pl != t and ind in pts:
            latest[(t, pl, ind)] = r
    for (t, pl, ind), r in latest.items():
        v = fnum(r.get('value'), 1.0)
        if v <= 0:
            continue
        ties[t][pl] += pts[ind] * (v if ind in ('arms',) else 1.0)
        flags[(t, pl)].add(ind)
    return ties, flags


def security_ties(tile_ids, p=None):
    """Security ties (spec §3.1) from curated/security_ties.csv."""
    p = p or params()
    pts = {'treaty': p.get('sec_treaty', 40), 'bases': p.get('sec_bases', 25), 'arms': p.get('sec_arms', 25),
           'trainers': p.get('sec_trainers', 10), 'exercises': p.get('sec_exercises', 5), 'mnna': p.get('sec_mnna', 20)}
    return _ties('security_ties.csv', pts, tile_ids)


ECON_BINDING = {'customs_union', 'currency'}


def economic_ties(tile_ids, p=None):
    """Economic alignment ties (spec §3.2, amendment 04.12.2026) from curated/economic_ties.csv: a shared economic
    camp, i.e. countries that act together economically, not who holds leverage."""
    p = p or params()
    pts = {'customs_union': p.get('eco_customs_union', 40), 'currency': p.get('eco_currency', 25),
           'sanctions': p.get('eco_sanctions', 25), 'fta': p.get('eco_fta', 20), 'payments': p.get('eco_payments', 15),
           'bloc': p.get('eco_bloc', 10)}
    return _ties('economic_ties.csv', pts, tile_ids)


def leverage(tile_ids, p=None):
    """tile -> {player: total leverage} from leverage.csv (EU members summed as player EU)."""
    p = p or params()
    eu = eu_members()
    lev = defaultdict(lambda: defaultdict(float))
    for r in read_csv(wb_path('leverage.csv')):
        a, b = r['supplier'], r['tile']
        if b not in tile_ids:
            continue
        player = EU if a in eu else a
        if player == b or (player == EU and b in eu):
            continue
        lev[b][player] += fnum(r['leverage']) * p.get('k_' + r['channel'], 1.0)
    return lev


def _rank(d, strength=None):
    # equal ties are broken by the stronger player, never by input order (edition 05: PRK, DJI)
    strength = strength or {}
    items = sorted(d.items(), key=lambda kv: (-round(kv[1], 9), -strength.get(kv[0], 0), kv[0]))
    top = items[0] if items else ('NONE', 0.0)
    second = items[1] if len(items) > 1 else ('', 0.0)
    return top, second


def _firmness(top, second, p, locked=False, econ=False):
    if top[0] == 'NONE' or top[1] <= 0:
        return 0
    if locked:
        return 3
    ratio = top[1] / second[1] if second[1] > 0 else float('inf')
    if econ and ratio >= p.get('firm_locked_econ', 3.0):
        return 3
    if ratio >= p.get('firm_aligned', 1.5):
        return 2
    if ratio >= p.get('firm_leaning', 1.2):
        return 1
    return 0


def _bloc(patron, patrons):
    seen, cur = set(), patron
    while cur in patrons and patrons[cur] not in ('NONE', '', cur) and cur not in seen:
        seen.add(cur)
        cur = patrons[cur]
    return cur


def compute(edition, prev=None, decisive=None, p=None):
    """Board rows for one edition. `prev`: {(tile, dim): previous row}; `decisive`: {(tile, dim): [move ids]}."""
    p = p or params()
    tl = tiles()
    ids = {r['iso3'] for r in tl}
    eu = eu_members()
    sec, flags = security_ties(ids, p)
    eco, eflags = economic_ties(ids, p)
    lev = leverage(ids, p)
    # A tie without a binding instrument (treaty, bases; customs union for the economy) makes a patron only if the
    # patron is clearly stronger than the client (weights.csv patron_ratio): buying arms from a power, or trading
    # with it, does not make a great power its client (dry run 03.12.2026: China -> Russia through arms imports).
    mw = military_weight(ids, p)
    st = {r['iso3']: r for r in read_csv(wb_path('structural.csv'))}
    gdp = {t: fnum(st.get(t, {}).get('gdp_usd')) for t in ids}
    gdp[EU] = sum(gdp.get(x, 0) for x in eu)
    ratio = p.get('patron_ratio', 2.0)

    def strong_enough(dim, tile, player):
        if dim == 'security':
            # a binding tie (treaty, bases) needs only a stronger patron: in a mutual treaty the weaker party is not
            # the patron (edition 05 baseline: Russia-DPRK treaty rows in both directions made DPRK Russia's patron)
            if {'treaty', 'bases'} & flags.get((tile, player), set()):
                return mw.get(player, 0) > mw.get(tile, 0)
            return mw.get(player, 0) >= ratio * mw.get(tile, 0)
        if dim == 'economic':
            if ECON_BINDING & eflags.get((tile, player), set()):
                return gdp.get(player, 0) > gdp.get(tile, 0)
            return gdp.get(player, 0) >= ratio * gdp.get(tile, 0)
        return True  # leverage: any holder counts, whatever its size (Korea can hurt Australia)
    prev, decisive = prev or {}, decisive or {}
    split = {r['iso3'] for r in tl if (r.get('split') or '').upper() == 'Y'}
    rows = []
    for dim, ties in (('security', sec), ('economic', eco), ('leverage', lev)):
        minimum = {'security': p.get('min_tie_security', 10), 'economic': p.get('min_tie_economic', 10),
                   'leverage': p.get('min_leverage', 0.002)}[dim]
        patrons, tmp = {}, {}
        for t in sorted(ids):
            d = {k: v for k, v in ties.get(t, {}).items() if v > 0 and strong_enough(dim, t, k)}
            if dim == 'economic' and t in eu:
                top, second, locked = (EU, 1.0), ('', 0.0), True  # owner rule: EU members are the EU camp
            else:
                top, second = _rank(d, mw if dim == 'security' else gdp)
                if top[1] < minimum:
                    top = ('NONE', top[1])
                locked = ((dim == 'security' and {'treaty', 'bases'} <= flags.get((t, top[0]), set()))
                          or (dim == 'economic' and 'customs_union' in eflags.get((t, top[0]), set())))
            cand = top[0]
            pr = prev.get((t, dim))
            challenger, streak, change, mv = '', 0, '', ''
            if pr and pr['patron'] != cand:
                old = pr['patron']
                old_tie = d.get(old, 0.0)
                margin_ok = top[1] >= old_tie * (1 + p.get('change_margin', 0.2))
                if (t, dim) in decisive:
                    change, mv = f'{old}->{cand} (decisive)', '|'.join(decisive[(t, dim)])
                elif margin_ok and pr.get('challenger') == cand and int(pr.get('challenger_streak') or 0) >= 1:
                    change = f'{old}->{cand} (margin, 2 editions)'
                else:
                    challenger, streak = (cand, (int(pr.get('challenger_streak') or 0) + 1) if pr.get('challenger') == cand else 1) if margin_ok else ('', 0)
                    cand, top = old, (old, old_tie)
                    second = max(((k, v) for k, v in d.items() if k != old), key=lambda kv: kv[1], default=('', 0.0))
            tmp[t] = dict(top=top, second=second, locked=locked, challenger=challenger, streak=streak, change=change, moves=mv)
            patrons[t] = cand
        leaders = {b for b in (_bloc(pa, patrons) for pa in patrons.values() if pa != 'NONE')}
        for t, x in tmp.items():
            top, second = x['top'], x['second']
            firm = _firmness(top, second, p, x['locked'], econ=dim == 'leverage')
            if t in split:  # spec §2/§3.4: a split tile is contested (edition 05: MMR, SOM, YEM showed 1-2)
                firm = 0
            if dim != 'leverage' and patrons[t] == 'NONE' and t in leaders:  # a camp leader with no patron: its own camp
                patrons[t], top, firm = t, (t, 0.0), 3
            pr = prev.get((t, dim))
            ch = x['change'] or (f"firmness {pr['firmness']}->{firm}" if pr and pr['patron'] == patrons[t] and str(pr['firmness']) != str(firm) else '')
            rows.append({'edition': edition, 'tile': t, 'dimension': dim, 'patron': patrons[t],
                         'bloc': ((patrons[t] if dim == 'leverage' else (t if patrons[t] == t else _bloc(patrons[t], patrons)))
                                  if patrons[t] != 'NONE' else 'NONE'), 'firmness': firm,
                         'top_tie': round(top[1], 6), 'second': second[0], 'second_tie': round(second[1], 6),
                         'margin': round(top[1] / second[1], 3) if second[1] > 0 else '', 'challenger': x['challenger'],
                         'challenger_streak': x['streak'], 'change': ch, 'moves': x['moves']})
    return rows


def previous_snapshot():
    rows = read_csv(wb_path('board.csv'))
    if not rows:
        return None, {}
    last = max(rows, key=lambda r: r['edition'])['edition']
    prev = {(r['tile'], r['dimension']): r for r in rows if r['edition'] == last}
    # a snapshot from before the split of 04.12.2026 (no 'leverage' rows) used 'economic' for leverage: not comparable
    if not any(d == 'leverage' for _t, d in prev):
        prev = {k: v for k, v in prev.items() if k[1] != 'economic'}
    return last, prev


def decisive_moves(since_edition):
    """(tile, dimension) -> move ids of decisive moves recorded for an edition after `since_edition`."""
    out = defaultdict(list)
    for m in read_csv(wb_path('moves.csv')):
        if m.get('decisive', '').upper() == 'Y' and m.get('edition', '') > (since_edition or ''):
            for dim in ('security', 'economic') if m.get('dimension') == 'both' else (m.get('dimension'),):
                out[(m['tile'], dim)].append(m['id'])
    return out


def scoreboard(rows, p=None):
    """Spec §4: camp shares by dimension (military weight, leverage reach by GDP, tile count) and NEP."""
    p = p or params()
    ids = {r['tile'] for r in rows}
    mw = military_weight(ids, p)
    st = {r['iso3']: r for r in read_csv(wb_path('structural.csv'))}
    gdp = {t: fnum(st.get(t, {}).get('gdp_usd')) for t in ids}
    tg = sum(gdp.values()) or 1
    out = {'security': defaultdict(lambda: {'tiles': 0, 'military_weight': 0.0}),
           'economic': defaultdict(lambda: {'tiles': 0, 'gdp_reach': 0.0}),
           'leverage': defaultdict(lambda: {'tiles': 0, 'gdp_reach': 0.0})}
    for r in rows:
        if r['dimension'] not in out:
            continue
        c = out[r['dimension']][r['bloc']]
        c['tiles'] += 1
        if r['dimension'] == 'security':
            c['military_weight'] += mw.get(r['tile'], 0)
        else:
            c['gdp_reach'] += gdp.get(r['tile'], 0) / tg
    # net economic power (spec §3.2): leverage held x size of the target minus leverage suffered x own size
    # lev[b][a] = leverage of a over b. Held by a: sum over b of lev[b][a] x GDP(b). Suffered by b (EU members
    # summed as EU): sum over a of lev[b][a] x GDP(b).
    lev = leverage(ids, p)
    eu = eu_members()
    nep = defaultdict(float)
    for b, d in lev.items():
        share_b = gdp.get(b, 0) / tg
        for a, v in d.items():
            nep[a] += v * share_b
            nep[EU if b in eu else b] -= v * share_b
    return {'security': {k: dict(v) for k, v in out['security'].items()},
            'economic': {k: dict(v) for k, v in out['economic'].items()},
            'leverage': {k: dict(v) for k, v in out['leverage'].items()},
            'net_economic_power': dict(sorted(nep.items(), key=lambda kv: -kv[1])[:20]),
            'military_weight_top': dict(sorted(mw.items(), key=lambda kv: -kv[1])[:20])}


def run(edition):
    """Compute and append the snapshot of `edition`; write board_latest.json. Refuses to overwrite an edition."""
    last, prev = previous_snapshot()
    if last == edition:
        raise SystemExit(f'board.csv already has edition {edition}; snapshots are append-only')
    rows = compute(edition, prev, decisive_moves(last))
    append_csv(wb_path('board.csv'), BOARD_HDR, rows)
    sb = scoreboard(rows)
    names = {r['iso3']: r['name'] for r in read_csv(wb_path('countries_base.csv'))}
    write_json(wb_path('board_latest.json'), {'edition': edition, 'previous': last, 'scoreboard': sb,
                                              'tiles': rows, 'names': names})
    return rows, sb
