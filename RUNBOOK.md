# Runbook — from a copy of the repository to the final report

You type only a handful of commands. Everything else runs by itself, and anything long can be interrupted and resumed with the same command.

| You type | When | What happens |
|---|---|---|
| `/gH start` | once, right after setup | The harvester starts collecting news and data in the background and keeps running for days |
| `/edition` | every two weeks, on or after the date `/next` shows | The whole edition runs, about 15 stages and 10–20 hours unattended, and ends with the report |
| `/next` | whenever you are unsure | Tells you what is running, what is finished, and what to type next |
| `/learn` | optional, between editions | Reviews past editions and proposes improvements for you to approve |
| `scripts/autopilot.sh install` | once (framework 1.9) | **Autopilot (the normal way):** editions run, are verified and are published without you (section 5) |

---

## 1. One-time setup (about 20 minutes)

### 1.1 Requirements

- macOS or Linux (on Windows use WSL2).
- `git`.
- Python 3.9 or newer (`python3 --version`).
- Claude Code: `curl -fsSL https://claude.ai/install.sh | bash`, then run `claude` once to log in.
- About 5 GB of free disk.

### 1.2 Get the repository

The repository is private, so log in to GitHub first (once):

```bash
brew install gh          # macOS; Linux: see https://cli.github.com
gh auth login            # GitHub.com → HTTPS → yes, authenticate Git → login with browser
gh repo clone pstepien-labs/worldstate-forecast
cd worldstate-forecast
git fetch --tags
```

Every command below is run inside the `worldstate-forecast` folder.

**Already have a copy?** Update it with `git pull --no-rebase` instead of cloning again. `--no-rebase` keeps your local commits (for example a source repair) and merges the update into them.

### 1.3 Optional free API keys

```bash
cp .env.example .env     # then edit .env
```

| Key | Adds |
|---|---|
| `HARVEST_CONTACT` | Your e-mail in the harvester's identification. Some sites that refuse anonymous bots then allow it |
| `AGSI_API_KEY` | EU, Polish and German gas storage |
| `EIA_API_KEY` | Brent price and US crude stocks |
| `FIRMS_MAP_KEY` | NASA satellite fire detections near refineries and ports |

You can skip all of them. Sources that need a missing key are skipped, not failed. Keys added later are picked up without a restart.

### 1.4 Check the installation

```bash
python3 -m tools.harvester selftest     # expect: 21/21 checks passed
```

---

## 2. Start harvesting (once)

```bash
claude
```

Then type:

```
/gH start
```

This takes 15–30 minutes the first time:
- it fetches every source once;
- if more than 20% fail, it repairs the source list (fixes addresses, disables sites that block bots, adds replacements) and commits the changes;
- it starts the harvester in the background.

The harvester keeps running after you close Claude Code.

What is normal:
- "Throttled" sources, mostly GDELT: the server asked us to slow down, and they are retried automatically later.
- A few disabled sources: sites that block automated access are never worked around.

To check on it at any time (no Claude needed):

```bash
scripts/harvest.sh status    # running? sources OK? recent errors
scripts/harvest.sh tail      # live log (Ctrl+C leaves the view; harvesting continues)
```

If the computer slept, restarted, or `status` says NOT RUNNING:

```bash
scripts/harvest.sh start     # resumes where it stopped; nothing is lost or duplicated
```

The computer has to be on and online for the harvester to collect.

---

## 3. Produce an edition (every two weeks)

Editions are **two weeks apart**, counted from the previous edition's **state date**: the day the report describes the world "as of". The rule exists so that the questions that come due in between can be resolved and scored in the next edition. Edition 01's state date is 23.09.2026, so **edition 02 can start on or after 07.10.2026**. `/next` always shows the exact date.

On that day:

```bash
claude
```

```
/edition
```

That is all. `/edition` then works through these steps:

1. It asks you one question: whether to pause for your approval of uncertain question resolutions, or continue and let you review them later.
2. It runs every stage in order, each as a separate sub-agent with a clean context: plan and harvest digest → resolutions and scores → facts in four topic groups → analysis → three independent forecasts → red team → aggregation and freezing → report → quality control.
3. It prints one progress line per stage. Each stage commits its own results to git.
4. It finishes with the location of the report and a short summary.

Practical notes:

- **Duration:** 10–20 hours of agent work. You can leave it running overnight.
- **Permissions:** Claude Code may ask you to approve some actions the first time. Choose "Yes, and don't ask again" for web search, web fetch and the project's own commands. File edits inside the project are pre-approved in `.claude/settings.json`.
- **Interrupted?** Closed window, lost connection, budget limit, Esc: just type `/edition` again. It continues from the first unfinished stage, and an interrupted stage continues from its gaps.
- **Result:** `editions/<date>_edition-NN/07_report.md`. The line under its title shows which framework version, methodology, models and harvest coverage produced it. The full stage-by-stage record is in `provenance.md` in the same folder.
- **Executive brief:** after stage 08, `/edition` also writes the brief (`docs/briefs/edition-NN.pdf` and `.html`) and the X cards (`social/cards/edition-NN/`). If it was skipped: `/gE`. It needs Google Chrome installed (used headless to render the PDF and the images).
- **Publishing (optional):** `git push` sends your commits to GitHub.

### Why so many stages

A single prompt cannot do this well:
- **Collecting** about 200 facts with three perspectives each needs more context than one session has.
- The three **forecasts** must not see each other, or they stop being independent.
- The **red team** must not see the benchmarks.
- From methodology v1.1 (edition 04), the **world model** (stage W) is its own stage. It updates the power ledger, the chains of moves and counter-moves, and the actor models from the facts. Stage 03 then builds the questions from it, so new questions are no longer chosen by news volume.

So `/edition` runs each stage in its own clean context and passes results only through files. You still type one command.

### Manual mode (optional)

You can run single stages yourself: `/g00 <date> <NN>`, `/g01`, `/g02 G1`…`G4`, `/gW` (from edition 04), `/g03`, `/g04 A`/`B`/`C`, `/g05`, `/g06`, `/g07`, `/g08`. Use one stage per session and type `/clear` between them. `/next` shows which stage is next. This is useful for re-running one stage or for debugging; normally `/edition` is simpler.

---

## 4. Learning loop (optional, between editions)

```
/learn latest        (or: /learn 01-03, /learn all)
```

It runs four reviews and then works with you on proposals:

| Review | What it checks |
|---|---|
| Hindsight audit | Facts that did not hold, and surprises the report missed |
| Accuracy | Results by lens, framework version and model |
| Reasoning trace | The biggest misses and hits |
| Sources | Coverage gaps and how reliable each source proved |

It then presents at most 5 improvement proposals and asks you to approve, reject or postpone each one. Approved process changes are applied with a new framework version. Changes to the method itself wait for the quarterly review (`/gQ`, around 21.12.2026).

Run it when questions have resolved: after edition 03 at the earliest, ideally with 30 or more resolved questions.

---

### Methodology v2.0, the World Board (from edition 05)

| Stage | What | Runner |
|---|---|---|
| 00, H, 01 | start, harvest digest, resolutions (v1.x and board questions) | stage-runner |
| BB G1–G5 | graph baseline: government, memberships, foreign forces, conflict and sanctions, arms, power projection per tile, as claims (first edition, then yearly, or when `world_board/BASELINE_DUE` exists) | stage-runner-light |
| MS G1–G5 | closes the window per region group: moves the daily refresh missed (only binding or physical acts) | stage-runner-light |
| BU | `python3 -m tools.board build` and `maps`; shifts, swing board, plausibility list | stage-runner |
| BF | 5–10 board forecasts in one session, then the freeze commit | stage-runner |
| 07, 08 | one-page report (`prompts/07_report_v2.md`), quality control | stage-runner |

Every input of the board lives in the **world graph** (`world_graph/`, schema 4, methodology v2.0 §15): facts only — memberships, presence, control, ownership, hostile relations (edges), moves (events), and raw dated measures (GDP, military spending, forces, population, nuclear status, power projection, arms-import shares, bilateral trade by channel). The board's rules are in `tools/board/` and `world_board/` (`weights.csv`, `instrument_leads.csv`).

- **Write:** researched facts only as claims, `python3 -m tools.graph claim …`, then `python3 -m tools.graph promote` (evidence standard; every decision kept in `staging/claims.jsonl`); datasets with `python3 -m tools.ingest worldbank`, `comtrade-download` (needs `COMTRADE_API_KEY` in `.env`) and `comtrade`.
- **Read:** `tile POL`, `levers CHN AUS`, `changes --since <date>`, `responses <move>`, `coverage`, `history --metric gdp_usd --subject CHN`, `stats`, `check` (validates everything), or `index` then `sql "SELECT …"`.
- **Daily refresh (stage G):** the autopilot runs it once a day from `AUTOPILOT_REFRESH_HOUR` on `AUTOPILOT_REFRESH_MODEL` (`autopilot.conf`; `AUTOPILOT_REFRESH=off` stops it). By hand: `python3 -m tools.refine plan`, then the stage prompt `prompts/G_graph_refresh.md`.
- The schema-3 graph is frozen in `world_graph/legacy/v3/`, the old tables in `world_board/legacy/`.

Board: `python3 -m tools.board status`, `build`, `maps`, `check`. The autopilot starts an edition early only when the owner sets `AUTOPILOT_NEXT_STATE_DATE` in `autopilot.conf`. The v1.x learning loop is off (`AUTOPILOT_LEARN=off`).

### Methodology v1.1 at a glance (from edition 04)

| What | Where | How to check it |
|---|---|---|
| Structural drivers D1–D13 | `world_model/drivers.csv` | public page, "How questions are chosen" |
| Power ledger, chains, actor models | `world_model/` (updated by stage W) | `git log -p world_model/` |
| Importance metadata per question | `registry/question_meta.csv` (append-only, written before forecasts) | `python3 tools/scores.py --bank` |
| Panel and bank rules (drivers, horizons, forms) | methodology v1.1 §4 | `python3 tools/scores.py --bank`, stage 08 item 6 |
| v1.1 accuracy tables (cohorts, drivers, actor models, importance-weighted) | `01_scores.md` of each edition | `python3 tools/scores.py` |
| Collection breadth (unmatched share, source balance by power, emerging terms) | `02_harvest/coverage.md` of each edition | `harvest_notes.md` |
| Expert input for the quarterly review | `reviews/2026-Q4_expert_packet.md`, answers in `reviews/experts/` | quarterly review task 5b |

**Rollback.** Everything that methodology v1.1 changed lands after git tag `pre-v1.1`. To return to v1.0 for the next edition, revert the framework 2.0.0 commits (`git log --oneline pre-v1.1..`). Registry rows written since then stay: the registry is append-only. Questions created under v1.1 keep running to their deadlines, and are reported as their own cohort.

---

## 5. Autopilot (framework 1.9): the normal way to run the project

```bash
scripts/autopilot.sh install     # once: two launchd jobs (harvester kept alive + hourly tick), first tick now
```

This is the main path. The manual commands in sections 2–4 remain for repairs and experiments.

**What runs, and when.** Every hour the tick does at most one of these, in this order:

| When | What |
|---|---|
| an edition is open, or its brief or site is missing | continue `/edition --auto` in headless Claude Code, with the model pinned in `autopilot.conf` |
| the next edition is due (state date of the previous one + 14 days), from 20:00 | start it |
| once after each edition | learning reports L1–L5, then the **improve step**: proposals are applied by policy in a separate worktree, and only commits that pass the tests, the guards, the protected-file check and (for the lens prompt) the replay gate reach `main`. Each applied change is listed in `AUTOPILOT_INBOX.md` with `git revert` as the undo |
| 7 days after the state date | interim resolutions: score what came due and rebuild the site |
| Sundays | a source repair if 3 or more sources fail, and the weekly backup if `BACKUP_DIR` is set |
| from 19.12.2026 | the evidence file for the quarterly review |

After every tick, `scripts/autopilot.sh` (never an agent) does three things:
1. pushes to GitHub, and GitHub Pages updates the site;
2. creates a GitHub release per edition (report and brief), which Zenodo archives if it is linked;
3. updates the heartbeat `docs/data/autopilot.json`.

A cloud watchdog reads the heartbeat every morning and sends a one-line report to your phone.

**What protects the record.**
- The hook `tools/blindness_guard.py` blocks forbidden reads during forecasting. It also blocks secrets, credentials and pushing for every agent.
- CI runs the tests and `tools/registry_guard.py` on every push. The guard fails if any past forecast or resolution changes.
- A critical quality-control item stops publication.
- A usage-limit stop is not a failure: the autopilot waits for the reset time.

**Commands (all optional).**

| Command | Effect |
|---|---|
| `scripts/autopilot.sh status` | next action, model, jobs, last log lines, inbox |
| `scripts/autopilot.sh tail` | live log |
| `scripts/autopilot.sh pause` / `resume` | stop and restart acting; the harvester keeps running |
| `scripts/autopilot.sh backup [folder]` | archive the harvest data now |
| `scripts/autopilot.sh uninstall` | remove both jobs; the harvester stops |
| `scripts/replay.sh 02 B label` | re-run a lens prompt on a closed edition, offline, to test a prompt change |
| `python3 -m unittest discover -s tests -t .` | the test suite |
| `python3 tools/pipeline.py edition-metrics --all` | the per-edition measures (also kept in `reviews/edition_metrics.csv`, refreshed by the autopilot after each edition and on Sundays) |
| read `AUTOPILOT_INBOX.md` | blockers, disputed resolutions, learning proposals, defaults it took |

**Settings** are in `autopilot.conf`:
- `AUTOPILOT_MODEL`: a change is a patch proposal, and the autopilot never switches models inside an open edition;
- the start hour, the interim delay, the repair day;
- `BACKUP_DIR`.

**Machine setup is outside this repository.** Power, restart after a power cut, Remote Control and the kill switch for all jobs are in `../infra/` (its own README, apply and revert scripts, and the power-cut test). The repository installs only its own two jobs (`scripts/autopilot.sh install`).

**Optional, needs your login:**
1. A GitHub token limited to this repository, used only for publishing:
   - On github.com go to Settings → Developer settings → Fine-grained tokens. Choose repository `worldstate-forecast` and permission **Contents: read and write**.
   - Run `git remote add publish https://autopilot@github.com/pstepien-labs/worldstate-forecast.git`, then push once by hand with `git push publish main` and paste the token as the password.
2. zenodo.org → GitHub → switch the repository on. Each edition release then gets a DOI.

The harvest corpus has a weekly backup only if you set `BACKUP_DIR` in `autopilot.conf`. Leave it empty if you back up the whole Mac.

**X is parked.** `social/STRATEGY.md` and the social stage stay as they are, but nothing posts and no X routine runs. Automating X needs X API keys and a separate decision.

## 6. Troubleshooting

| Symptom | Fix |
|---|---|
| `git clone` / `git pull`: "Password authentication is not supported" | Log in with `gh auth login` (step 1.2) |
| `/next` says the next edition can start on a later date | Keep the harvester running; type `/edition` on that date |
| Harvester NOT RUNNING | `scripts/harvest.sh start` |
| Many sources failing | In Claude: `/gH repair` |
| Many sources "throttled" | Normal for GDELT; they retry automatically after the pause |
| `/edition` stopped with a question or blocker | Answer it, then `/edition` again |
| Disk filling up | Stop the harvester, move `data/harvest`, set `HARVEST_DATA=<new path>` in `.env`, start it again |

## Where things are

| Path | Content | In git? |
|---|---|---|
| `editions/<date>_edition-NN/07_report.md` | The report | yes |
| `editions/<date>_edition-NN/provenance.md` | Versions, commits and models behind each stage | yes |
| `registry/editions.csv` | One row per edition: versions, models, tag | yes |
| `data/harvest/` | Harvested corpus, logs, status | no (stays on your machine) |
| `reviews/learning/` | Learning reviews and proposals | yes |
| `.env` | Your API keys | **never** |
