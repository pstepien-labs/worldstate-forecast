# Contributing

> **The project is closed (24.12.2026) and contributions are no longer reviewed.** See [CLOSURE.md](CLOSURE.md). Forks are welcome. Issues stay open only for legal, opt-out and takedown requests. The text below is kept for the record.

The project works in English.

## Welcome

- **Corrections to the World Board:** a tie or move that is missing, wrong or has ended, with the date and a source (use the "Correct the board" issue form). Fixes go into the world graph (`world_graph/`) as new records, filed as claims and checked against the evidence standard; computed camps are never edited by hand.
- Bug reports for `tools/graph/`, `tools/board/`, `tools/refine/`, `tools/ingest/` or `tools/scores.py`, with a sample record or row.
- Reports of a wrong fact or a dead link in an edition (date, publisher, URL of the correct source).
- Source suggestions for `sources/source_map.md` and `sources/harvest/feeds.csv`, especially actor-side (A) and third-party (T) perspectives in the actor's language.
- Methodology proposals — as issues; they are considered at the quarterly review.

## Rules

1. **Append-only.** Pull requests that edit or delete existing rows in `registry/forecasts.csv`, `benchmarks.csv` or `resolutions.csv`, in `world_board/board.csv`, or records in `world_graph/*.jsonl` will not be merged. A correction to a resolution = a new row with a higher `version`; a correction to the graph = an `end` or `retract` record, filed with `python3 -m tools.graph claim` and written by `promote`.
2. **The methodology in force is frozen** until the next quarterly review: v2.0, the World Board, from edition 05; v1.1 for edition 04 and v1.0 for editions 01–03 (`methodology/methodology_changes.md`). Proposals on the board rules (`world_board/weights.csv`, `world_board/instrument_leads.csv`), the relation types of the graph or move types are especially welcome.
3. **No git history rewrites** (rebase, force-push) on the main branch.
4. Formats per `CLAUDE.md` §5: CSV with `;` as separator, UTF-8 with BOM, probabilities 0.01–0.99.
5. Software is limited to the files under `tools/` and `scripts/` listed in `CLAUDE.md` §2 — Python standard library and bash only, no databases (the one exception is the git-ignored SQLite index that `python3 -m tools.graph index` rebuilds). Keep `python3 -m unittest discover -s tests -t .` passing, and run `python3 -m tools.harvester selftest` before proposing a harvester change.
6. Harvester sources: respect robots.txt and terms of use; no logins, paywall or block circumvention; no prediction-market or forecasting-service domains (`sources/harvest/forbidden_domains.txt`).

## Running your own edition

See `RUNBOOK.md`. Forking is the best way to run an independent forecast series.
