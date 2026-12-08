# Worldstate Forecast — Calibrated Balance-of-Power Forecast

**Mission:** forecast the moves of the great powers more accurately than simple baselines, and prove it by measurement.

Public site: **https://pstepien-labs.github.io/worldstate-forecast/** · Latest report: [`editions/`](editions/) · Method: [methodology v2.0](methodology/methodology_v2.0.md)

## Roadmap: where the project stands

The project works in three phases, in this order:

1. **Now: completeness and coverage of the world.** Every country in the world graph, and the basic facts for each: who governs, alliances and economic blocs, foreign forces, conflicts and sanctions, strength and trade. A coverage audit (`python3 -m tools.refine completeness`) runs daily and feeds the roadmap on the site: 40/100 on 04.12.2026, 67/100 on 08.12.2026 after the basic facts of every country were loaded from open datasets (Wikidata, UCDP, EU Sanctions Map), labelled as reference data until checked against primary sources, and 76/100 once absence was settled from complete datasets (no armed conflict, no EU or UN sanctions). [Coverage report](https://pstepien-labs.github.io/worldstate-forecast/briefs/edition-05.pdf).
2. **Next: data quality, consistency and trust.** Sourced start dates, second sources, consistency checks, finance and services data.
3. **Then: insights and forecasts**, read from a graph that is complete and trusted. Until then the World Board and its forecasts run as an experiment.

## What it is (from edition 05, 03.12.2026: the World Board)

The world is read as a **board game of domination**. Every state is a tile of the board, and a few players try to extend their control over it. **Only moves change the board.** A move is a binding or physical act: troops and bases, laws, tariffs and sanctions in force, treaties, customs unions, governments replaced, supply and debt deals. Statements, threats, plans and summit language are words, and they are not recorded.

**The foundation is the world graph** (`world_graph/`, [methodology §15](methodology/methodology_v2.0.md)): a current, queryable, append-only record of facts, not of anyone's reading of them.
- **Who:** states, governments, armed groups, companies, organisations, territories, treaties and other instruments, bases and other facilities.
- **What ties them:** memberships (of NATO, a customs union, a sanctions regime), forces and bases, proxy support, who governs and who controls territory, ownership, and hostile relations (armed conflict, occupation, sanctions imposed, diplomatic breaks). Each is dated and sourced.
- **Moves:** the acts that change the ties, each linked to the move it answers when it is a response.
- **Measures:** raw dated figures: GDP, military spending, forces, population, nuclear status, power projection, arms-import shares, and bilateral trade by channel.

Nothing is written over: a relation that ends is closed, a wrong record is retracted with its reason, a revised figure is a new record. History is built from now on. The same question gives the same answer to anyone: `python3 -m tools.graph tile MLI`, `levers CHN AUS`, `changes --since 2026-12-01`, `responses <move>`.

**Every day** the autopilot refreshes the graph: the harvest is matched to the graph's nodes, about a dozen countries are reviewed (those with fresh leads, and those reviewed longest ago; every country counts the same), and the facts found are filed as claims, checked against the evidence standard, then written. **Every two weeks** an edition:

1. **Closes the window**: a sweep for moves the daily refresh missed, in five regional groups. Each move needs a primary source or two independent sources from different sides.
2. **Computes the board** from the graph by fixed, public rules (`world_board/weights.csv`, `world_board/instrument_leads.csv`). There are three views:
   - **security camps**: who protects or arms a country;
   - **economic camps**: who it acts with economically; the EU is one camp;
   - **leverage**: who could hurt it most through trade in goods, with one map per power in the edition reports (not on the main page: finance, services and technology control are not measured yet), because exposure is not alignment.

   Each country gets a direct patron, a camp and a firmness from 0 (contested) to 3 (locked). Camps are never set by hand.
3. **Reports the shifts** with the moves that caused them, and the swing board: the countries most likely to move next.
4. **Forecasts board changes.** A few calibrated probabilities are frozen in an append-only registry before the outcome and scored with the Brier score against the board staying as it is.

Editions 01–04 used methodology v1.0 and v1.1: three blind forecasting lenses, a red team, and benchmarks against forecasting crowds. They remain as the earlier track record, and every methodology version is scored as its own cohort. The git history of the registry is the evidence that forecasts were not edited after the fact. Nothing here is investment, financial or political advice.

## How it runs

The project runs **unattended**:
- A local harvester collects news feeds, official pages, GDELT and primary datasets in about 18 languages. A headline is only a lead, never evidence.
- Every day `scripts/autopilot.sh` (launchd) runs the graph refresh (stage G) on a lower-cost model.
- Every two weeks it runs an edition with Claude Code as a sequence of stage sub-agents, each in its own clean context: 00, H, 01, BB (baseline), MS (moves sweep), BU (board update), BF (forecasts), 07 (report), 08 (quality control).
- The autopilot publishes the site from `docs/`. A critical quality-control item blocks publication.

Every stage records its provenance: framework version, methodology version, commit, prompt and model.

| Command | What it does |
|---|---|
| `python3 tools/pipeline.py status` | state of the current edition and the exact next step |
| `python3 -m tools.graph tile POL` | everything the graph holds about a country, with sources, and what it does not hold yet |
| `python3 -m tools.graph levers CHN AUS` | every relation, shared membership, flow and move between two actors |
| `python3 -m tools.graph changes --since 2026-12-01` | what the graph learned since a date |
| `python3 -m tools.graph responses <move id>` | the action-reaction chain around a move |
| `python3 -m tools.graph coverage` | per country: what is recorded and when it was last reviewed |
| `python3 -m tools.graph history --metric gdp_usd --subject CHN` | a measure over time (also trade: `--metric trade_value_usd --subject CHN --object KEN --channel energy`) |
| `python3 -m tools.refine plan` | today's work list for the graph refresh |
| `python3 -m tools.ingest reference` | reload the reference datasets: governments and memberships (Wikidata), armed conflicts (UCDP), sanctions (EU Sanctions Map) |
| `python3 -m tools.refine completeness --csv FILE` | coverage audit: every country of the world, 8 topics, level, trust, news visibility |
| `python3 -m tools.graph check` | re-validates every graph record (must print "graph OK") |
| `python3 -m tools.graph index` then `sql "SELECT …"` | query the graph through a rebuildable SQLite index (a cache, not committed) |
| `python3 -m tools.board status` / `build` / `maps` | board inputs, the computed board, the SVG maps |
| `python3 tools/scores.py` | Brier, skill score, calibration, bootstrap intervals |
| `scripts/autopilot.sh status` / `pause` / `resume` | the unattended cycle |

Full procedure: **[RUNBOOK.md](RUNBOOK.md)**. Standing rules: **[CLAUDE.md](CLAUDE.md)**.

## Contents

| Path | What it is |
|---|---|
| `methodology/` | `methodology_v2.0.md` (the World Board, in force from edition 05), v1.1 (edition 04), v1.0 (editions 01–03), and `methodology_changes.md` (every change, with versions) |
| `world_graph/` | the world graph (schema 4): nodes, edges (relations), events (moves) and measures, append-only JSONL, written only through claims (`python3 -m tools.graph claim` / `promote`) and dataset ingest (`python3 -m tools.ingest`); `legacy/v3/` holds schema 3, frozen |
| `staging/` | the claims refinement filed, with the decision on each (promoted or rejected, and why) |
| `world_board/` | the board's rules and results: tiles (`countries.csv`), rule weights, instrument leads, board snapshots (`board.csv`, append-only), latest board, maps; `legacy/` holds the frozen tables the graph replaced |
| `registry/` | questions, forecasts, resolutions, editions (append-only CSV) |
| `editions/` | every edition: sweeps, board update, forecasts, report, quality control, provenance |
| `prompts/` | stage instructions, e.g. G (daily graph refresh), BB, MS, BU, BF, `07_report_v2` (v2.0) and 00–08 (v1.x) |
| `tools/` | `harvester/` (news), `ingest/` (datasets), `refine/` (leads), `graph/` (store, claims, queries), `board/` (rules, camps, maps), `pipeline.py`, `scores.py`, `site.py`, `registry_guard.py`, `autopilot.py`; Python standard library only |
| `docs/` | the public site and open data (GitHub Pages) |
| `world_model/` | the methodology v1.1 world model (edition 04), kept for the record |

## Rules that are never broken

1. **Append-only.** The registry, the board snapshots and the world graph are never edited; git confirms it (`tools/registry_guard.py`).
2. **Only sourced moves change the board.** A computed camp is never changed by hand; a wrong result is fixed in the sourced facts or the rules. The graph holds facts; the rules are in `tools/board/` and `world_board/`.
3. **Method frozen for a quarter.** Changes go through the quarterly review and are versioned, so improvements can be told apart from luck.

## Requirements (to run your own series)

- Claude Code (CLI) with web search and fetch; macOS or Linux.
- `git` and `python3` 3.9+; no extra libraries.
- Optional free API keys (`.env.example`), e.g. UN Comtrade for the leverage view.

## Contributing

Issues are welcome: a missing or wrong tie or move (with a source), a source in your language, a challenge to a forecast, a bug. Details: [CONTRIBUTING.md](CONTRIBUTING.md).

> **Language note.** The project ran in Polish until 28.09.2026 and was then translated into English in full; the Polish originals remain at git tag `wydanie-01` (`methodology/methodology_changes.md`).

## License

- Code (`tools/`, `scripts/`): [MIT](LICENSE).
- Methodology, prompts, registry, world graph, board, editions and other content: [CC BY 4.0](LICENSE-CONTENT.md).
