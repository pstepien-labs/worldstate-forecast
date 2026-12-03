# Calibrated Balance-of-Power Forecast — starter kit

**Mission:** forecast the moves of the great powers more accurately than simple baselines — and prove it by measurement.

> **From edition 05 (03.12.2026): the World Board** (`methodology/methodology_v2.0.md`). The world as a board game of domination: every state is a piece of the board, a few players try to extend control over it, and **only moves** (troops and bases, laws, tariffs and sanctions in force, treaties, governments replaced, supply and debt deals) change it. Each edition publishes two maps of camps (security and economic leverage), the shifts with the moves that caused them, the swing board and a few calibrated forecasts on board changes. Editions 01–04 (methodology v1.0/v1.1) remain as the earlier track record.

*Calibrated Balance-of-Power Forecast* is an open, auditable process for forecasting great-power moves (USA, EU, Russia, China, Iran, Ukraine) with an AI agent (Claude Code) and **measuring** whether it beats simple baselines. Each two-weekly edition runs 10 stages: fact collection with three-perspective sourcing (Western / actor / third party), a world-model update (power ledger, move → counter-move chains, actor models; methodology v1.1), analysis, three blind forecasting "lenses", a red team, aggregation, freezing forecasts in an append-only CSV registry, benchmarking, and a report. Accuracy is scored with the Brier score, Brier skill score, calibration and bootstrap intervals (`tools/scores.py`, Python standard library only). The git history of the registry is the evidence that forecasts were not edited after the fact. Nothing here is investment advice.

The kit is a set of files for Claude Code plus three small tools (Python standard library only):

- a **local harvester** that collects news feeds, official pages, public Telegram channels, GDELT article lists and primary datasets continuously, across about 18 languages, resumably and observably;
- a **pipeline tool** that tells you the next step and records the **provenance** of every stage (framework version, methodology version, commit, prompt, model);
- the **scoring script**.

Everything else is instructions in Markdown and a registry in CSV.

> **Language note.** The project was run in Polish until 28.09.2026 and then translated into English in full (files, prompts, registry, editions 00–01). The method and all numbers are unchanged; the Polish originals remain at git tag `wydanie-01`. Details and the code mapping: `methodology/methodology_changes.md`.

## Quick start (local machine)

```bash
gh repo clone pstepien-labs/worldstate-forecast && cd worldstate-forecast   # private repo: gh auth login first
python3 -m tools.harvester selftest      # 21/21 checks
claude
```

Then, inside Claude Code:

| Type | When |
|---|---|
| `/gH start` | once — starts continuous background harvesting |
| `/edition` | every two weeks (on or after the date `/next` shows) — produces the whole edition and the report |
| `/next` | whenever unsure |
| `/learn` | optional, between editions — reviews past editions and proposes improvements |
| `/social` | optional — drafts X posts (signals against frozen forecasts, release threads); you post them |

Full procedure: **[RUNBOOK.md](RUNBOOK.md)**. Public site, contributions, support and X: **[LAUNCH.md](LAUNCH.md)**.

## Requirements

- Claude Code (CLI) with web search and fetch; macOS or Linux (Windows: WSL2).
- `git` and `python3` 3.9+ (no extra libraries).
- Optional: free API keys for primary data (`.env.example`); `pandoc` for a PDF of the report.

## Contents

| Path | What it is |
|---|---|
| `RUNBOOK.md` | Step-by-step guide: setup, harvest, edition, learning loop, troubleshooting |
| `CLAUDE.md` | Standing rules; Claude Code loads them automatically in every session in this directory |
| `VERSION` | Framework version (semantic versioning; scheme in `methodology/methodology_changes.md`) |
| `methodology/methodology_v1.1.md` | The method in force from edition 04 (approved 22.11.2026): questions come from a model of power, not from the headlines. `methodology_v1.0.md` (editions 01–03) stays unchanged |
| `world_model/` | Structural drivers D1–D13, power ledger (13 actors × 9 factors), move → counter-move chains, actor models, quiet-but-important list |
| `prompts/00–08, W, H, M, Q` | Stage instructions: edition stages, world model (W, between 02 and 03), harvest, mini-retrospective, quarterly review |
| `prompts/learning/L1–L5` | Learning loop: hindsight audit, performance by version, reasoning trace, sources, framework proposals |
| `.claude/commands/`, `.claude/agents/` | `/edition`, `/learn`, `/next`, `/gH`; single stages `/g00` … `/g08`, `/gL1` … `/gL5`, `/gM`, `/gQ`; the `stage-runner` sub-agent |
| `registry/*.csv` | Questions, forecasts, benchmarks, resolutions, sources, **editions** (append-only) |
| `sources/source_map.md`, `sources/harvest/` | Sources by actor and perspective; harvester configuration (feeds, datasets, keywords, source universe) |
| `tools/harvester/` | Local harvester (`python3 -m tools.harvester --help`) |
| `tools/pipeline.py` | Next step, provenance, edition register |
| `tools/scores.py` | Brier, BSS, calibration, directional bias, bootstrap; filters by edition and framework version |
| `scripts/harvest.sh` | Start / stop / status / tail of the background harvester |
| `tools/site.py`, `site/`, `docs/` | Public landing page and open data pack (GitHub Pages from `/docs`), rebuilt after every edition |
| `social/` | X post drafts and the log of signals against frozen forecasts |
| `editions/` | Edition 00 (starting point) and edition 01 (first full edition) |

## How one edition runs

Harvest continuously between editions. Then `/edition` runs the stages 00–08, each as a separate sub-agent with a clean context. Stages pass results through files. Stage 00 builds the harvest digest, stage 02 verifies its leads and fills the flagged gaps with web search, stage W (from methodology v1.1) updates the world model and proposes questions from it, and stages 03–06 reason and forecast blind. Stage 07 writes the report with a provenance line, and stage 08 checks everything and registers the edition. Details, times and recovery: [RUNBOOK.md](RUNBOOK.md).

## Schedule

**Edition 01 — state 23.09.2026: "Start-up with measurement"** (done).
- Full collection in four vector groups.
- Standing panel of 40 questions from the edition 00 proposals plus 33 open questions.
- About 40% of questions with a deadline around 06–07.10, so that edition 02 has its first resolutions.
- First blind forecasts of the three lenses, red team, freezing, benchmarks, report.

**Edition 02 — state on or after 07.10.2026: "First feedback loop".**
- Run it no earlier than 07.10: 23 questions have deadlines on 06–07.10.
- First resolutions and indicative scores.
- Collection in "changes and verification" mode: facts from 01 confirmed or removed with a reason.
- A larger share of actor-side sources for key events.

**Edition 03 — around 02.11.2026: "Before the cluster of dates".**
- Just before 03.11 (US elections), 10.11 (rare earths) and 18–19.11 (APEC). Many questions will resolve within three weeks — a good test.
- After the edition: `/gM` — mini-retrospective of the **process** (no change of method).

Then editions 04–06 (every two weeks) without changes to the method and the quarterly review `/gQ` around 21.12.2026.

## What you do

1. Keep the harvester running between editions (`scripts/harvest.sh status`).
2. Approve resolutions flagged VERIFY (a new row with a higher `version` in `registry/resolutions.csv`).
3. Accept or reject proposals from the learning loop (`/gL5`), the mini-retrospective and the quarterly review.
4. Once per edition, read `08_quality_control.md`: blindness violations, edits to the registry history, coverage and provenance gaps.

## Three rules that must not be broken

1. **Append-only registry.** The forecast history is the evidence; git confirms it.
2. **Forecast blindness.** The lenses and the red team see neither the benchmarks nor each other.
3. **Method frozen for a quarter.** Otherwise it is impossible to tell what helped. Every methodology version is scored as its own cohort.

## Disclaimer

The forecasts are probabilistic and for research purposes. This is not investment, financial or political advice. Facts come from the public sources given in the records; their content belongs to the publishers.

## Contributing

Issues and change proposals are welcome — details in [CONTRIBUTING.md](CONTRIBUTING.md). Two things are not negotiable: we do not edit existing registry rows, and we do not change the methodology in force outside the quarterly review. The one exception so far, methodology v1.1 on 22.11.2026, was approved by the owner and is scored as a separate cohort.

## License

- Code (`tools/`, `scripts/`): [MIT](LICENSE).
- Methodology, prompts, registry, editions and other content: [CC BY 4.0](LICENSE-CONTENT.md).
