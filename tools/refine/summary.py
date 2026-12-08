"""Run file of a graph refresh, written in code from the claims log (staging/runs/<run>.md): what each tile's session
filed, what was promoted or rejected and why, and the moves recorded. No headlines, no quotes."""
import json
import os
from collections import defaultdict

from tools.graph import claims
from tools.graph.store import ROOT, Graph


def _tile(c):
    if '/' in c.get('run', ''):  # single-tile runs are labelled G-<date>/<ISO3>
        return 'ACT:' + c['run'].split('/', 1)[1]
    r = c['record']
    if str((r.get('props') or {}).get('state', '')).startswith('ACT:'):
        return r['props']['state']
    for k in ('node', 'to', 'from', 'actor', 'subject', 'object'):
        if str(r.get(k, '')).startswith('ACT:'):
            return r[k]
    return (r.get('targets') or ['?'])[0]


def write(run):
    log = claims.load()
    dec = {d['cid']: d for d in log if d['kind'] == 'decision'}
    mine = [c for c in log if c['kind'] == 'claim' and (c.get('run') == run or c.get('run', '').startswith(run + '/'))]
    by_tile = defaultdict(list)
    for c in mine:
        by_tile[c.get('tile') or _tile(c)].append(c)
    moves = Graph().moves()
    lines = [f'# Graph refresh {run}', '', f'{len(mine)} claims in {len(by_tile)} tiles; '
             f"{sum(1 for c in mine if dec.get(c['cid'], {}).get('decision') == 'promoted')} promoted, "
             f"{sum(1 for c in mine if dec.get(c['cid'], {}).get('decision') == 'rejected')} rejected, "
             f"{sum(1 for c in mine if c['cid'] not in dec)} pending.", '']
    for t in sorted(by_tile):
        lines.append(f'## {t}')
        for c in by_tile[t]:
            d = dec.get(c['cid'], {})
            r = c['record']
            what = {'record-move': lambda: f"move {r.get('id')} {r.get('type')}: {r.get('effect', '')[:140]}",
                    'assert-edge': lambda: f"{r.get('type')} {r.get('from')} -> {r.get('to')}",
                    'end-edge': lambda: f"end {r.get('key')} ({r.get('valid_to')})",
                    'retract-edge': lambda: f"retract {r.get('key')}: {r.get('notes', '')[:120]}",
                    'add-node': lambda: f"node {r.get('id')} ({r.get('name', '')[:60]})",
                    'measure': lambda: f"measure {r.get('metric')} {r.get('subject')}",
                    'checked': lambda: f"checked{' topics ' + ','.join(r.get('topics') or []) if r.get('topics') else ''}: {r.get('notes', '')[:140]}",
                    }.get(c['op'], lambda: c['op'])()
            status = d.get('decision', 'pending') + (f" ({d.get('reason', '')[:120]})" if d.get('decision') == 'rejected' else '')
            lines.append(f"- {c['cid']} {what} — {status}")
        lines.append('')
    rec = [m for m in moves.values() if any(c['op'] == 'record-move' and c['record'].get('id') == m['id'] for c in mine)]
    lines.append(f'## Moves recorded ({len(rec)})')
    lines += [f"- {m['id']} {m['date']} {m['type']} {m['actor']} -> {','.join(m['targets'])}: {m.get('effect', '')[:140]}" for m in rec] or ['- none']
    path = os.path.join(ROOT, 'staging', 'runs', f'{run}.md')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')
    return path
