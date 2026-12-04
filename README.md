# Worldstate Forecast — Calibrated Balance-of-Power Forecast

**Mission:** forecast the moves of the great powers more accurately than simple baselines, and prove it by measurement.

Public site: **https://pstepien-labs.github.io/worldstate-forecast/** · Latest report: [`editions/`](editions/) · Method: [methodology v2.0](methodology/methodology_v2.0.md)

## What it is (from edition 05, 03.12.2026: the World Board)

The world is read as a **board game of domination**. Every state is a tile of the board, and a few players try to extend their control over it. **Only moves change the board.** A move is a binding or physical act: troops and bases, laws, tariffs and sanctions in force, treaties, customs unions, governments replaced, supply and debt deals. Statements, threats, plans and summit language are signals, and they count for nothing.

Every two weeks an edition:

1. **Sweeps for moves** in five regional groups. Each move needs a primary source or two independent sources from different sides.
2. **Updates the world graph** (`world_graph/`, [methodology §15](methodology/methodology_v2.0.md)), the one append-only, time-stamped store behind everything:
   - **ties** between a player and a tile, each a typed, dated, sourced record: treaties, bases, trainers, arms shares, customs unions, currency pegs, sanctions, trade pacts, payment systems, blocs;
   - **moves**, as events;
   - **measures**, dated figures: each player's strength (GDP, military spending, forces, population, every year available), nuclear status, power projection, and the trade exposure of every pair by channel and year.

   New data is added, never written over: a tie that ends is closed, a revised figure is a new record, and the graph can be read as it stood at any date.
3. **Computes the board** from the graph by fixed, public rules (`world_board/weights.csv`). There are three views:
   - **security camps**: who protects or arms a country;
   - **economic camps**: who it acts with economically; the EU is one camp;
   - **leverage**: who could hurt it most, with one map per power, because exposure is not alignment.

   Each country gets a direct patron, a camp and a firmness from 0 (contested) to 3 (locked). Camps are never set by hand.
4. **Reports the shifts** with the moves that caused them, and the swing board: the countries most likely to move next.
5. **Forecasts board changes.** A few calibrated probabilities are frozen in an append-only registry before the outcome and scored with the Brier score against the board staying as it is.

Editions 01–04 used methodology v1.0 and v1.1: three blind forecasting lenses, a red team, and benchmarks against forecasting crowds. They remain as the earlier track record, and every methodology version is scored as its own cohort. The git history of the registry is the evidence that forecasts were not edited after the fact. Nothing here is investment, financial or political advice.

## How it runs

The project runs **unattended**:
- A local harvester collects news feeds, official pages, GDELT and primary datasets in about 18 languages. A headline is only a lead, never evidence.
- `scripts/autopilot.sh` (launchd) runs each edition with Claude Code as a sequence of stage sub-agents, each in its own clean context: 00, H, 01, BB (baseline), MS (moves sweep), BU (board update), BF (forecasts), 07 (report), 08 (quality control).
- The autopilot publishes the site from `docs/`. A critical quality-control item blocks publication.

Every stage records its provenance: framework version, methodology version, commit, prompt and model.

| Command | What it does |
|---|---|
| `python3 tools/pipeline.py status` | state of the current edition and the exact next step |
| `python3 -m tools.graph ties --tile POL` | the ties of a country in the world graph, with sources |
| `python3 -m tools.graph history --metric gdp_usd --subject CHN` | a measure over time (also trade exposure: `--metric trade_exposure --subject CHN --object KEN --channel energy`) |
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
| `world_graph/` | the world graph: nodes (actors, instruments, datasets), edges (ties), events (moves) and measures (strength, trade exposure), append-only JSONL, written only through `python3 -m tools.graph` and the data refreshes |
| `world_board/` | tiles (`countries.csv`), rule weights, EU members, board snapshots (`board.csv`, append-only), latest board, maps; `legacy/` holds the frozen tables the graph replaced |
| `registry/` | questions, forecasts, resolutions, editions (append-only CSV) |
| `editions/` | every edition: sweeps, board update, forecasts, report, quality control, provenance |
| `prompts/` | stage instructions, e.g. BB, MS, BU, BF, `07_report_v2` (v2.0) and 00–08 (v1.x) |
| `tools/` | `graph/` (world graph), `board/` (board data, camps, maps), `harvester/`, `pipeline.py`, `scores.py`, `site.py`, `registry_guard.py`, `autopilot.py`; Python standard library only |
| `docs/` | the public site and open data (GitHub Pages) |
| `world_model/` | the methodology v1.1 world model (edition 04), kept for the record |

## Rules that are never broken

1. **Append-only.** The registry, the board snapshots and the world graph are never edited; git confirms it (`tools/registry_guard.py`).
2. **Only sourced moves change the board.** A computed camp is never changed by hand; a wrong result is fixed in the sourced inputs or the rules.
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
