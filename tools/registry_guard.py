#!/usr/bin/env python3
"""Append-only guard for the public track record (framework 1.9, WP-05). Python standard library only.

  python3 tools/registry_guard.py <base-ref> [<head-ref>]     head defaults to the working tree

Fails (exit 1) if, between base and head:
  - any existing line of registry/forecasts.csv, benchmarks.csv, resolutions.csv, question_meta.csv (methodology v1.1 §4.6)
    or relations.csv changed, moved or disappeared
    (new lines may only be appended at the end);
  - the header of any registry CSV changed;
  - any field of an existing row of registry/questions.csv other than `status` and `notes` changed, or a row disappeared.
CLAUDE.md rule 3.7. Runs in CI on every push and locally before publishing.
"""
import csv
import io
import os
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
APPEND_ONLY = ('forecasts.csv', 'benchmarks.csv', 'resolutions.csv', 'question_meta.csv', 'relations.csv')
MUTABLE_QUESTION_FIELDS = {'status', 'notes'}


GRAPH_FILES = ('world_graph/nodes.jsonl', 'world_graph/edges.jsonl', 'world_graph/events.jsonl',
               'world_graph/measures.jsonl')  # §15 graph
BOARD_APPEND_ONLY = ('world_board/board.csv', 'world_board/moves.csv',  # methodology v2.0 (CLAUDE.md rule 3.19)
                     'staging/claims.jsonl', 'registry/question_subjects.csv') + GRAPH_FILES  # framework 4.0
# Framework 4.0.0 (owner decision 04.12.2026): the graph moved to schema 4. The schema-3 files were moved, unchanged,
# to world_graph/legacy/v3/ and are frozen; the new files started empty. A base on schema 3 is compared with the frozen
# copies, never with the schema-4 files (world_graph/VERSION marks schema 4).
LEGACY_V3 = {p: 'world_graph/legacy/v3/' + p.rsplit('/', 1)[1] for p in GRAPH_FILES}
# Tables replaced by the world graph on 04.12.2026 (framework 3.2.0 and 3.3.0): kept as written, never changed again.
FROZEN = ('world_board/curated/security_ties.csv', 'world_board/curated/economic_ties.csv', 'world_board/moves.csv',
          'world_board/structural.csv', 'world_board/leverage.csv', 'world_board/curated/nuclear.csv',
          'world_board/curated/power_projection.csv', 'world_board/curated/eu_members.csv')  # 4.0: EU members in the graph
# Framework 3.3.0 moved the frozen tables to world_board/legacy/: a path is read at its new place when the old is gone.
RENAMED = {p: 'world_board/legacy/' + p.rsplit('/', 1)[1] for p in FROZEN}


def load(ref, name):
    out = _load(ref, name)
    if out is None and name in RENAMED:
        out = _load(ref, RENAMED[name])
    return out


def _load(ref, name):
    rel = name if '/' in name else f'registry/{name}'
    if ref is None:
        p = os.path.join(ROOT, rel)
        if not os.path.exists(p):
            return None
        with open(p, encoding='utf-8-sig', newline='') as f:
            return f.read()
    r = subprocess.run(['git', '-C', ROOT, 'show', f'{ref}:{rel}'], capture_output=True)
    if r.returncode != 0:
        return None
    return r.stdout.decode('utf-8-sig')


def lines(text):
    return [l for l in text.replace('\r\n', '\n').split('\n') if l.strip()]


def check(base_ref, head_ref=None):
    problems = []
    base_v3 = load(base_ref, 'world_graph/VERSION') is None and load(head_ref, 'world_graph/VERSION') is not None
    for name in APPEND_ONLY + BOARD_APPEND_ONLY:
        b, h = load(base_ref, name), load(head_ref, name)
        if b is None:
            continue
        if base_v3 and name in LEGACY_V3:  # schema-3 base: its lines must be in the frozen copy, unchanged
            h = load(head_ref, LEGACY_V3[name])
            if h is None or lines(h) != lines(b):
                problems.append(f'{name}: schema-3 records must stay unchanged in {LEGACY_V3[name]}')
            continue
        if h is None:
            problems.append(f'{name}: file removed')
            continue
        bl, hl = lines(b), lines(h)
        for i, line in enumerate(bl):
            if i >= len(hl):
                problems.append(f'{name}: line {i + 1} removed: {line[:160]}')
                break
            if hl[i] != line:
                problems.append(f'{name}: line {i + 1} changed\n    was: {line[:160]}\n    now: {hl[i][:160]}')
                break
    for name in LEGACY_V3.values():  # framework 4.0: the schema-3 graph is frozen once moved
        b, h = load(base_ref, name), load(head_ref, name)
        if b is not None and (h is None or lines(b) != lines(h)):
            problems.append(f'{name}: frozen since 04.12.2026 (schema 3 of the world graph)')
    for name in FROZEN if load(base_ref, 'world_graph/edges.jsonl') is not None else ():  # only after the migration
        b, h = load(base_ref, name), load(head_ref, name)
        if b is not None and h is not None and lines(b) != lines(h):
            problems.append(f'{name}: frozen since 04.12.2026 (the world graph replaced it); write through python3 -m tools.graph')
    b, h = load(base_ref, 'questions.csv'), load(head_ref, 'questions.csv')
    if b is not None:
        if h is None:
            problems.append('questions.csv: file removed')
        else:
            br = list(csv.DictReader(io.StringIO(b), delimiter=';'))
            hr = {r['id']: r for r in csv.DictReader(io.StringIO(h), delimiter=';')}
            if br and hr and list(br[0].keys()) != list(next(iter(hr.values())).keys()):
                problems.append('questions.csv: header changed')
            for r in br:
                n = hr.get(r['id'])
                if n is None:
                    problems.append(f"questions.csv: question {r['id']} removed")
                    continue
                for k, v in r.items():
                    if k not in MUTABLE_QUESTION_FIELDS and n.get(k) != v:
                        problems.append(f"questions.csv: {r['id']} field '{k}' changed")
    for name in ('editions.csv',) + APPEND_ONLY:
        b, h = load(base_ref, name), load(head_ref, name)
        if b and h and lines(b)[:1] != lines(h)[:1]:
            problems.append(f'{name}: header changed')
    return problems


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    problems = check(argv[0], argv[1] if len(argv) > 1 else None)
    if problems:
        print('REGISTRY GUARD FAILED (CLAUDE.md rule 3.7):')
        for p in problems:
            print(' - ' + p)
        return 1
    print(f'registry guard OK: {argv[0]} -> {argv[1] if len(argv) > 1 else "working tree"} is append-only')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
