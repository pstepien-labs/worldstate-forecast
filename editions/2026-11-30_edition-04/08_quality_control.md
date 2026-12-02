# Stage 08 — Quality control and closing of edition 04

Critical discrepancies open: 0

Date of check: 02.12.2026 · Edition state date: 30.11.2026 · Directory: `editions/2026-11-30_edition-04` · Model: claude-opus-5-5 · Framework 2.0.1 · Methodology v1.1 (first edition under it) · AUTO mode (autopilot)

Scope of corrections: only `07_report.md` and `07_state_block.md` were changed. Forecasts, the registry and files 00–06 were not changed. Discrepancies in them are only recorded here.

Stage history: a first attempt (provenance start 02.12.2026 15:19 CET) wrote no output file. It left one-off check scripts in the git-ignored `data/tmp_08/`. This session continued with `stage-resume 08` (02.12.2026 20:24 CET), reused those scripts where they were correct, and fixed the perspective parser (see item 7).

## Summary

| # | Checkpoint | Result |
|---|---|---|
| 1 | Facts (completeness of records, sample of 15 URLs) | **OK after one correction.** All 224 records (186 G + 13 LT + 24 lens + 1 RT) have a date, a publisher, a URL and an A–F/1–6 rating, and no empty cell. The report cites 193 record IDs in its main text, and all 193 exist. Sample (seed 4): 14 confirmed (6 of them with notes), 1 partly confirmed (G2-008, one value), 0 contradicted. The G2-008 value and the G1-009 wording were corrected in the report. |
| 2 | Separation of fact / assessment / forecast | **OK.** No numerical probability outside section H and the annex. Section 0 holds scores only. Annex (100 rows), H.2 (97 values) and the EXACT table of the benchmark annex (9 rows) match the registry. |
| 3 | Forecast completeness | **OK.** 100 of 100 ACTIVE questions have exactly one A, B, C, AGG and AGG_RT row. All 610 edition-04 rows, including the shadow runs (B2 100, QNT 10), carry `2026-12-01`, the INFO_CUTOFF date. No forecast row is dated after the cutoff. No record of stages 03–05 reports an event after the cutoff. Three negative checks were run after the cutoff (minor). |
| 4 | Append-only registry | **OK.** Only appended lines since `edition-03` (registry guard OK). In `questions.csv` only `status` (19) and `notes` (17) changed. `question_meta.csv` and `relations.csv` were written in stage 03 (9b9ccbe), before the freeze (b50e93f), and have not changed since. |
| 5 | Blindness | **OK with reservations.** No file reference to benchmarks or forbidden domains in the 03–05 files. `next_question_candidates.md` is clean. Recorded exposures carried no forecast value into a forecast (04-B saw the 04-A log entry; one unrequested market probability appeared in a 04-B search summary). The guard blocks were prevented breaches (minor). |
| 6 | Question bank (v1.1 §4) | **OK with discrepancies (minor).** The panel has 40 questions, 5 per vector, drivers within 2–6, no cluster above 3 and 3 tail questions. There are 22 open questions with all form, horizon and origin quotas met, and ACTIVE is 100 (the cap). Minor discrepancies: the panel's mean impact is **3.15, below the 3.5 floor**; panel horizons are Q 12 / Y 23 / M 5 against about 12/16/12; deciding and fallback sources are not labelled, and 3 questions name a single publisher; `p_status_quo` is doubtful on Q-0143 and Q-0178. |
| 7 | Source perspectives | **OK (improved), with one format gap.** Of the 186 G records, 61% carry W, 68% A and 73% T. 69% carry more than one perspective (edition 03: 31%) and 33% carry all three. There are 35 incomplete key events, all copied into J.3. The share of key events with three perspectives cannot be computed, because G1 and G4 give no count of complete key events (minor). |
| 7a | Coverage | **OK with gaps.** 17 languages used in stage 02 (edition 03: 11), Persian and Turkish among them. The Western share was 24% of harvested items, while 61% of records carry W and 8% carry W only. 5 silent cells: 1 closed (GL:independent_exile), 4 not. 20% of records rest on a primary source read directly (edition 03: 22%). |
| 8 | Log | **OK.** Every stage has start and end times. 9 interrupted stages were continued from the gaps. No prompt-injection attempts were reported, and none were found in stage 08. |
| 9 | Provenance | **OK with notes.** Every stage H, 00–07, V, W has start and end records, and each interrupted stage has a `resume` record. There is one framework version (2.0.1), one methodology version (v1.1), one model and one harvester version (1.5.1). The owner-approved B2 fix changed `prompts/04_forecasts.md`, the guard and a test during the edition without a version bump. As a result, stage 04 carries two prompt hashes (minor). |
| 10 | Registration | Done after the `edition-04` tag (see the end of this file and `registry/editions.csv`). |

## 1. Facts

**Completeness of records.** The record tables were parsed mechanically with a one-off script in the git-ignored `data/tmp_08/`, deleted at the end.

- `02_facts/G1–G4.md` hold 186 records: G1 42, G2 37, G3 47, G4 60.
- The other stages add 38: LT-01…LT-13 (stage 03), A-01…A-07, B-01…B-07, C-01…C-10 (stage 04) and RT-01 (stage 05).
- All 224 records have every column of their table filled. Every URL field contains a URL (negative checks give the place searched), every date field a date, and every rating an Admiralty code.
- **Minor:** the record tables of the lenses and the red team (04 A/B/C, 05) have no `reaction_to` column, which methodology v1.1 §10 adds to the record format. The G and LT tables have it.
- **Minor:** B-07 gives "date not shown in the snippet" for the same Super Biznes article that C-01 dates 18.11.2026 (checked in the sample below).

The report's main text, before the annex, cites 193 distinct record IDs, and all 193 exist in a record table. It has 12 "FACT:" passages and 27 lines with "ASSESSMENT".

**Sample of 15 facts.** The population was the 193 record IDs cited in the main text. The draw was `random.seed(4)` (Python), `random.sample(sorted(ids), 15)`, run as a one-off script with no file in the repository.

| Record | URL(s) checked | Result | Notes |
|---|---|---|---|
| G2-012 | oilprice.com (City A.M.) | Confirmed | 30.11. Birol: bills "even higher", "I don't think that we will have shortages", Hormuz opened "in a convincing way", "largest energy security threat in history". Ofgem +26%, £1,723 → £2,166. |
| G2-030 | m.gmw.cn | Confirmed with a note | MOFCOM (17.11): "deviates from the consensus" of the two heads of state, "strongly dissatisfied", "firmly opposes", countermeasures if the US persists. Guo Jiakun: "economic coercion", "long-arm jurisdiction". **Note:** the article describes the rule mainly as a licence requirement for five third countries, not its remote-access provisions (the record's G2-029 covers both). The Anadolu part (25.11) was not checked. |
| G1-020 | arabnews.com; aa.com.tr | Confirmed with a note | Rutte in Warsaw, 21.11: "NATO will defend every inch of Polish territory" (Arab News). "Dangerous" and "unacceptable" are in Anadolu. NAC meeting on Monday confirmed. The AWACS, Dorohusk, summons and Vedomosti parts were not checked. |
| LT-06 | aa.com.tr; middleeasteye.net | Confirmed | 01.12: two tankers hit mines off Musandam, north of Khasab, with no vessel named (Anadolu). A third tanker in the southern strait (MEE, 11:48 GMT, before the cutoff). |
| G3-019 | interfax.ru | Confirmed | 30.11. Signed law with every figure as recorded: 43.3 / 48.74 / 5.44 trn RUB (2.2%), 5.12 (1.9%), 5.25 (1.9%), base 50 USD/bbl, and the regional budget-loan change. |
| G3-040 | aljazeera.com | Confirmed | 26.11. Funding expires 11.12, 60 votes, 53 Republican senators until January, Thune's "a colossal mistake", Ansari and Khanna's condition, Iran war cost "approaching $50bn". NPR and The National were not checked. |
| G1-033 | gcaptain.com | Confirmed | 30.11. Two CCG ships, 186 nm east of Green Island and 53 nm east of Orchid Island. The OAC calls it a violation of international law, and the CCG calls it "routine" law enforcement. The ruling party "doubled" the cities and councils it controls (verbatim). At least seven patrols since June, read as blockade practice. BBC, Al Jazeera, Anadolu and Epoch Times were not checked. |
| G1-017 | dawn.com | Confirmed | Send-off on 28.11 (ISPR), with no troop number given. The alliance body met in Islamabad on 27.11 and condemned the Houthi attacks. Türkiye is a member, and an attack on one counts as an attack on all. |
| G1-011 | stripes.com | Confirmed with a note | George Washington is in the 7th Fleet area. Roosevelt and George H.W. Bush remain in CENTCOM, and Bush has been in the Middle East since April. **Note:** the dates 15.11 (Roosevelt's arrival) and 18.11 (Washington's departure) are not in Stripes ("earlier this week"). They rest on USNI (HTTP 403) and Euronews (not checked). |
| C-01 | superbiz.se.pl | Confirmed | 18.11. Domański on TVN24: no final decision yet, full or partial extension considered, decision "within weeks", about 1.6 bn PLN a month. |
| G3-020 | cbr.ru key-rate page | Confirmed with a note | 14.00% on 25–27.11 (and to 02.12). **Note:** the page now shows only 25.11 onward, so 16–24.11 rests on the harvested snapshot of 27.11. |
| G4-014 | meduza.io | Confirmed with a note | 30.11. "We say ceasefire on the contact line", "a very big compromise", with no recognition of territory mentioned. **Note:** Meduza gives Melania Trump's truce as one that "could start before the holidays", while the record says "before Christmas". The Ukrinform part was not checked. |
| G2-027 | aljazeera.com | Confirmed | 17.11. Deals against "coercion by any single foreign supplier", "catch" China within 10 months, "grave concern" naming no country, no terms published, China's halt of key mineral exports to Japan "for nearly a year". The other three URLs were not checked. |
| G1-009 | aa.com.tr (CENTCOM denial) | Confirmed with a note | CENTCOM, 21.11: "Iran did not attack a US F-16 fighter aircraft yesterday — at all". **Note:** per Anadolu, Iran's army claimed that a missile exploded *near* the F-16 and forced an emergency landing, while the record says "hit and forced to land". The report's J.1 said "shot down" and was corrected (see the end of this file). The Tasnim and MEE drone items were not checked. |
| G2-008 | investing.com (TTF historical data) | **Partly confirmed** | 10 of 11 daily closes match within rounding (16.11–27.11, including the window low of 80.85 and high of 91.67). **The 30.11 close on the source is 85.831, while the record has 85.32.** The record was read on 30.11, which suggests a pre-final value. The report and the state block were corrected to 85.83, with the record value noted. |

Result: 15 sampled, 14 confirmed (6 with notes: G2-030, G1-020, G1-011, G3-020, G4-014, G1-009), 1 partly confirmed (G2-008), 0 contradicted. The one unsupported value was corrected in the report, so **no critical item remains open from item 1**.

Fetch statistics: 17 fetches (gCaptain twice, to read a sentence verbatim) and 0 failures. 0 web searches. No forbidden domain was opened, and no instructions were found in the fetched content.

## 2. Separation of fact / assessment / forecast

I searched `07_report.md` outside section H and the annex, and all of `07_state_block.md`. The search covered decimal values 0.x–0.xxx and percentages within 60 characters of probability words ("likely", "chance", "probab…", "scenario", "forecast", "odds", "risk", "expect", "AGG").

- **Header:** the verbal scale of methodology §11 (a definition).
- **Section 0:** Brier scores, BSS, calibration bins, bias means, lens correlations and spreads. These are scores of resolved questions (methodology §1, §9), not forecasts. The aggregate "BSS vs the crowd" is labelled as the one exception in the conventions line (edition 03 clarification).
- **J.5:** the red-team limit "±0.15" and the rule value `p_status_quo` 0.90 (Q-0143, Q-0178), which are not forecasts.
- **J.6:** coverage ratios (items against actor weight).
- **Block L and `07_state_block.md`:** `base_scenario` refers to H.1 with no number. The other numbers are market and economic data.

**Consistency with the registry** (one-off scripts):

- **Annex:** all 100 rows match `registry/forecasts.csv`. AGG_RT, rounded half-up, and the A / B / C values match exactly.
- **H.2:** all 97 bold values match the registry AGG_RT.
- **`07_annex_benchmarks.md`:** the AGG_RT column of its EXACT table (9 rows) matches the registry within 0.0006. Its other tables were not re-checked mechanically.

**Result: OK.**

## 3. Forecast completeness

- **Rows:** the registry holds 100 ACTIVE questions and 610 edition-04 rows: A 100, B 100, C 100, AGG 100, AGG_RT 100, B2 100 (shadow) and QNT 10 (shadow). No question is missing an official run, there is no duplicate, and there is no row for a non-active question.
- **Aggregation:** AGG equals the mean of A, B and C (largest difference 0.0003). AGG_RT ≠ AGG for 2 questions (Q-0010, Q-0017), both within ±0.15, which matches the two adjustments accepted in stage 06.
- **Range:** every p lies within 0.01–0.99.
- **Date field:** all 610 rows carry `2026-12-01`, the date of INFO_CUTOFF (01.12.2026 16:15 CET).
- **Freeze:** `git diff b50e93f HEAD` is empty for `forecasts.csv`, `questions.csv`, `question_meta.csv`, `relations.csv`, the 03, 04 and 05 files and `06_aggregation.md`. After the freeze only `06_benchmarks.md`, `next_question_candidates.md`, `registry/benchmarks.csv` (165977d), the 07 files (8297db5) and the autopilot heartbeat changed.

**Records of stages 03–05 against the cutoff:**

- **LT-01…LT-13 (stage 03):** all are dated 01.12.2026 or earlier.
  - Times are given for LT-06 (MEE 11:48 GMT, verified in item 1) and LT-08 (15:00 UTC = 16:00 CET), both before 16:15 CET.
  - For the others, the time before the cutoff rests on stage 03 §1.7, whose corpus queries excluded items after 15:15 UTC.
- **Lens records:** A-01…A-04, B-01…B-05, B-07 and C-01…C-10 are dated before the cutoff.
- **Negative checks run after the cutoff (minor, as in edition 03):**
  - **A-05 and A-06** were "checked 01.12.2026" during lens A (21:52–22:06 CET).
  - **B-06** was read on 02.12.2026.
  - All three report the absence of an event, or content dated before the cutoff. None reported a post-cutoff event. The edition 03 proposal to settle this rule is still open.
- **RT-01:** 01.12, updated 11:23 UTC, before the cutoff.

**Post-cutoff facts seen** (log): stage 03 — 14 harvested items and 2 dataset rows; 04 A, B, C and B2 — 0; 05 — 1 dataset row (AGSI+ for gas day 30.11). None was used.

**Result: OK.**

## 4. Append-only registry

Reference point: `REGISTRY_BASELINE` = tag `edition-03` (CURRENT.md). `python3 tools/registry_guard.py edition-03`: OK.

| File | Added lines | Deleted or changed lines |
|---|---|---|
| forecasts.csv | 610 (edition 04: A, B, C, AGG, AGG_RT, B2, QNT) | 0 |
| benchmarks.csv | 28 | 0 |
| resolutions.csv | 26 (edition 03 interim resolutions, stage 01, stage V) | 0 |
| question_meta.csv | 101 (1 in the framework commit 9c10aba, 100 in stage 03 9b9ccbe) | 0 |
| relations.csv | 17 (1 in 4d783a0, 16 in stage 03) | 0 |
| quant_map.csv | 17 | 0 |
| sources.csv | 48 | 0 |
| editions.csv | 1 (edition-03 registration) | 0 |
| questions.csv | 36 new rows (Q-0151–Q-0186) | 21 changed rows. Only `status` (19, ACTIVE → RESOLVED) and `notes` (17) differ, by field-by-field comparison with `edition-03`. No baseline row is missing. |

**Methodology v1.1 check:**

- Every `question_meta.csv` row of this edition (100: 36 NEW, 64 RETRO) was committed in stage 03 (9b9ccbe, 01.12 21:51). This precedes the freeze commit b50e93f (02.12 14:53), and no later commit changed the file.
- There is exactly one meta row per ACTIVE question, with no duplicates and none missing.
- `benchmarks.csv` changed only in 165977d, after the freeze.

**Result: OK.**

## 5. Blindness

**Files.** I searched `03_analysis.md`, `03_question_bank_changes.md`, `03W_world_model.md`, `04_forecasts_A/B/C/B2.md`, `05_red_team.md` and `05_coherence.md`. The search terms were:

- the domains of rule 3.9 and the watch list (betfair, oddschecker, FedWatch, centralbank.watch, fattail);
- "odds", "prediction market", "market-implied", "benchmark", "crowd";
- references to `07_annex*` and `06_*`.

All hits are of two kinds:

- declarations of what was not opened (04-B line 6; 05 line 3);
- the ordinary word "crowd" for the congressional calendar (04-B line 674; 04-C lines 230, 320).

**`next_question_candidates.md`:** no number between 0 and 1 and no percentage. No forecasting-site name or URL appears. The word "benchmark" appears twice in a process sentence.

**Git order:** 03 (9b9ccbe, 01.12 21:51) → 04-A (a54c536, 22:06) → 04-B (18f3268, 02.12 02:19) → 04-C (368e007, 02:32) → B2 unblock (2bfbb61, 14:35) → 04-B2 (6b0e424, 14:42) → 05 (a5ed91b, 14:50) → freeze (b50e93f, 14:53) → benchmarks (165977d, 14:58) → 07 (8297db5, 15:19).

**Session histories** of stages 03–05 cannot be inspected from this session. The check relies on the files and the log.

**Recorded exposures** (log; no forecast changed):

- **04-B, item 1:** at the start of its resumed session a `tail` of `log.md` displayed the 04-A entry, which holds timing, counts and fact gaps but no probabilities or rationales. This repeats edition 03's 04-C incident.
- **04-B, item 2:** a search summary on the December FOMC relayed a prediction-market probability that was not asked for. It was not recorded or used, and no market or service was opened.
- **Stage 00:** a search summary carried a qualitative heading on the likelihood of a funding lapse (trackers).
- **G3 (stage 02):** two search summaries carried futures-implied FOMC odds. They were not recorded or used (stage 02 is outside the blindness stages).
- **RT-01 (stage 05):** a CNBC page reporting money-market expectations of an ECB move in words. This is not a forecasting service or a prediction market, and it was recorded as a fact.

**Guard blocks** (`tools/blindness_guard.py`; prevented, minor):

- **04-B2:** the guard blocked writes of B2's own output files, a guard defect fixed by owner decision on 02.12.2026. Later it blocked one shell write whose text named the own-rows command.
- **05:** one grep naming the stage 06 prompt file.

No block was worked around.

ASSESSMENT (confidence: medium): none of the exposures put a forecast value of another lens or of a benchmark into a forecast. Following edition 03, they are classified as minor. The 04-B search-summary exposure is the closest to a breach and is listed for the user.

**Result: OK with reservations.**

## 6. Question bank (methodology v1.1 §4)

Counts from `python3 tools/scores.py --bank --bank-edition 04`, plus registry checks.

| Requirement | State | Result |
|---|---|---|
| Panel: 40, 5 per vector | 40 (set v1.1-2026Q4: 26 adopted, 14 new); 5 in each vector | OK |
| Every driver ≥ 2 and ≤ 6 in the panel | D1 2, D2 2, D3 3, D4 4, D5 6, D6 5, D7 2, D8 2, D9 3, D10 3, D11 2, D12 2, D13 4 | OK |
| ≤ 3 per cluster (panel) | none above 3 | OK |
| Panel horizons about 12 Q / 16 Y / 12 M | Q 12 / Y 23 / M 5 | **Discrepancy (minor):** M is 7 short and Y is 7 over. Stage 03 recorded this; v1.0 panel questions run to their deadlines (§4.1), so the mix can be rebalanced only at replacement. |
| Tail questions 3–4 | 3 (Q-0151, Q-0153, Q-0155) | OK |
| Open questions 20–30 | 22 | OK |
| ≤ 50% Q, ≥ 25% Y, ≥ 15% M (signposts excluded) | Q 3 (23%), Y 8 (62%), M 2 (15.4%) of 13 | OK (M at the floor) |
| ≥ 20% LEVEL | 6 of 22 (27%) | OK |
| ≥ 60% origin from the model | 100% (CHAIN 8, LEDGER 9, DRIVER_GAP 2, QUIET 1, TAIL 2) | OK |
| ≥ 3 CONDITIONAL pairs (chains active: 18) | 3: Q-0166 → Q-0165, Q-0168 → Q-0167, Q-0169 → Q-0146 | OK |
| ≥ 2 signposts per M question | none with fewer than 2 (7 new M questions, 14 signposts) | OK |
| ACTIVE ≤ 100 | 100 | OK (at the cap) |
| Panel mean `impact` ≥ 3.5 | **3.15** | **Discrepancy (minor), flagged as the methodology requires.** The low drivers are D8 (2.2), D9 (2.2) and D10 (2.2) among active questions. Stage 03 also flagged it. |
| One `question_meta.csv` row per new question, committed before the freeze | 36 of 36 (NEW); all in 9b9ccbe, before b50e93f; 0 ACTIVE questions without a row | OK |
| CONDITIONAL with its trigger and a `conditional_on` relation | 3 of 3 | OK |
| LEVEL rungs with `higher_threshold` | the 4 new ladders (Q-0161/62, Q-0163/64, Q-0170–72, Q-0173–75): 6 relations, complete | OK. The 14 RETRO LEVEL questions of v1.0 are single thresholds, not ladders (observation). |
| Window after INFO_CUTOFF | the EVENT and SIGNPOST windows open 02.12.2026; the LEVEL questions read values for 2027 dates or the SIPRI 2026 release; Q-0169's response window follows a Knesset vote not yet held at the cutoff | OK |
| One readable deciding source and a fallback | all 36 name sources in `resolution_source`, but only 4 label a fallback. 3 name a single publisher: Q-0163 and Q-0164 (FAO, website and harvested snapshot) and Q-0180 (MOFCOM list). Q-0173–Q-0175 name two outlets of the NBP. | **Discrepancy (minor):** the rule is not written in the Deciding/Fallback form used in edition 03. The first-listed source serves as the deciding one. |
| Recorded source read in `03_question_bank_changes.md` | 36 of 36 rows give the source read with its value and date (§2.1, §2.2) | OK |
| Questions resolved in stage 03 item 1.8 (`verify = Y`) | none (03 §6; Q-0145 left for stage 01/I) | OK (nothing to flag) |
| Triviality (≤ 20% outside 0.05–0.95) | 18 of 100 (18.0%; stage 06) | OK (2 questions from the limit) |

**Observations (minor, for the quarterly review):**

- **`p_status_quo` on Q-0143 and Q-0178:** both shutdown questions carry 0.90. The red team (05 §2.3) and stage 07 (J.5) consider this a misapplication of §4.8, since a lapse is a change of state even though it follows from no decision. The registry is not corrected (rule 3.7).
- **Actor models:** none exist for Israel, North Korea or the Houthis, although Q-0169 depends on the Israeli one (05 §5a).

## 7. Source perspectives

**Facts by perspective** (186 G records). The mechanical count removes text in parentheses and drops "none" tags. A record may carry several tags.

| Perspective | Records with this tag | Share | This perspective only | Edition 03 (share with tag) |
|---|---|---|---|---|
| W | 114 | 61% | 15 (8%) | 53% (W only 30%) |
| A | 127 | 68% | 20 (11%) | 43% |
| T | 135 | 73% | 23 (12%) | 40% |
| More than one | — | — | 128 (69%), of which all three 62 (33%) | 31% |
| None | — | — | 0 | 1 |

By group (W/A/T): G1 33/30/38; G2 21/26/29; G3 27/24/18; G4 33/47/50.

The files' own coverage sections give G1 33/30/38, G2 19/26/29, G3 27/24/18 and G4 35/47/50. These are the same counts, except W in G2 (+2) and G4 (−2) from differences in tag parsing.

**Correction to this check's method.** The first attempt's parser counted only the first tag of each record. It was replaced, and only the corrected count is used here.

**Key events.** For the first time all four G files carry the fixed-form "Incomplete key events" table, as edition 03 proposal 4 asked:

- **Incomplete:** 35 events (G1 9, G2 10, G3 7, G4 9). J.3 copies all 35 and adds 7 more, so no correction is needed.
- **Complete:** G2 names 9 complete key events and G3 names 5. G1 and G4 name no count (G4 marks some events "Complete." in the text).

**Discrepancy (minor):** the share of key events with three perspectives cannot be computed on the edition 03 basis (78%). The coverage section should also state the number of complete key events.

Standing gaps, recorded again: the third-party front assessment for the fourth edition running, and the Russian official reaction to a US base in Poland.

## 7a. Coverage (framework 1.1)

| Measure | Edition 04 | Edition 03 |
|---|---|---|
| Harvested items in window / languages / countries | 76,900 (37,887 matched) / 54 / 127 in `manifest.json` (used by the report header) vs 128 in `coverage.md` (minor, as in edition 03) | 188,978 / 53 / 125–126 |
| Western share of harvested items | 24% (24.3%) | 26% |
| Western share of fact records | 61% carry W; 8% W only | 53%; 30% |
| Languages used in stage 02 (opened or searched) | 17: EN, RU, FA, TR, AR, HE, PL, UK, ZH, DE, ET (search), LT, CS, DA, FR, SR/BS, ES. G1 11, G2 9 (+FR and FA searched), G3 6, G4 11. Persian and Turkish were opened for PIR-5 (edition 03 proposal 5); Arabic Gulf items were not opened in G4 (gap). | 11 |
| Silent required cells (`coverage.md`) | 5: SA:official, JP:official, EE:official, GL:independent_exile, BG:official | 8 |
| Silent cells closed by stage 02 | GL:independent_exile — closed (Sermitsiaq, G4). SA:official — not closed (spa.gov.sa empty page). JP:official — not closed (mofa.go.jp 403). EE:official — not closed (valitsus.ee 404). BG:official — not searched (no key event). | 1 closed, 2 partly |
| Facts resting on a primary source read directly | 38 of 186 (20%): G1 9, G2 9, G3 14, G4 6. About 64 more rest on official statements relayed closely. | 48 of 218 (22%) |
| Flagged concepts (mandatory searches) | `fuel_poland` (W>80%, searched in DE, LT, CS), `nuclear_uranium` (<3 languages, searched in FR, RU, TR, FA), `pl_rule_of_law` (W>80%: no W or T coverage of the 30.11 vetoes found) | `fuel_poland`, `us_posture_europe`, `arctic_greenland` |

ASSESSMENT (confidence: medium): the records widened markedly. More languages were used, the actor-language reads for Persian and Turkish were done, and most records now carry two or three perspectives, although the corpus was about 60% smaller in items than edition 03's. Japanese and Saudi official channels are silent for the third edition running.

## 8. Log

**Stage times** (provenance; local time, CET = UTC+1):

| Stage | Start | Resumed | End | Commit |
|---|---|---|---|---|
| H digest (inside 00) | 30.11 20:34 | — | 20:38 | 382d2ab |
| 00 | 30.11 20:34 | — | 20:41 | 7590b07 |
| 01 | 30.11 20:41 | — | 20:56 | ddca2db |
| V | 30.11 20:56 | — | 21:04 | 8ee8d26 |
| 02 G1 | 30.11 21:05 | 23:08 | 23:27 | 4623028 |
| 02 G2 | 30.11 23:28 | 01.12 04:39 | 04:55 | a7779b8 |
| 02 G3 | 01.12 04:55 | — | 05:15 | 55d7f70 |
| 02 G4 | 01.12 05:16 | 10:20 | 10:50 | 0a2e826 |
| W | 01.12 10:50 | 16:00 | 16:15 | 9dd8dab |
| 03 (INFO_CUTOFF 16:15) | 01.12 16:15 | 21:31 | 21:51 | 9b9ccbe |
| 04 A | 01.12 21:52 | — | 22:06 | a54c536 |
| 04 B | 01.12 22:06 | 02.12 02:07 | 02:19 | 18f3268 |
| 04 C | 02.12 02:20 | — | 02:32 | 368e007 |
| 04 B2 (blocked 02:38, d275301; owner decision) | 02.12 02:33 | 14:39 | 14:42 | 6b0e424 |
| 05 | 02.12 14:42 | — | 14:50 | a5ed91b |
| 06 (freeze b50e93f 14:53) | 02.12 14:50 | — | 14:58 | 165977d |
| 07 | 02.12 14:58 | 15:02 | 15:19 | 8297db5 |
| 08 | 02.12 15:19 | 20:24 | see the log entry | edition-04 stage-08 |

**Minor inconsistencies in times** (rounding, nothing changes): the B2 log gives its resume as 14:38 and provenance as 14:39; the 06 log gives its end as 14:59 and provenance as 14:58.

**Interrupted stages:** 02-G1, 02-G2, 02-G4, W, 03, 04-B, 04-B2, 07 and 08. All were continued from the gaps. 04-B2 was blocked by a guard defect and continued after an owner decision.

**Problems recorded:**

- **Unreadable or blocked sources:** USNI, mofa.go.jp, japantimes, consilium.europa.eu, washingtonpost (403); kremlin.ru, dw.com, bbc, politico.eu (not fetchable); spa.gov.sa (empty); opec.org (402); ctbto.org (403).
- **Benchmarks:** Polymarket unreachable (DNS) and Metaculus 403, for the second edition running.
- **Process:**
  - no PDF converter (Markdown only);
  - the permission layer refuses inline Python, heredocs and several shell forms, so one-off scripts were run from git-ignored `data/tmp_*` directories. The 04-B runner did so after refusals; it is listed in AUTOPILOT_INBOX.md.

**Prompt-injection attempts:** none reported in any stage. None was found in stage 08 on the 17 pages fetched.

**Result: OK.**

## 9. Provenance

`python3 tools/pipeline.py provenance` (written to `provenance.md`), and `provenance.jsonl`:

- **Records:** every stage has start and end records: H digest, 00, 01, V, 02 G1–G4, W, 03, 04 A/B/C/B2, 05, 06 and 07. The 08 start record (14:19:45Z, from the attempt that wrote no output) and its resume record (19:24:40Z) exist. Its end record is written at the end of this stage.
- **Resume records:** each interrupted stage (02 G1, G2, G4; W; 03; 04 B; 04 B2; 07; 08) has one.
- **Versions:** framework 2.0.1 only; methodology v1.1 only; harvester 1.5.1; one `claude_md_sha` and one `methodology_sha`; Claude CLI 2.1.325; model claude-opus-5-5 on every start and resume record (end records carry no model, by tool design).
- **Dirty files at start:** 2 at the start of 00 and of H digest, named (`editions/CURRENT.md` and the new edition directory). Every other stage started with 0.
- **Framework files changed during the edition (minor, owner-approved):** commit 2bfbb61 (02.12 14:35) changed `tools/blindness_guard.py`, `tests/test_blindness_guard.py`, `prompts/04_forecasts.md` (B2 step 5) and `methodology/methodology_changes.md`. This was between stages 04-C and 05, without a VERSION change, by owner decision.
  - As a result, stage 04 carries two prompt hashes: 45e7812a738c88c3 for A, B, C and the B2 start, and 79647674d4dd4acd for the B2 resume.
  - The change touched only the B2 branch. Unit tests pass (80).
- **Other notes:** H digest ran inside stage 00 (its start, 19:34:23Z, falls between the 00 start and end).

**Result: OK with notes.**

## Corrections made in the report (stage 08)

1. **TTF close on 30.11 (item 1, G2-008):** 85.32 → **85.83 EUR/MWh**, with the record value noted. Changed in `07_report.md` (executive summary, section D table, ledger map G, K.3, block L) and in `07_state_block.md`. The source today shows 85.831. The window range 80.85–91.67 is unchanged and confirmed.
2. **J.1, Iranian aircraft claims (item 1, G1-009):** "shot down (an F-16, …)" → "hit or shot down (MQ-9s, an MQ-1; an F-16 said to have been forced to land after a missile exploded near it)". Iran's army claimed a near-miss and an emergency landing, not a shoot-down (Anadolu, 21.11).

`07_annex_benchmarks.md` was not changed.

## Discrepancies not corrected (recorded only)

All are minor.

1. **G2-008:** the record holds 85.32 for the 30.11 TTF close, while the source shows 85.831. Corrected in the report, not in the record.
2. **G1-009:** the record says the F-16 was "hit". The source says a missile exploded near it.
3. **G1-011:** the dates 15.11 and 18.11 are not in the Stripes URL. They rest on USNI (403) and Euronews (not checked).
4. **G4-014:** "before Christmas" vs Meduza's "before the holidays".
5. **G2-030:** the gmw.cn article describes the BIS rule mainly as the third-country licence requirement.
6. **G3-020:** the key rate for 16–24.11 rests on the harvested snapshot. The live page now shows 25.11 onward.
7. **Lens and red-team record tables** have no `reaction_to` column (v1.1 §10). **B-07** has no date, although its article is dated 18.11 (C-01).
8. **Negative checks after the cutoff:** A-05 and A-06 (01.12, evening) and B-06 (02.12). They report absence only and saw no post-cutoff event.
9. **Panel mean impact 3.15** is below the 3.5 floor. **Panel horizons** are Q 12 / Y 23 / M 5 against about 12/16/12.
10. **Deciding and fallback sources** are not labelled for 32 of 36 new questions. Q-0163, Q-0164 and Q-0180 name a single publisher.
11. **`p_status_quo` 0.90 on Q-0143 and Q-0178** is a possible misapplication of §4.8 (red team).
12. **The key-event share with three perspectives** cannot be computed, because G1 and G4 state no count of complete key events.
13. **Silent cells:** SA:official, JP:official and EE:official were not closed, and BG:official was not searched. The third-party front assessment is missing for the fourth edition running.
14. **Blindness exposures in 04-B** (another lens's log entry; an unrequested market probability in a search summary). No values were used.
15. **Guard blocks:** in 04-B2 (a defect, fixed by owner decision) and in 05 (one grep). Both were respected.
16. **Countries:** 127 in `manifest.json` vs 128 in `coverage.md`.
17. **Framework files changed mid-edition** without a version bump (owner decision). Stage 04 has two prompt hashes.

## For the user (decisions and process proposals — need approval and an entry in `methodology_changes.md`)

1. **Panel mean impact below 3.5 and the panel's M shortfall:** for the quarterly review. Raise the panel's mean impact and add M questions when v1.0 panel questions resolve. This could be done by preferring D8, D9 and D10 replacements rated at impact ≥ 4, or by a rule on adopting RETRO questions.
2. **`p_status_quo` for lapses that follow from no decision** (Q-0143, Q-0178): clarify §4.8 at the quarterly review.
3. **Resolution sources:** restore the explicit "Deciding: … Fallback: …" form in `prompts/03_analysis.md` for v1.1 questions, with the fallback from a different publisher.
4. **Coverage sections of G1–G4:** also state the number of complete key events, so that the three-perspective share is comparable across editions.
5. **Lens and red-team record tables:** add the `reaction_to` column (v1.1 §10).
6. **Negative checks after the cutoff (stages 04–05):** still open from edition 03. State whether they are allowed and require the time of the check.
7. **04-B exposures:** confirm the minor classification (the same as edition 03). Consider a rule that lens sessions never display `log.md` beyond their own entry.

## Registration (item 10)

After the stage-08 commit and the `edition-04` tag, `python3 tools/pipeline.py register-edition` appends the edition-04 row to `registry/editions.csv`. The commit `edition-04 registered` follows.
