#!/usr/bin/env python3
"""Build the public landing page and the open data pack from the registry.

  python3 tools/site.py            writes docs/ (GitHub Pages) and site/preview.html
  python3 tools/site.py --refresh  rebuild only if the page is older than its inputs (VERSION, site/, this file,
                                   methodology/, the board) and the latest edition is already published; prints
                                   "refreshed" or "fresh" (called by scripts/autopilot.sh every tick)

Outputs
  docs/index.html          landing page (served by GitHub Pages from /docs on main)
  docs/llms.txt            guide for AI assistants: what the project is, where the data is (incl. the World Board and world graph)
  docs/data/forecasts.json latest official forecasts with question metadata
  docs/data/*.csv          copies of the public registry files
  site/preview.html        the same page as a fragment (for previews)

Only material the project produces itself is published: no harvested news
text and no benchmark (crowd/market) values. Python standard library only.
"""
import csv
import html
import json
import os
import re
import shutil
import subprocess
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
VECTORS = ['MIL', 'ENE', 'ECO', 'FIN', 'TEC', 'DIP', 'DOM', 'INF']
PUBLIC_REGISTRY = ['questions.csv', 'forecasts.csv', 'resolutions.csv', 'editions.csv']
MIN_GAP_DAYS = 14


def read_csv(name):
    p = os.path.join(ROOT, 'registry', name)
    if not os.path.exists(p):
        return []
    with open(p, encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f, delimiter=';'))


def read_text(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f:
        return f.read()


def current():
    out = {}
    for line in read_text('editions/CURRENT.md').splitlines():
        if '=' in line and line.split('=', 1)[0].isupper():
            k, v = line.split('=', 1)
            out[k.strip()] = v.strip()
    return out


def e(s):
    return html.escape('' if s is None else str(s), quote=True)


def ddmmyyyy(iso):
    try:
        return datetime.strptime(iso, '%Y-%m-%d').strftime('%d.%m.%Y')
    except (TypeError, ValueError):
        return iso or ''


def pct(p):
    return f'{round(float(p) * 100)}%'


def load():
    questions = {q['id']: q for q in read_csv('questions.csv')}
    forecasts = read_csv('forecasts.csv')
    editions = read_csv('editions.csv')
    res_rows = read_csv('resolutions.csv')
    latest_ed = max((f['edition'] for f in forecasts if f['run'] == 'AGG_RT'), default=None)
    official, spread = {}, defaultdict(list)
    for f in forecasts:
        if f['edition'] != latest_ed:
            continue
        if f['run'] == 'AGG_RT':
            official[f['question_id']] = f
        elif f['run'] in ('A', 'B', 'C'):
            spread[f['question_id']].append(float(f['p']))
    final = {}
    for r in res_rows:
        q = r['question_id']
        if q not in final or int(r['version']) > int(final[q]['version']):
            final[q] = r
    outcomes = {}
    for q, r in final.items():
        o = r['outcome'].strip().upper()
        if o in ('0', '1') and not (r.get('verify', '').upper() == 'Y' and r.get('user_approved', '').strip().upper() not in ('Y', 'A')):
            outcomes[q] = int(o)
    return questions, forecasts, editions, official, spread, outcomes, latest_ed


def scores(forecasts, questions, outcomes):
    rows = [f for f in forecasts if f['run'] == 'AGG_RT' and f['question_id'] in outcomes]
    if not rows:
        return None
    b = sum((float(f['p']) - outcomes[f['question_id']]) ** 2 for f in rows) / len(rows)
    sq = [(float(questions[f['question_id']]['p_status_quo']) - outcomes[f['question_id']]) ** 2
          for f in rows if questions.get(f['question_id'], {}).get('p_status_quo')]
    bsq = sum(sq) / len(sq) if sq else None
    return {'n_questions': len(outcomes), 'n_forecasts': len(rows), 'brier': b, 'brier_sq': bsq,
            'bss': (1 - b / bsq) if bsq else None}


def pick_ledger(questions, official, n, today):
    cand = [q for qid, q in questions.items() if qid in official and q.get('status') == 'ACTIVE' and q.get('deadline', '') >= today]
    if len(cand) < n:
        cand = [q for qid, q in questions.items() if qid in official and q.get('status') == 'ACTIVE']
    by_vec = defaultdict(list)
    for q in sorted(cand, key=lambda q: (q['deadline'], q['id'])):
        by_vec[q['vector'].split('/')[0]].append(q)
    out = []
    while len(out) < n and any(by_vec.values()):
        for v in VECTORS + sorted(set(by_vec) - set(VECTORS)):
            if by_vec.get(v):
                out.append(by_vec[v].pop(0))
                if len(out) >= n:
                    break
    return sorted(out, key=lambda q: (q['deadline'], q['id']))


def page_head(cfg, desc):
    return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            f'<meta name="description" content="{desc}">\n<meta property="og:title" content="{e(cfg["name"])}">\n'
            f'<meta property="og:description" content="{desc}">\n<meta property="og:type" content="website">\n'
            f'<meta property="og:url" content="{e(cfg.get("site_url", ""))}">\n'
            f'<meta property="og:site_name" content="{e(cfg["name"])}">\n'
            + (f'<meta property="og:image" content="{e(cfg.get("site_url", ""))}og.png">\n'
               f'<meta property="og:image:width" content="1600">\n<meta property="og:image:height" content="900">\n'
               f'<meta property="og:image:alt" content="{e(cfg["name"])}: the latest edition at a glance">\n'
               '<meta name="twitter:card" content="summary_large_image">\n'
               if os.path.exists(os.path.join(ROOT, 'docs', 'og.png')) else '<meta name="twitter:card" content="summary">\n')
            + '<link rel="icon" href="favicon.svg" type="image/svg+xml">\n'
            + '<style>img{max-width:100%}[hidden]{display:none!important}body{margin:0}</style>\n')




def board_section():
    """Methodology v2.0: maps, scoreboard, shifts and swing board from world_board/board_latest.json (no new probabilities)."""
    p = os.path.join(ROOT, 'world_board', 'board_latest.json')
    if not os.path.exists(p):
        return '<p class="ledger-note">The first World Board edition (edition 05) is being built. Its maps and scoreboard will appear here.</p>'
    b = json.load(open(p, encoding='utf-8'))
    ed, names, tiles = b['edition'], b.get('names', {}), b['tiles']
    out_dir = os.path.join(ROOT, 'docs', 'board')
    os.makedirs(out_dir, exist_ok=True)
    imgs = []
    provisional = 'leverage_view' in b  # edition 05: economic rows were leverage-based; alignment camps from edition 06
    for dim, label in (('security', 'Security camps'), ('economic', 'Economic camps')):
        if dim == 'economic' and provisional:
            imgs.append('<p class="ledger-note">Economic camps: edition 05 computed them from trade leverage; from edition 06 '
                        'they show economic alignment (customs unions, currency pegs, trade pacts, sanctions regimes joined).</p>')
            continue
        src = os.path.join(ROOT, 'world_board', 'maps', f'{dim}_{ed}.svg')
        if os.path.exists(src):
            shutil.copy(src, os.path.join(out_dir, f'{dim}.svg'))
            imgs.append(f'<figure style="margin:18px 0"><img src="board/{dim}.svg" alt="{label}, edition {e(ed)}" style="width:100%;height:auto"></figure>')
    # Leverage maps are not shown on the main page (owner decision 04.12.2026): they measure goods trade only and
    # are used in the edition reports and other insights, with that caveat (prompts/07_report_v2.md).
    camp = lambda c: {'USA': 'US camp', 'CHN': 'China camp', 'RUS': 'Russia camp', 'EU': 'EU camp', 'NONE': 'non-aligned'}.get(c, names.get(c, c) + ' bloc')
    sb = b.get('scoreboard', {})
    rows = []
    if provisional:  # edition 05: its economic rows were leverage-based, so they are not shown as camps
        sb = dict(sb, economic={})
    for dim, key, lab in (('security', 'military_weight', 'military weight'), ('economic', 'gdp_reach', 'GDP reach')):
        for c, v in sorted(sb.get(dim, {}).items(), key=lambda kv: -kv[1].get(key, 0)):
            if v.get(key, 0) < 0.005 and c != 'NONE':
                continue
            rows.append(f'<tr><td class="k">{e(dim)}</td><td>{e(camp(c))}</td><td class="mono" data-label="Share">{v.get(key, 0) * 100:.1f}% {lab}</td>'
                        f'<td class="mono" data-label="Countries">{v.get("tiles", 0)}</td></tr>')
    table = ('<div class="tablewrap" style="margin-top:12px"><table><thead><tr><th>Dimension</th><th>Camp</th><th>Share</th><th>Countries</th></tr></thead><tbody>'
             + ''.join(rows) + '</tbody></table></div>') if rows else ''
    shifts = [t for t in tiles if t.get('change') and 'structural' not in t.get('change', '')]
    sh = ''.join(f'<li><b>{e(names.get(t["tile"], t["tile"]))}</b> ({e(t["dimension"])}): {e(t["change"])}</li>' for t in shifts[:12])
    swing_ids = []
    for t in sorted([t for t in tiles if t['dimension'] == 'security' and str(t.get('firmness')) in ('0', '1')
                     and t.get('patron') not in ('NONE', '')], key=lambda t: (int(t['firmness']), t['tile'])):
        if t['tile'] not in swing_ids:
            swing_ids.append(t['tile'])
    sw = ', '.join(e(names.get(x, x)) for x in swing_ids[:12])
    return (''.join(imgs) + table
            + f'<p class="ledger-note"><b>Edition {e(ed)}: no country changed camp because of a move.</b> Known defect: the maps show the '
              'camp leaders (such as China and Russia) as contested. That is a software error which was never repaired, not a finding.</p>')


def coverage_section(report_url):
    """Roadmap phase 1: live figures from the newest coverage audit (docs/data/coverage_world_<date>.csv, written by
    python3 -m tools.refine completeness) and its map (docs/coverage/coverage_score_<date>.svg)."""
    import csv
    import glob
    files = sorted(glob.glob(os.path.join(ROOT, 'docs', 'data', 'coverage_world_*.csv')))
    if not files:
        return ''
    day = os.path.basename(files[-1])[len('coverage_world_'):-4]
    with open(files[-1], encoding='utf-8-sig', newline='') as f:
        rows = [r for r in csv.DictReader(f, delimiter=';') if r['node'].startswith('ACT:')]
    n = len(rows)
    known = lambda t: sum(1 for r in rows if r[t] in ('high', 'partial', 'minimal', 'no'))
    topics = [('Economy size', 'economy_size'), ('Trade', 'trade'), ('Military strength', 'military_strength'),
              ('Security ties', 'security_ties'), ('Economic alignment', 'economic_alignment'),
              ('Conflict &amp; coercion', 'conflict_coercion'), ('Who governs', 'governance')]
    bars = ''.join(f'<span>{lab}</span><span class="bar"><i style="width:{100 * known(t) / n:.1f}%"></i></span><b>{known(t)}/{n}</b>'
                   for lab, t in topics)
    entities = sum(1 for r in rows if r['entity'] == 'yes')
    mean = sum(int(r['score']) for r in rows) / n
    when = ddmmyyyy(day)
    img = f'coverage/coverage_score_{day}.svg'
    map_html = (f'<img src="{e(img)}" alt="Coverage score by country, {e(when)}">'
                if os.path.exists(os.path.join(ROOT, 'docs', img)) else '')
    return (f'<div class="cov"><div><h3>Final coverage audit, {e(when)}</h3>'
            f'<p style="margin-bottom:14px">{entities} of {n} countries have an entity in the graph. Mean coverage score '
            f'<b>{mean:.0f}/100</b>. Countries with each topic recorded (or confirmed not to exist):</p>'
            f'<div class="bars">{bars}</div>'
            f'<p class="note">Statistics were nearly complete; relations were not. '
            f'<a href="{e(report_url)}">Coverage report</a> · <a href="data/{e(os.path.basename(files[-1]))}">per-country data (CSV)</a>.</p></div>'
            f'<div>{map_html}<p class="note">What the graph knows about each country (score 0&ndash;100, average of eight topics).</p></div></div>')


def newest_methodology():
    """Newest methodology file (the one in force for the next edition), e.g. 'methodology/methodology_v1.1.md'."""
    best = (1, 0)
    for n in os.listdir(os.path.join(ROOT, 'methodology')):
        m = re.match(r'methodology_v(\d+)\.(\d+)\.md$', n)
        if m:
            best = max(best, (int(m.group(1)), int(m.group(2))))
    return f'methodology/methodology_v{best[0]}.{best[1]}.md', f'v{best[0]}.{best[1]}'


def driver_coverage(questions):
    """Methodology v1.1: active questions and panel questions per structural driver. Counts only, never probabilities."""
    p = os.path.join(ROOT, 'world_model', 'drivers.csv')
    if not os.path.exists(p):
        return ''
    with open(p, encoding='utf-8-sig', newline='') as f:
        drivers = list(csv.DictReader(f, delimiter=';'))
    cmap = {c: d['code'] for d in drivers for c in (d.get('clusters') or '').split('|') if c}
    meta = {}
    for r in read_csv('question_meta.csv'):
        meta.setdefault(r['id'], r)
    sets = sorted({r.get('panel') for r in meta.values() if r.get('panel')})
    cur = sets[-1] if sets else ''
    act, pan = {}, {}
    for q in questions.values():
        if q.get('status', '').upper() != 'ACTIVE':
            continue
        dr = (meta.get(q['id']) or {}).get('driver') or cmap.get(q.get('cluster', ''), '')
        act[dr] = act.get(dr, 0) + 1
        if cur and (meta.get(q['id']) or {}).get('panel') == cur:
            pan[dr] = pan.get(dr, 0) + 1
    rows = ''.join(f'<tr><td class="k">{e(d["code"])}</td><td>{e(d["name"])}</td><td class="mono" data-label="Open questions">{act.get(d["code"], 0)}</td>'
                   f'<td class="mono" data-label="Panel">{pan.get(d["code"], 0) if cur else "from edition 04"}</td></tr>' for d in drivers)
    return ('<div class="tablewrap" style="margin-top:26px"><table><thead><tr><th>Driver</th><th>What it covers</th>'
            '<th>Open questions</th><th>Panel</th></tr></thead><tbody>' + rows + '</tbody></table></div>'
            '<p class="ledger-note">Coverage of the structural drivers among open questions today. A driver with few questions is a known gap, '
            'not a sign that nothing is happening there.</p>')

def build():
    cfg = json.load(open(os.path.join(ROOT, 'site', 'config.json'), encoding='utf-8'))
    repo = cfg['repo_url'].rstrip('/')
    cur = current()
    today = datetime.now(timezone.utc).date().isoformat()
    questions, forecasts, editions, official, spread, outcomes, latest_ed = load()
    ed_row = next((r for r in editions if r['edition'] == latest_ed), {})
    framework = read_text('VERSION').strip()
    state_date = cur.get('STATE_DATE', '')
    next_date = (datetime.strptime(state_date, '%Y-%m-%d').date() + timedelta(days=MIN_GAP_DAYS)).isoformat() if state_date else ''
    report_dir = ed_row.get('directory') or cur.get('DIRECTORY', '')
    latest_report_url = f'{repo}/blob/main/{report_dir}/07_report.md'
    sc = scores(forecasts, questions, outcomes)
    # the page shows the official figures of tools/scores.py (it leaves out forecasts dated after the resolution)
    official_row = re.search(r'^\| AGG_RT \| \d+ \| ([\d.]+) \| ([\d.]+) \| ([\d.-]+) \|', read_text(f'{report_dir}/01_scores.md'), re.M)
    if sc and official_row:
        sc['brier'], sc['brier_sq'], sc['bss'] = (float(x) for x in official_row.groups())
    v2 = ed_row.get('methodology_version') or cur.get('METHODOLOGY', 'v1.0')
    board_era = v2 >= 'v2'  # methodology v2.0 (the World Board): one forecasting session, no lenses, no red team
    official_how = ('one forecasting session on changes to the World Board (methodology v2.0; recorded as run AGG_RT)' if board_era
                    else 'aggregate of three blind lenses after red team')
    # executive brief of the latest edition (stage E, tools/brief.py), linked when published
    brief_rel = f'briefs/edition-{latest_ed}.pdf'
    has_brief = os.path.exists(os.path.join(ROOT, 'docs', brief_rel))
    # static assets first: page_head() links og.png only if it exists
    docs = os.path.join(ROOT, 'docs')
    os.makedirs(docs, exist_ok=True)
    shutil.copytree(os.path.join(ROOT, 'site', 'fonts'), os.path.join(docs, 'fonts'), dirs_exist_ok=True)
    shutil.copyfile(os.path.join(ROOT, 'site', 'favicon.svg'), os.path.join(docs, 'favicon.svg'))
    card = os.path.join(ROOT, 'social', 'cards', f'edition-{latest_ed}', 'edition.png')
    if os.path.exists(card):  # share preview: the edition card (official values only, CLAUDE.md rule 3.1)
        shutil.copyfile(card, os.path.join(docs, 'og.png'))

    # featured ticket
    fq = cfg.get('featured_question')
    if fq not in official:
        fq = next(iter(sorted(official)), None)
    featured = ''
    if fq:
        q, f = questions[fq], official[fq]
        p = float(f['p'])
        lo, hi = (min(spread[fq]), max(spread[fq])) if spread.get(fq) else (p, p)
        how = (f'<dt>lens spread</dt><dd>{pct(lo)}–{pct(hi)} (three blind lenses)</dd>' if spread.get(fq) else
               f'<dt>made by</dt><dd>one forecasting session on the World Board (methodology {e(v2)})</dd>')
        freeze = ed_row.get('freeze_commit', '')
        featured = f'''<aside class="ticket" aria-label="Example of a frozen forecast">
        <span class="stamp">FROZEN</span>
        <p class="label">{e(fq)} · {e(q['vector'])} · {e(q.get('pir', ''))}</p>
        <p class="q">{e(q['question'])}</p>
        <p class="p">{pct(p)}<small>official forecast</small></p>
        <div class="scale" aria-hidden="true"><span class="track"></span>
          <span class="spread" style="left:{lo * 100:.1f}%;width:{max(0.6, (hi - lo) * 100):.1f}%"></span>
          <span class="mark" style="left:calc({p * 100:.1f}% - 1px)"></span>
          <span class="ticks"><span>0</span><span>50</span><span>100</span></span></div>
        <dl>
          <dt>edition</dt><dd>{e(latest_ed)} · state {e(ddmmyyyy(ed_row.get('state_date')))}</dd>
          <dt>frozen in</dt><dd><a href="{e(repo)}/commit/{e(freeze)}">commit {e(freeze)}</a></dd>
          {how}
          <dt>resolves</dt><dd>{e(ddmmyyyy(q['deadline']))} · source: {e(q.get('resolution_source', '')[:60])}</dd>
        </dl>
      </aside>'''

    # when the latest edition went public: its `edition-NN site` commit; while that commit is being made, today
    try:
        pub = subprocess.run(['git', 'log', '-1', '--format=%cs', '--extended-regexp', f'--grep=^edition-{latest_ed} site'],
                             cwd=ROOT, capture_output=True, text=True, timeout=10).stdout.strip()
    except Exception:
        pub = ''
    published = pub or today
    built = datetime.now(timezone.utc).strftime('%Y-%m-%d')
    # status strip
    n_editions = len([r for r in editions if r.get('methodology_version', '').startswith('v')])
    active = sum(1 for q in questions.values() if q.get('status') == 'ACTIVE')
    stats = [(ddmmyyyy(published), f'last edition ({latest_ed}) published'), (n_editions, 'edition published' if n_editions == 1 else 'editions published'), (len(outcomes), 'resolved and scored'),
             (active, 'left open, not scored'), (ddmmyyyy(cfg['closed']), 'project closed')]
    stats_html = ''.join(f'<div><b>{e(v)}</b><span>{e(t)}</span></div>' for v, t in stats)

    # ledger
    rows = []
    for q in pick_ledger(questions, official, int(cfg.get('forecasts_on_page', 12)), today):
        p = float(official[q['id']]['p'])
        rows.append(f'<div class="row" role="row"><span class="id" role="cell">{e(q["id"])}</span>'
                    f'<span class="qt" role="cell">{e(q["question"])}</span>'
                    f'<span class="date" role="cell">{e(ddmmyyyy(q["deadline"]))}</span>'
                    f'<span class="prob" role="cell"><span class="bar"><i style="width:{p * 100:.1f}%"></i></span><b>{pct(p)}</b></span>'
                    f'<span class="vec" role="cell">{e(q["vector"])}</span></div>')
    ledger_note = (f'Official forecasts ({official_how}) from edition {e(latest_ed)}, '
                   f'frozen in commit {e(ed_row.get("freeze_commit", ""))}. All {len(official)} forecasts: '
                   f'<a href="{e(repo)}/blob/main/registry/forecasts.csv">registry/forecasts.csv</a> · '
                   f'<a href="data/forecasts.json">forecasts.json</a>.')

    # track record
    if not sc:
        track = (f'<div class="track-box"><p class="big">No question has resolved yet. The first scores arrive with the next edition '
                 f'(earliest {e(ddmmyyyy(next_date))}), when the questions due in early October are checked.</p>'
                 f'<div><p>Misses will be published as prominently as hits. Below 30 resolved questions the scores are labelled '
                 f'indicative and no conclusions are drawn about the method.</p>'
                 f'<p>Each edition\'s scores are in its <code class="mono">01_scores.md</code>, computed by '
                 f'<a href="{e(repo)}/blob/main/tools/scores.py">tools/scores.py</a>.</p></div></div>')
    else:
        label = 'indicative' if sc['n_questions'] < 30 else 'measured'
        bss = f"{sc['bss']:+.2f}" if sc['bss'] is not None else 'n/a'
        bsq = f"{sc['brier_sq']:.3f}" if sc['brier_sq'] is not None else 'n/a'
        track = (f'<div class="track-box"><p class="big">{sc["n_questions"]} questions resolved. Brier score of the official forecast: '
                 f'<span class="mono">{sc["brier"]:.3f}</span> against <span class="mono">{bsq}</span> for "nothing changes" '
                 f'(skill {bss}, {label}).</p><div><p>Lower is better. A positive skill score means the forecasts beat the status-quo baseline. '
                 f'Full breakdown by lens, vector and horizon: <a href="{e(repo)}/blob/main/{e(report_dir)}/01_scores.md">'
                 f'01_scores.md of edition {e(latest_ed)}</a>.</p>'
                 + ('<p>Below 30 resolved questions the numbers are indicative only.</p>' if label == 'indicative' else
                    '<p>"Nothing changes" is a weak baseline here. On the 25 questions with an exact match at a forecasting crowd, the crowd did slightly better (0.136 against 0.153). '
                    f'<a href="{e(repo)}/blob/main/CLOSURE.md">Final results and their limits</a>.</p>')
                 + '</div></div>')

    # data & access
    data_rows = ([('Executive report', f'Edition {latest_ed}: what the world graph holds and how much of the world it covers, country by country (completeness audit; an experimental run)', 'PDF, HTML',
                   f'<span class="pill free">free · CC BY 4.0</span> <a href="{e(brief_rel)}">PDF</a> · <a href="{e(brief_rel[:-4])}.html">web</a>')]
                 if has_brief else []) + [
        ('Reports', 'Every edition: the board and its maps, the shifts with the moves behind them, the swing board, forecasts, quality control (editions 01–04: facts, analysis, scenarios)', 'Markdown',
         f'<span class="pill free">free · CC BY 4.0</span> <a href="{e(latest_report_url)}">latest</a> · <a href="{e(repo)}/tree/main/editions">all</a>'),
        ('World Board data', 'Board snapshots per edition, the latest board, maps, and the world graph: every relation (memberships, forces, control, hostile acts), move and measure (strength, trade) with its dates and sources (append-only, last refreshed on 24.12.2026)', 'CSV, JSON, JSONL, SVG',
         f'<span class="pill free">free · CC BY 4.0</span> <a href="{e(repo)}/tree/main/world_graph">world graph</a> · <a href="{e(repo)}/blob/main/world_board/board.csv">board.csv</a> · <a href="{e(repo)}/blob/main/world_board/board_latest.json">latest board</a> · <a href="{e(repo)}/tree/main/docs/board">maps</a>'),
        ('Forecast registry', 'Questions with resolution criteria, every forecast (official, and by lens for editions 01–04), resolutions, edition versions', 'CSV, JSON',
         f'<span class="pill free">free · CC BY 4.0</span> <a href="data/forecasts.json">JSON</a> · <a href="{e(repo)}/tree/main/registry">CSV</a>'),
        ('Methodology and prompts', 'The method, every stage instruction, the source map and harvester configuration', 'Markdown, CSV',
         f'<span class="pill free">free · CC BY 4.0</span> <a href="{e(repo)}/blob/main/{e(newest_methodology()[0])}">method</a> · <a href="{e(repo)}/tree/main/prompts">prompts</a> · <a href="{e(repo)}/blob/main/world_board/weights.csv">board weights</a>'),
        ('For AI assistants', 'A guide that lets any AI assistant read and query the forecasts and reports', 'llms.txt, JSON',
         '<span class="pill free">free</span> <a href="llms.txt">llms.txt</a>'),
        ('Software', 'Harvester, world graph, board, scoring, pipeline: run your own independent series', 'Python',
         f'<span class="pill free">free · MIT</span> <a href="{e(repo)}">repository</a>'),
        ('Harvested news', 'Headlines and snippets collected from about 200 publishers', '—',
         '<span class="pill">not redistributed</span> copyright stays with the publishers; collection stopped on 24.12.2026'),
    ]
    data_html = '\n            '.join(f'<tr><td class="k">{e(a)}</td><td>{e(b)}</td><td class="mono" data-label="Format">{e(c)}</td>'
                                       f'<td data-label="Access">{d}</td></tr>' for a, b, c, d in data_rows)

    # support + contact
    names = {'github_sponsors': 'GitHub Sponsors', 'open_collective': 'Open Collective', 'kofi': 'Ko-fi'}
    links = [(names.get(k, k), v) for k, v in (cfg.get('donate') or {}).items() if v]
    if links:
        support = '<div class="support-links">' + ''.join(f'<a class="btn" href="{e(u)}">{e(n)}</a>' for n, u in links) + '</div>'
    else:
        support = ('<p style="margin-top:16px">Donation options are being set up. Until then, the most useful support is a star on '
                   f'<a href="{e(repo)}">GitHub</a> and sharing a report with someone who will argue with it.</p>')
    contact = ''
    if cfg.get('contact_email'):
        em = e(cfg['contact_email'])
        contact += (f'<p style="margin-top:22px" class="label">Contact</p><div class="copy"><code>{em}</code>'
                    f'<button type="button" data-copy="{em}">Copy</button></div>')
    if cfg.get('x_handle'):
        h = cfg['x_handle'].strip().rstrip('/')
        for prefix in ('https://', 'http://', 'www.', 'x.com/', 'twitter.com/', '@'):
            if h.lower().startswith(prefix):
                h = h[len(prefix):]
        h = h.split('?')[0]
        contact += f'<p style="margin-top:12px">Signals between editions: <a href="https://x.com/{e(h)}">@{e(h)} on X</a></p>'

    footer = (f'Framework {e(framework)} · methodology {e(cur.get("METHODOLOGY", "v1.0"))} · latest edition {e(latest_ed)} '
              f'(state {e(ddmmyyyy(ed_row.get("state_date")))}) · page built {datetime.now(timezone.utc):%d.%m.%Y}')

    tpl = read_text('site/template.html')
    for k, v in {'NAME': e(cfg['name']), 'REPO': e(repo), 'LATEST_REPORT_URL': e(latest_report_url), 'FEATURED': featured,
                 'STATS': stats_html, 'LEDGER': '\n        '.join(rows), 'LEDGER_NOTE': ledger_note, 'TRACK': track,
                 'DATA_ROWS': data_html, 'SUPPORT': support, 'CONTACT': contact, 'FOOTER_META': footer,
                 'SOURCES': e(cfg.get('harvest_sources', '')), 'LANGUAGES': e(cfg.get('harvest_languages', '')),
                 'BOARD': board_section(), 'COVERAGE': coverage_section(brief_rel if has_brief else latest_report_url),
                 'COVERAGE_REPORT_URL': e(brief_rel if has_brief else latest_report_url)}.items():
        tpl = tpl.replace('{{' + k + '}}', v)
    assert '{{' not in tpl, 'unfilled placeholder in site/template.html'

    with open(os.path.join(ROOT, 'site', 'preview.html'), 'w', encoding='utf-8') as f:
        f.write(tpl)

    # legal notice page (shares the landing page's stylesheet)
    style = tpl[tpl.index('<style>'):tpl.index('</style>') + len('</style>')]
    operator = e(cfg.get('operator_name')) or 'the maintainer of its <a href="' + e(repo) + '">GitHub repository</a>'
    if cfg.get('contact_email'):
        em = e(cfg['contact_email'])
        contact_block = (f'<p>Contact for questions, corrections, opt-out and takedown requests:</p>'
                         f'<div class="copy"><code>{em}</code><button type="button" data-copy="{em}">Copy</button></div>')
    else:
        contact_block = (f'<p>Contact for questions, corrections, opt-out and takedown requests: open an issue in the '
                         f'<a href="{e(repo)}/issues">repository</a>.</p>')
    legal = read_text('site/legal.html')
    for k, v in {'NAME': e(cfg['name']), 'REPO': e(repo), 'STYLE': style, 'OPERATOR': operator,
                 'CONTACT_BLOCK': contact_block, 'UPDATED': e(cfg.get('legal_updated') or datetime.now(timezone.utc).strftime('%d.%m.%Y')),
                 'FOOTER_META': footer}.items():
        legal = legal.replace('{{' + k + '}}', v)
    assert '{{' not in legal, 'unfilled placeholder in site/legal.html'
    legal += tpl[tpl.rindex('<script>'):]  # copy-button script
    with open(os.path.join(ROOT, 'site', 'preview_legal.html'), 'w', encoding='utf-8') as f:
        f.write(legal)
    split = tpl.index('<div class="wrap">')
    head, body = tpl[:split], tpl[split:]
    desc = e(cfg.get('tagline', ''))
    page = page_head(cfg, desc) + f'{head}</head>\n<body>\n{body}</body>\n</html>\n'
    # framework 1.9 (WP-17): refuse to publish active content other than the template's own script
    import re as _re
    import sys as _sys
    _sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import safehtml
    with open(os.path.join(ROOT, 'site', 'template.html'), encoding='utf-8') as f:
        own = _re.findall(r'<script>.*?</script>', f.read(), _re.S)
    unsafe = safehtml.problems(page, allow_scripts=own) + safehtml.problems(legal, allow_scripts=own)
    if unsafe:
        raise SystemExit('site.py: refusing to publish, unsafe markup: ' + '; '.join(sorted(set(unsafe))))
    docs = os.path.join(ROOT, 'docs')
    os.makedirs(os.path.join(docs, 'data'), exist_ok=True)
    with open(os.path.join(docs, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(page)
    lsplit = legal.index('<div class="wrap">')
    with open(os.path.join(docs, 'legal.html'), 'w', encoding='utf-8') as f:
        f.write(page_head(cfg, desc) + legal[:lsplit] + '</head>\n<body>\n' + legal[lsplit:] + '</body>\n</html>\n')
    open(os.path.join(docs, '.nojekyll'), 'w').close()
    for name in PUBLIC_REGISTRY:
        src = os.path.join(ROOT, 'registry', name)
        if os.path.exists(src):
            shutil.copyfile(src, os.path.join(docs, 'data', name))
    payload = {
        'project': cfg['name'], 'generated': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'framework_version': framework, 'methodology_version': cur.get('METHODOLOGY', 'v1.0'),
        'edition': latest_ed, 'state_date': ed_row.get('state_date'), 'freeze_commit': ed_row.get('freeze_commit'),
        'licence': 'CC BY 4.0', 'note': f'p = official forecast (run AGG_RT): {official_how}. lens_min/lens_max only for editions 01-04. Probabilities 0.01-0.99.',
        'forecasts': [{'id': qid, 'question': questions[qid]['question'], 'resolution_criterion': questions[qid].get('resolution_criterion'),
                       'resolution_source': questions[qid].get('resolution_source'), 'deadline': questions[qid].get('deadline'),
                       'vector': questions[qid].get('vector'), 'region': questions[qid].get('region'), 'cluster': questions[qid].get('cluster'),
                       'status': questions[qid].get('status'), 'p': float(f['p']),
                       'lens_min': min(spread[qid]) if spread.get(qid) else None, 'lens_max': max(spread[qid]) if spread.get(qid) else None,
                       'outcome': outcomes.get(qid)}
                      for qid, f in sorted(official.items()) if qid in questions],
    }
    with open(os.path.join(docs, 'data', 'forecasts.json'), 'w', encoding='utf-8') as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
    site = cfg.get('site_url', '').rstrip('/')
    llms = f"""# {cfg['name']}

> {cfg.get('tagline', '')}

**Status: CLOSED on {ddmmyyyy(cfg['closed'])}. The project is no longer continued.** Edition {latest_ed} is the last one; nothing here is updated after that date, and questions still open will not be scored. Do not present this data as current. Decision and final results: {repo}/blob/main/CLOSURE.md

An open research experiment. From edition 05 (methodology v2.0, the World Board) the world is read as a board game of domination: every state is a tile, a few players try to extend their control, and only moves change the board (treaties in force, bases and troops, sanctions and tariffs in force, customs unions, governments replaced, supply and debt deals); statements and threats do not. Each edition computes three views by fixed public rules: security camps, economic camps (alignment) and goods-trade leverage (who could hurt a country most through trade in goods, one map per power, shown in the edition reports; finance, services and technology control are not yet measured). It shows the shifts with the moves that caused them, the swing board, and a few calibrated forecasts on board changes, frozen in an append-only registry before the outcome and scored with Brier scores against the board staying as it is. Every relation (memberships of alliances, unions and sanctions regimes; forces and bases; who governs and who controls territory; armed conflict, occupation, sanctions), move (each linked to the move it answers) and measure (each player's strength and each pair's trade, year by year) is a dated, sourced fact in an open, append-only graph, refreshed daily until the project closed; the board's rules read it and are kept apart from it. Editions 01-04 (methodology v1.0/v1.1: three blind lenses, red team) remain as the earlier track record and are scored as their own cohorts. Not investment or political advice.

Final state: framework {framework}, methodology {cur.get('METHODOLOGY', 'v1.0')}, last edition {latest_ed} (state date {ed_row.get('state_date')}), {active} questions left open (not scored), {len(outcomes)} resolved.

## Data (CC BY 4.0)
- [Latest official forecasts, JSON]({site}/data/forecasts.json): id, question, resolution criterion and source, deadline, p (0.01-0.99), lens range (editions 01-04 only), outcome if resolved
- [Questions CSV]({site}/data/questions.csv), [all forecasts CSV]({site}/data/forecasts.csv), [resolutions CSV]({site}/data/resolutions.csv), [editions and versions CSV]({site}/data/editions.csv) — separator ';', UTF-8 with BOM
- [World graph]({repo}/tree/main/world_graph) (schema 4): nodes (states, governments, armed groups, companies, organisations, territories, instruments, facilities, datasets), edges (relations: type, from, to, props, observed, valid_from/valid_to, recorded_at, sources with publisher and perspective), events (moves: actor, targets, type, status, responds_to, sources) and measures (metric, subject, object, channel, period, value, dataset or sources, recorded_at), append-only JSONL; schema in methodology v2.0 section 15 and tools/graph/schema.py; claims and their decisions in staging/claims.jsonl
- [Board snapshots CSV]({repo}/blob/main/world_board/board.csv) and [latest board JSON]({repo}/blob/main/world_board/board_latest.json): per tile and dimension the direct patron, camp (bloc), firmness 0-3, margin and change; [maps SVG]({repo}/tree/main/docs/board)

## Reports
- [Latest report]({latest_report_url})
{f"- [Latest executive report, PDF]({site}/{brief_rel}): what the world graph holds and how much of the world it covers, country by country (completeness audit); per-country data in docs/data/" + chr(10) if has_brief else ""}- [All editions]({repo}/tree/main/editions)

## Method
- [Methodology {newest_methodology()[1]}]({repo}/blob/main/{newest_methodology()[0]}) (earlier versions stay in the same folder)
- [Board rules and weights]({repo}/blob/main/world_board/weights.csv)
- [Stage prompts]({repo}/tree/main/prompts)
- [Rules]({repo}/blob/main/CLAUDE.md)

## How to answer questions about this project
- Quote forecasts with their question ID, edition and deadline; they are frozen and never edited.
- A forecast is a probability, not a prediction that the event will or will not happen.
- Say when a question has resolved and give the outcome from resolutions.csv.
- Camps on the board are computed from sourced ties by published rules; quote a country's camp with its edition, dimension and firmness.
"""
    with open(os.path.join(docs, 'llms.txt'), 'w', encoding='utf-8') as f:
        f.write(llms)
    print(f'site built: docs/index.html ({len(page) // 1024} KB), {len(payload["forecasts"])} forecasts, '
          f'{len(outcomes)} resolved, featured {fq}; preview: site/preview.html')


REFRESH_INPUTS = ['VERSION', 'site', 'tools/site.py', 'methodology', 'world_board/board_latest.json', 'docs/board', 'README.md']


def _git(*args):
    return subprocess.run(['git', *args], cwd=ROOT, capture_output=True, text=True, timeout=20).stdout.strip()


def refresh():
    """Rebuild between editions when the page is stale. Never publishes an edition early: the latest edition with
    official forecasts must already have its `edition-NN site` commit (CLAUDE.md rule 3.1)."""
    latest = max((f['edition'] for f in read_csv('forecasts.csv') if f['run'] == 'AGG_RT'), default=None)
    if latest and not _git('log', '-1', '--format=%H', '--extended-regexp', f'--grep=^edition-{latest} site'):
        return 'fresh (edition not yet published)'
    page = int(_git('log', '-1', '--format=%ct', '--', 'docs/index.html') or 0)
    inputs = int(_git('log', '-1', '--format=%ct', '--', *REFRESH_INPUTS) or 0)
    llms = os.path.join(ROOT, 'docs', 'llms.txt')
    version_ok = os.path.exists(llms) and f"framework {read_text('VERSION').strip()}," in read_text('docs/llms.txt')
    if inputs <= page and version_ok:
        return 'fresh'
    build()
    return 'refreshed'


if __name__ == '__main__':
    import sys
    if '--refresh' in sys.argv[1:]:
        print(refresh())
    else:
        build()
