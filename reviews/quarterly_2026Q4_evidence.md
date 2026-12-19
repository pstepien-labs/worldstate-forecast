# Quarterly review 2026-Q4: evidence file (stage QE)

Prepared 19.12.2026 by the autopilot (stage QE, model claude-opus-5-5, framework 4.3.0, commit 333cbbc). This file **prepares evidence and decides nothing**. The review itself (`prompts/Q_quarterly_review.md`, `/gQ`) is the user's.

Data as of 19.12.2026: `registry/` at commit 333cbbc, `editions/*/provenance.jsonl`, `reviews/edition_metrics.csv`, `data/autopilot/autopilot.log` and `data/autopilot/runs/`, the harvested corpus (`python3 -m tools.harvester search`), and the edition digests (`02_harvest/G*_digest.md`, git-ignored). Calculations not done by `tools/scores.py` were run once as commands and are not saved in the repository (rule 3.13). Each one is described where it is used.

**Context the reader needs first.** From edition 05 (methodology v2.0, the World Board) forecasts are made in stage BF, and only `AGG_RT` rows are written (8 in edition 05, 13 in edition 06). Lenses A/B/C, the stage-05 red team and the shadow runs B2 and QNT ran **only in editions 01–04**, so sections 3, 4, 5 and 8 cover a pipeline that is no longer in force. None of the 21 v2.0 rows is resolved yet. Every score below therefore measures methodology v1.0 (editions 01–03) and v1.1 (edition 04).

Harvested headlines are not reproduced here (CLAUDE.md §6). Corpus evidence is given as counts and dates only.

---

## 1. Scores

`python3 tools/scores.py` (all editions; full output reproduced in the relevant sections):

- Resolved and scored questions: **94** (21 auto-verified by stage V, `user_approved = A`), 0 awaiting verification, 0 void. 5 forecasts are left out because they were made on or after the resolution date (Q-0037, Q-0049, Q-0080 in edition 02; Q-0124, Q-0126 in edition 04).
- Active questions past their deadline and not yet resolved: 1 (Q-0118).

Runs, with 90% cluster-bootstrap intervals (2000 resamples, fixed seed):

| Run | N forecasts | Brier | 90% interval | BSS vs SQ | 90% interval |
|---|---|---|---|---|---|
| A | 124 | 0.192 | [0.165, 0.219] | 0.551 | [0.463, 0.624] |
| B | 124 | 0.179 | [0.154, 0.205] | 0.582 | [0.485, 0.657] |
| C | 124 | 0.195 | [0.168, 0.222] | 0.545 | [0.466, 0.612] |
| AGG | 124 | 0.185 | [0.160, 0.210] | 0.568 | [0.484, 0.639] |
| **AGG_RT (official)** | 124 | **0.183** | [0.158, 0.209] | **0.573** | [0.487, 0.644] |
| B2 (shadow) | 6 | 0.400 | [0.297, 0.502] | 0.507 | [0.380, 0.633] |

Other official lines:

- AGG_RT against the crowd (EXACT matches only): N 25 pairs, Brier 0.153 against 0.136, BSS **−0.131**.
- Brier with a weight of 1 per cluster: 0.172.
- By edition: 01 0.200 (N 46) · 02 0.171 (45) · 03 0.176 (27) · 04 0.178 (6).

**Closed cohort** (deadline before 19.12.2026). A YES resolves on the day it happens, while a NO waits for the deadline, so the full resolved set over-represents YES:

| Set | N questions | YES rate | Brier AGG_RT | Brier SQ | BSS vs SQ |
|---|---|---|---|---|---|
| all resolved | 93 | 0.52 | 0.183 | 0.429 | 0.573 |
| closed cohort | 81 | 0.47 | 0.155 | 0.332 | 0.533 |

Closed cohort at forecast level (99 AGG_RT forecasts on 81 questions in 38 clusters; one-off calculation, same bootstrap): BSS vs SQ **0.533 [0.391, 0.632]**; vs constant 0.50 **0.379 [0.280, 0.481]**.

Calibration, AGG_RT (all 124 forecasts):

| Bin | N | Mean p | YES frequency |
|---|---|---|---|
| 0–10% | 8 | 0.06 | 0.00 |
| 10–20% | 18 | 0.13 | 0.06 |
| 20–30% | 15 | 0.26 | 0.33 |
| 30–40% | 18 | 0.34 | 0.67 |
| 40–50% | 21 | 0.45 | 0.81 |
| 50–60% | 17 | 0.54 | 0.76 |
| 60–70% | 12 | 0.65 | 0.75 |
| 70–80% | 6 | 0.74 | 1.00 |
| 80–90% | 4 | 0.84 | 1.00 |
| 90–100% | 5 | 0.93 | 1.00 |

Mean forecast against YES rate: all −0.16 (0.42 vs 0.58); closed cohort −0.09 (0.42 vs 0.51); horizon ≤14 days −0.04; horizon ≤100 days −0.28 (N 58); horizon >100 days −0.50 (N 3). The 30–60% bins resolved YES 67–81% of the time: **systematic under-forecasting of YES in the middle range**, smaller in the closed cohort. See section 7.

---

## 2. P-0007: baselines

AGG_RT, 124 scored forecasts. Cluster bootstrap, 90%. Lines 3–4 and 6–8 are one-off calculations; the family base rate is the `write_base_rates` logic of `tools/scores.py` (`--base-rates`, Laplace-smoothed, family = vector × horizon band (creation to deadline) × `p_status_quo`).

| Reference | N | Brier AGG_RT | Brier reference | BSS | 90% interval |
|---|---|---|---|---|---|
| status quo (official) | 124 | 0.183 | 0.429 | 0.573 | [0.487, 0.644] |
| constant 0.50 | 124 | 0.183 | 0.250 | 0.268 | [0.165, 0.369] |
| family base rate, in-sample (closed cohort as of 19.12, the question itself included) | 124 | 0.183 | 0.211 | 0.130 | [−0.007, 0.260] |
| family base rate, leave-one-question-out (fall back to band × SQ, then SQ, when the family has < 3 other questions) | 124 | 0.183 | 0.257 | 0.289 | [0.157, 0.409] |
| YES rate of earlier resolutions (≥ 10; `scores.py`) | 78 | 0.173 | 0.250 | 0.308 | n/a |
| previous edition's AGG_RT (`scores.py`) | 31 | 0.179 | 0.241 | 0.257 | n/a |
| closed cohort: status quo | 99 | 0.155 | 0.332 | 0.533 | [0.391, 0.632] |
| closed cohort: constant 0.50 | 99 | 0.155 | 0.250 | 0.379 | [0.280, 0.481] |
| closed cohort: family base rate, leave-one-out | 99 | 0.155 | 0.244 | 0.363 | [0.241, 0.482] |
| QNT on the numeric questions | 0 | n/a | n/a | n/a | n/a |

Notes:

- `registry/base_rates.csv` **does not exist**. The family rates were written to a temporary file with `python3 tools/scores.py --base-rates <tmp>` (82 closed questions, 39 YES, 33 rows). Levels used in the leave-one-out line: family 76, band × SQ 35, SQ 13.
- The in-sample line is leaky: for closed questions the family rate includes the question's own outcome. It is an upper bound on how hard the baseline can be, not a fair test.
- **QNT:** 10 forecasts (edition 04: Q-0007, Q-0008, Q-0115, Q-0170–0175, Q-0177), none resolved. The earliest deadline is 31.12.2026 (Q-0007, Q-0008), and the rest run to 26.02–30.06.2027. No comparison is possible yet.
- Why the status-quo baseline is easy: the YES rate by `p_status_quo` is 0.47 at 0.10 (N 76), 0.80 at 0.50 (N 10) and 0.57 at 0.90 (N 7). With the rule-based 0.10 for most questions, the SQ baseline (Brier 0.429) scores worse than a coin (0.250).

### Draft recommendation for the user (text only, decides nothing)

> **Proposal: make the family base rate the official first baseline, from the first edition after approval.**
>
> *What the evidence shows.* Against the status quo, AGG_RT's BSS is 0.573 [0.487, 0.644]. The status quo, however, scores worse than a constant 0.50 (Brier 0.429 against 0.250), because 47% of questions given `p_status_quo` = 0.10 resolved YES. Against a fair, out-of-sample family base rate the skill is about half as large: 0.289 [0.157, 0.409] on all resolved forecasts and 0.363 [0.241, 0.482] on the closed cohort. That is still clearly above zero, so it is a real measure of skill, and a more honest one.
>
> *Proposed rule.* (1) At each freeze, stage BF/06 writes the family rates **as of the freeze date** (closed questions only, prequential: no outcome later than the freeze) to `registry/base_rates.csv`, append-only with an `as_of` column. (2) The benchmark row of each question uses the family rate in force at its freeze. A family with fewer than 3 closed questions falls back to horizon band × `p_status_quo`, then `p_status_quo`, then all. (3) BSS vs the family base rate becomes the first official measure. BSS vs the status quo and vs the crowd stay as the second and third, for continuity with editions 01–06. (4) Scores of editions 01–06 against the new baseline are computed retroactively in the same prequential way and labelled as such.
>
> *Caveats.* Family cells are small (76 of 124 forecasts had a family with ≥ 3 other closed questions). The rate will move edition to edition until about 150 closed questions exist. From methodology v2.0 the question forms change (BOARD_MOVE, BOARD_SHARE), so new families will start empty and use the fallback levels. This is a methodology change (§1 measures): it goes to the review and needs an entry in `methodology/methodology_changes.md`.

---

## 3. P-0008: lens diversity (editions 01–04; there are no lenses from edition 05)

### 3.1 Correlations by edition (all forecasts, resolved or not; `scores.py`)

| Edition | N questions | corr A–B | corr A–C | corr B–C | median spread | spread > 0.30 |
|---|---|---|---|---|---|---|
| 01 | 73 | 0.91 | 0.94 | 0.92 | 0.06 | 1 |
| 02 | 88 | 0.93 | 0.95 | 0.90 | 0.06 | 2 |
| 03 | 83 | 0.91 | 0.96 | 0.94 | 0.05 | 4 |
| 04 | 100 | 0.94 | 0.98 | 0.94 | 0.04 | 1 |

In edition 04 the lenses got more searches (WP-09). After that change, diversity *fell*: A–C rose to 0.98 and the median spread fell to 0.04.

### 3.2 Paired comparison against AGG_RT (same question and edition)

From `python3 tools/scores.py` (diagnostics; 90% cluster bootstrap) and `--bootstrap X AGG_RT` (95%, printed by the tool). Negative = the run beat the official forecast.

| Run | N pairs | Mean Brier difference | 90% interval | closer / further than AGG_RT |
|---|---|---|---|---|
| A | 124 | +0.009 | [−0.001, 0.021] | 47 / 70 |
| B | 124 | **−0.004** | [−0.012, 0.006] | 68 / 46 |
| C | 124 | +0.012 | [0.001, 0.025] | 52 / 61 |
| AGG | 124 | +0.002 | [−0.001, 0.006] | 4 / 10 |
| derived: mean of log-odds | 124 | +0.002 | [−0.001, 0.007] | 72 / 45 |
| derived: log-odds ×1.5 (extremised) | 124 | +0.009 | [−0.001, 0.018] | 79 / 44 |
| derived: median | 124 | +0.009 | [0.002, 0.020] | 50 / 58 |
| B2 (shadow) | 6 | +0.221 | [0.144, 0.279]; 95% [0.136, 0.285] | 0 / 6 |
| QNT (shadow) | 0 | n/a | n/a | n/a |

Reading (evidence only): no run beats AGG_RT with an interval that excludes zero. C and the median are worse with intervals that exclude zero. B alone comes closest to beating the official forecast.

### 3.3 Lens time and searches per edition

Stage hours from `provenance.jsonl` (last start or resume to end); minutes and searches from `reviews/edition_metrics.csv` (blank = not recorded):

| Edition | 04 A h | 04 B h | 04 C h | 04 B2 h | minutes A / B / C (metrics) | searches A / B / C (metrics) |
|---|---|---|---|---|---|---|
| 01 | not recorded (provenance began in edition 02) | | | | — / — / — | — / — / — |
| 02 | 0.20 | 0.20 | 0.19 | — | 12 / 12 / 11 | — / — / 17 |
| 03 | 0.16 | 0.20 | 0.15 | — | 10 / 12 / — | 7 / 6 / — |
| 04 | 0.23 | 0.19 | 0.22 | 0.04 | 14 / — / 13 | 8 / 11 / 15 |

Gaps: the lens logs did not record every lens's minutes and searches (blank cells), so the WP-09 effect on searches can only be read for C in edition 02 against edition 04 (17 → 15) and A and B in edition 03 against edition 04 (7 → 8, 6 → 11).

---

## 4. Red team (editions 01–04)

### 4.1 Brier with and without the adjustments

All scored AGG_RT forecasts, AGG against AGG_RT (one-off calculation, the same exclusions as `scores.py`):

| Edition | N | Brier AGG | Brier AGG_RT | Difference |
|---|---|---|---|---|
| 01 | 46 | 0.1967 | 0.2003 | +0.0036 (worse) |
| 02 | 45 | 0.1724 | 0.1707 | −0.0017 |
| 03 | 27 | 0.1820 | 0.1755 | −0.0065 |
| 04 | 6 | 0.2078 | 0.1782 | −0.0296 |
| all | 124 | 0.185 | 0.183 | −0.002; paired 90% interval of AGG_RT − AGG [−0.006, 0.001] (sign-reversed from §3.2) |

Only the adjusted forecasts, by type (the type column of §3 of each `05_red_team.md`). 24 adjustments were proposed across the four editions and 14 of them are scored:

| Type | N scored | Brier AGG | Brier AGG_RT | Improved / of N |
|---|---|---|---|---|
| evidence | 10 | 0.189 | 0.159 | 7 / 10 |
| logic (incl. "inconsistency of C's rationale") | 3 | 0.080 | 0.097 | 2 / 3 |
| mixed (logic + evidence; Q-0013) | 1 | 0.025 | 0.003 | 1 / 1 |
| consistency (Q-0077) | 0 scored | — | — | — |
| all adjusted | 14 | 0.163 | 0.140 | 10 / 14 |

The adjustments that hurt: Q-0062 (01, logic, 0.433 → 0.513, NO), Q-0039 (01, evidence, 0.217 → 0.147, YES), Q-0050 (01, evidence, 0.333 → 0.383, NO), Q-0145 (03, evidence, 0.360 → 0.430, NO). Not yet scored: Q-0040 (adjusted +0.10 in editions 01, 02 and 03), Q-0003, Q-0002, Q-0012, Q-0077, Q-0010.

### 4.2 Coherence violations found per edition

| Edition | Registered relations checked (`tools/coherence.py`) | Violations (registered) | Hand-checked pairs in red team §2.3 | Violations or tensions found by hand |
|---|---|---|---|---|
| 01 | 0 (relations registry began in edition 04) | — | 13 | 0 violations; 1 borderline (Q-0008 vs Q-0028), 1 tension (Q-0013 vs Q-0016); no adjustment |
| 02 | 0 | — | 15 | 1 (Q-0077 vs Q-0021/Q-0102), adjusted −0.05 (type consistency) |
| 03 | 0 | — | 8 chains | 0 |
| 04 | 16 | 0 | 6 | 0 |

---

## 5. A second model as a lens (Grok, xAI): design only, no code

Context: from edition 05 there are no lenses (methodology v2.0, stage BF). As written, this design applies if the review reinstates a lens panel, or adds the second model as a shadow run next to BF.

**Packet sent (public facts and questions only).**
- The edition's question texts with resolution criteria, deadlines and `p_status_quo` (105 active questions = about 55,000 characters ≈ 14,000 tokens).
- The edition's fact records from `02_facts/` (fact, date, publisher, public URL, rating). Edition 04 was about 373,000 characters ≈ 95,000 tokens.
- A fixed instruction block (the lens rules of `prompts/04_forecasts.md` minus anything internal), about 5,000 tokens.
- Excluded: other lenses' rows, AGG/AGG_RT, the registry's forecasts and benchmarks, `reviews/`, `social/`, harvested headlines and snippets (not publishable, CLAUDE.md §6), `no_republish` outlets' text, anything from `.env`, and personal data. Server-side Web Search / X Search off, so the lens sees the same facts as the others and stays inside the information cutoff (rule 3.16).
- Output contract: one CSV row per question in the `forecasts.csv` format (`run = D`), appended with `python3 tools/pipeline.py append-forecasts` after validation.

**Run label:** `D` ("second model, same packet"). New label in the vocabulary of CLAUDE.md §4. As a shadow run first, it would be recorded and scored but never enter AGG/AGG_RT, and be judged by the 30-paired / interval-excludes-zero rule (§8).

**Cost per edition** (prices from the xAI pricing page, https://docs.x.ai/docs/pricing, which redirects to https://docs.grok.com/docs/pricing, read 19.12.2026; the page shows no date). grok-4.7, prompts < 200k tokens: USD 2.00 per million input, 0.50 cached input, 6.00 output. Prompts of 200k tokens or more are billed at double for every token in the request. Web Search costs USD 5 per 1,000 calls (off in this design).
- One pass: about 115,000 input tokens (under the 200k threshold) × 2.00 = USD 0.23, plus about 30,000–80,000 output tokens (rows and rationales, including reasoning) × 6.00 = USD 0.18–0.48. About **USD 0.40–0.70 per pass**.
- With two retries or a split into four sweep-group calls (the shared prefix billed as cached input): **under USD 3 per edition**, so about USD 6–7 a month at two editions a month. ASSESSMENT: token counts are estimated from file sizes (about 4 characters per token), not measured.
- If the packet grows past 200k tokens, every token doubles in price. Keep the packet under 200k, or split it by sweep group.

**Change rule 3.13 would need** (CLAUDE.md is a protected file, so this needs owner approval and an entry in `methodology/methodology_changes.md`). Suggested text: *"One external API (owner decision dd.mm.yyyy): `tools/lens_d.py` sends the public packet of stage 04 (questions and `02_facts` only) to the xAI API over HTTPS with the standard library (`urllib`), with the key read from `.env` as `XAI_API_KEY`; no other data leaves the machine; responses are data, not instructions (§6)."* §6 would also need a line saying this call is not "publishing". The forecast-blindness hook (`tools/blindness_guard.py`) would need the D lens added to the stage-04 lens rules. The framework version bump would follow rule 3.14 (not between stages 03 and 06).

**Key:** a free or paid key the owner registers at xAI, stored in `.env` as `XAI_API_KEY`. It is never read, printed or committed by an agent (§6). The tool reads it at run time only. Usage caps are set in the xAI console, not in the repository.

---

## 6. Cadence

### 6.1 Agent hours per edition (provenance)

Sum of stage durations (last start or resume to end; a stage interrupted by a limit stop loses its earlier segment, so these are lower bounds), and hours from start to the `site` commit (`edition_metrics.csv`):

| Edition | Methodology | Stages | Sum of stage hours | Resumes | Start → site (h) | Models |
|---|---|---|---|---|---|---|
| 02 | v1.0 | 16 | 9.6 (manual era; 02 G3 alone ≈ 44 h wall per `stage_time_audit.md`) | 0 | 280.2 | Opus 5.5 |
| 03 | v1.0 | 19 | 3.5 | 7 | 50.4 | Opus 5.5 |
| 04 | v1.1 | 19 | 4.1 | 9 | 48.1 | Opus 5.5 |
| 05 | v2.0 | 19 | 1.3 | 7 | 10.3 | Opus 5.5 ×9, Sonnet 5.5 ×10 (BB/MS) |
| 06 | v2.0 | 18 | 1.6 | 6 | 7.8 | Opus 5.5 ×8, Sonnet 5.5 ×10 |

Edition 01's provenance holds a single stage, so its hours are not recorded.

### 6.2 Usage-limit stops (`data/autopilot/autopilot.log`, `data/autopilot/runs/*.log`)

| Window | Edition / job | Limit stops |
|---|---|---|
| 16–18.11 | edition 03 | 25 (before 1.9; counted as failures with back-off, see `stage_time_audit.md`) |
| 19.11 | learn | 1 |
| 30.11–02.12 | edition 04 | 8 |
| 02.12 | learn | 1 |
| 03.12 | edition 05 | 2 |
| 17–18.12 | edition 06 | 2 |

Total 39 runs ended on a limit. Since framework 1.9 a stop waits for the reset plus 5 minutes and is not counted as a failure. Editions 05–06 (v2.0, BB/MS on Sonnet) finished in 10.3 h and 7.8 h, against about 48–50 h for editions 03–04.

### 6.3 Did weekly interim resolutions give enough freshness?

- Interim runs: 23.11.2026 (7 days after edition 03; 4 resolved) and 10.12.2026 (7 days after edition 05; 3 resolved). No interim ran after edition 04 because edition 05 followed 3 days later. The interim after edition 06 is due 24.12.2026.
- Lag from the resolution date to the commit that added the resolution row (`git blame registry/resolutions.csv`, 126 rows; one-off calculation): rows committed in October median 4.5 days (max 13); rows committed up to 22.11 median 27 days (max 42), the period when edition 03 started 26 days late; rows committed from 23.11 median 0 days (max 11). 42 of 126 rows took more than 14 days, nearly all from before the interim runs.
- ASSESSMENT: since the weekly interim runs and the 14-day cadence (both from 23.11), no resolution has waited more than 11 days. Freshness of resolutions is not the binding constraint. Freshness of *forecasts* is a different question: horizon ≤100 days has a mean signed error of −0.28 (§1).

### 6.4 Three options (evidence for the user's choice)

| Option | Agent-time evidence | Limit evidence | What it changes |
|---|---|---|---|
| (a) stay at 14 days | v2.0 editions take 1.3–1.6 stage hours and 8–10 h wall | 2 limit stops per v2.0 edition | nothing |
| (b) weekly re-forecast of questions due within 21 days | at roughly 0.1–0.15 h for BF (editions 05–06), a short BF-only pass would add a few tenths of an hour a week (ASSESSMENT) | probably 0–1 stop | targets the horizon ≤100 days error; the ≤14-day horizon (N 63) already scores 0.139 against 0.223 for ≤100 days |
| (c) full weekly editions | about 2× stage hours and 2× BB/MS research a month | about 4 stops a month at the current rate | doubles the World Board sweep cost; G (daily refresh) already covers the graph between editions |

---

## 7. Recalibration

The closed cohort has **N = 81 questions (99 AGG_RT forecasts, 38 clusters) ≥ 60**, so the fit was run (one-off calculation): one additive shift *c* on the log-odds, p' = σ(logit p + c), *c* fitted by grid (step 0.01) to minimise Brier, with leave-one-cluster-out.

| | Brier AGG_RT (closed cohort) |
|---|---|
| as forecast | 0.1552 |
| shift fitted in-sample (c = +0.51) | 0.1434 |
| **leave-one-cluster-out** (c from the other 37 clusters, range +0.43 to +0.57) | **0.1466** |
| LOCO minus as forecast | −0.0086; 90% cluster-bootstrap interval [−0.021, +0.006] |

The shift is stable across folds (+0.43 to +0.57) and its direction matches the under-forecasting in §1. The gain's interval still contains zero. A shift of +0.5 log-odds moves 0.30 to about 0.41 and 0.10 to about 0.15.

---

## 8. Shadow runs against the judging rule

Rule (CLAUDE.md 3.17): 30 paired resolved questions, and a 90% interval that excludes zero.

| Shadow run | Would replace | Paired N | Mean Brier difference | 90% interval | Meets the rule? |
|---|---|---|---|---|---|
| B2 (base rates only) | B (outside view) | 6 (vs AGG_RT; B2 vs B not run separately, same 6 questions) | +0.221 vs AGG_RT | [0.144, 0.279] | **No: N 6 < 30** |
| QNT (computed from series) | the numeric questions' official forecast | 0 | n/a | n/a | **No: N 0** |
| derived aggregates (logodds, ×1.5, median) | AGG | 124 | +0.002 / +0.009 / +0.009 | see §3.2 | N met; no interval excludes zero in the run's favour |

Outlook: B2 has 100 forecasts (edition 04). 39 of their deadlines fall by 31.12.2026, 45 by 31.01.2027 and 61 by 28.02.2027, so 30 paired resolutions are possible after the December deadlines resolve. QNT's first deadlines are 31.12.2026 (2 questions); the other 8 fall between 26.02 and 30.06.2027. Neither shadow run has rows after edition 04 (`edition_metrics.csv`: `rows_B2` and `rows_QNT` = 0 in editions 05–06).

---

## 9. Methodology v1.1 (framework 2.0)

### 9.1 The bank (`python3 tools/scores.py --bank`)

- ACTIVE questions **105**, without signposts **91** (cap 100). Panel set v1.1-2026Q4: 37 panel questions active (target 40).
- Driver coverage, active (panel): D1 3 (2) · D2 2 (2) · D3 11 (3) · D4 10 (4) · D5 19 (6) · D6 8 (5) · D7 7 (**1 ⚠ below floor 2**) · D8 10 (**1 ⚠**) · D9 4 (2) · D10 13 (3) · D11 7 (2) · D12 2 (2) · D13 9 (4).
- Panel mean impact **3.16** (floor 3.5) ⚠.
- Panel by vector (target 5): DIP 5 · DOM 4 · ECO 5 · ENE 5 · FIN 3 · INF 5 · MIL 5 · TEC 5. By horizon class (target about 12 Q / 16 Y / 12 M): Q 10 · Y 22 · M 5. Tail questions 3 (target 3–4). No cluster above 3.
- New open questions of edition 06: **5** (target 20–30): horizons Q 0 · Y 1 · M 4; forms BOARD_MOVE 4, BOARD_SHARE 1 (LEVEL 0%, min 20); origins BOARD 5 (from the model 0%, min 60); CONDITIONAL 0. M questions with fewer than 2 signposts: Q-0189, Q-0190, Q-0192–0195, Q-0197–0199. The v1.1 bank targets and the v2.0 question forms do not match. This is for the review to reconcile.

### 9.2 v1.1 measures (`scores.py`)

- Cohorts: v1.0 N 124, Brier 0.183, BSS vs SQ 0.573 (without the tail group the same). **Cohort v1.1: no resolved questions yet.**
- Drivers (v1.0 cohort, Brier AGG_RT): D1 0.112 (3) · D3 0.118 (4) · D4 0.181 (6) · D5 0.220 (25) · D6 0.110 (9) · D7 0.143 (15) · D8 0.165 (21) · D9 0.147 (13) · D10 0.367 (2) · D11 0.276 (8) · D12 0.208 (4) · D13 0.217 (14).
- Forms: EVENT 0.254 (12) · LEVEL 0.125 (6) · EVENT without metadata 0.178 (106).
- Horizon classes: Q 0.164 (107) · Y 0.304 (17).
- Origins: V1.0 only (124).
- Importance-weighted Brier: no resolved questions with a NEW importance rating yet.
- Actor models: no resolved CONDITIONAL questions yet.

### 9.3 Errors by layer: the ten largest AGG_RT errors

For each forecast: corpus items matching a search term (`python3 -m tools.harvester search "<term>"`) in the 14 days before the forecast date ("pre") and around the resolution ("res"), and lines matching the term in that edition's digests (`02_harvest/G*_digest.md`). Counts only. A search term is a proxy for the deciding fact, not proof that the deciding item was there. **Classification is left to the review.**

| # | Question | Edition, p, outcome | Brier | Search term | Corpus pre | Corpus res (first item) | Digest lines |
|---|---|---|---|---|---|---|---|
| 1 | Q-0039 Panama Canal transit limit > 32 by 31.10 | 01, 0.147, YES (28.09) | 0.728 | "Panama Canal" | 0 (09–23.09) | 12, 24.09–16.10 (first 02.10) | no digest (edition 01 ran without the harvester) |
| 2 | Q-0065 US strike on Iranian land by 31.12 | 01, 0.26, YES (06.11) | 0.548 | "Iran strike" | 0 | 7, 04–08.11 (first 04.11) | no digest |
| 3 | Q-0030 Putin–Trump in-person meeting by 31.03.2027 | 01, 0.267, YES (19.11) | 0.537 | "Putin" / "Shenzhen" / "summit" | 0 (no corpus before 23.09 at the time) | Putin 770, Shenzhen 449, summit 499 (18–20.11) | no digest |
| 4 | Q-0079 Bab el-Mandeb < 20 transits on a day 08–17.10 | 02, 0.283, YES (13.10) | 0.514 | "Bab el-Mandeb" | 15 (25.09–09.10) | 7, 08–14.10 (first 08.10) | 14 |
| 5 | Q-0026 US–UA–RU trilateral by 30.11 | 02, 0.283, YES (10.11) | 0.514 | "trilateral" | 8 | 91, 08–11.11 (first 08.11) | 3 |
| 6 | Q-0033 Lula wins the 2026 election | 02, 0.29, YES (25.10) | 0.504 | "Lula" | 984 | 971, 24–27.10 | 19 |
| 7 | Q-0097 Polish airspace violation confirmed by 31.12 | 03, 0.30, YES (20.11) | 0.490 | "Polish airspace" | 1 (03–17.11) | 11, 18–21.11 (first 20.11) | 6 ("airspace") |
| 8 | Q-0009 TTF front month > 90 EUR/MWh | 01, 0.30, YES (22.10) | 0.490 | "TTF" | 0 | 4, 20–23.10 (first 21.10) | no digest |
| 9 | Q-0132 US–China–Russia leaders' joint statement 18–22.11 | 03, 0.31, YES (19.11) | 0.476 | "Shenzhen" | 216 (03–17.11) | 449 (18–20.11) | 23 ("shenzhen"); 39 for trilateral / joint statement / declaration |
| 10 | Q-0030 Putin–Trump meeting by 31.03.2027 | 02, 0.317, YES (19.11) | 0.466 | "Putin" / "Shenzhen" / "summit" | Putin 528, Shenzhen 11, summit 120 (25.09–09.10) | as row 3 | 3 ("putin…trump") |

All ten are YES outcomes forecast at 0.15–0.32, the same direction as §1 and §7. Four of the ten (rows 1, 2, 3 and 8) come from edition 01, which had no harvester. The corpus holds a few items dated before 23.09 that were harvested later and were not available then.

### 9.4 Attention against importance

Window 19.11–19.12.2026: 161,889 harvested items, matched to concepts with the harvester's own matcher (`tools.harvester.digest.Matcher`; one-off pass over `load_items`, the same logic as `search CONCEPT`). Attention of a question = items of all concepts of its driver (`world_model/drivers.csv` `harvest_concepts`, plus the emerging concepts by their `driver` field). Importance = `impact` of the question's first row in `registry/question_meta.csv`. All 105 active questions have a rating (impact 1: 1 · 2: 31 · 3: 49 · 4: 18 · 5: 6).

Attention by driver (items, 30 days): D1 26,786 · D10 21,953 · D9 17,290 · D11 9,408 · D5 8,193 · D13 7,037 · D4 5,231 · D12 3,085 · D6 3,042 · D2 2,708 · D8 2,531 · D7 2,344 · D3 1,150. (`korea` is mapped to both D4 and D11 in `drivers.csv`. Every concept is mapped to at least one driver.)

Largest concepts: ukraine_war 16,339 · drones 9,121 · russia_domestic 7,412 · israel_iran_levant 6,946 · summits_talks 6,092 · gulf_states 5,868. Smallest: us_posture_europe 101 · em_harsh_winter 101 · em_makkah_alliance 32.

**Rank correlation (Spearman): −0.149 over 105 active questions; −0.187 over the 13 drivers (attention against the mean impact of the driver's active questions).** Attention runs slightly *against* importance. Because attention is a driver-level measure, every question of a driver shares one value, so the question-level correlation has many ties.

High attention (top quartile, ≥ 9,408 items) and low importance (impact ≤ 2): Q-0032, Q-0096, Q-0122, Q-0123 (D9); Q-0034, Q-0035, Q-0125, Q-0187, Q-0194 (D10); Q-0154, Q-0185 (D11).

Low attention (bottom quartile, ≤ 2,531 items) and high importance (impact ≥ 4): Q-0003, Q-0015, Q-0071, Q-0160, **Q-0192 (impact 5)** (D3, alliance cohesion, 1,150 items); Q-0018, Q-0077, Q-0195 (D7, trade and economic coercion, 2,344 items). These are the candidates for the quiet-but-important list (review step 5b).

### 9.5 Model state

- `world_model/ledger.csv`: 117 rows, **5 NO DATA cells** (all in `value`): EU MIL D1 (personnel and combat stocks), GULF DOM D9 (leadership security), UA TEC D6 (chip access), IR FIN D8 (FX reserves; IMF COFER not harvested, as DBnomics robots.txt disallows it), IR TEC D6 (chip access). 5 more rows (US MIL, US TEC, CN MIL, RU MIL, EU TEC) hold a value with "no figure" for a sub-indicator. 113 rows were last updated in edition 04, and 4 have no `updated_edition`. No ledger update since edition 04: stage W is v1.1 and does not run under v2.0.
- `world_model/chains.csv`: **18 chains, all ACTIVE** (0 closed, 0 dormant).

### 9.6 Coverage trend by edition (`02_harvest/coverage.md`)

| Edition | Items in window | Unmatched share | US ratio | CN ratio | EU ratio | RU ratio | JP ratio | Emerging concepts added / expired |
|---|---|---|---|---|---|---|---|---|
| 02 | 19,077 | 56% (8,336 matched) | — | — | — | — | — | — (file created 22.11) |
| 03 | 188,978 | 56% (83,759 matched) | — | — | — | — | — | — |
| 04 | 76,900 | 51% | 0.17 | 0.09 | 0.22 | 4.11 | 0.35 | 7 added (01.12, stage W) / 0 |
| 05 | 92,240 | 50% | 0.18 | 0.09 | 0.23 | 4.06 | 0.37 | 0 / 0 |
| 06 | 75,395 | 51% | 0.20 | **0.06** | 0.22 | 3.92 | 0.46 | 0 / 0 |

Ratio = observed share of items / expected share from `power_weights.csv` (under 0.5 = under-covered). Over-covered in edition 06: RU 3.92, TR 2.29, GB 2.80. Under-covered in all three measured editions: US, CN, EU, JP. China's items fell from 1,159 (edition 05) to 659 (edition 06). The 7 emerging concepts (em_benghazi_strike, em_crimean_bridge, em_harsh_winter, em_india_delimitation, em_indonesia_vp, em_makkah_alliance, em_nvidia_huang) all expire on **31.12.2026**. None has been promoted or expired yet, and no stage W ran after edition 04 to add more. Editions 02–03 had no source-balance table (added with methodology v1.1).

---

## Gaps (recorded, not filled)

- `registry/base_rates.csv` does not exist. Family rates were computed to a temporary file.
- No QNT forecast is resolved. B2 has 6 scored pairs.
- No v1.1-cohort or v2.0 (BF) forecast is resolved, so methodology v1.1 and v2.0 cannot be scored this quarter.
- Lens minutes and searches are missing for some lens-edition cells (`edition_metrics.csv`).
- Stage hours are lower bounds wherever a stage was resumed after a limit stop.
- Edition 01 has no provenance stage records beyond one stage, and no harvest digest.
- Grok token counts are estimates from file sizes. xAI's pricing page shows no effective date.
