# Stage 08 — Quality control and closing of edition 05

Critical discrepancies open: 0

Date of check: 04.12.2026 · Edition state date: 03.12.2026 · Directory: `editions/2026-12-03_edition-05` · Model: claude-opus-5-5 · Framework 3.0.0 · Methodology v2.0, the World Board (first edition under it) · AUTO mode (autopilot)

Scope of corrections: only `07_report.md` was changed (4 corrections, listed at the end). Forecasts, the registry, `world_board/` and the files of stages 00–BF were not changed. Discrepancies in them are only recorded here.

How the checklist was applied: this is a methodology v2.0 edition. Checklist items 1, 2, 4, 5, 8, 9 and 10 apply as written. Items 3, 6 and 7 are replaced by 3v2, 6v2 and 7v2 (header of `prompts/08_quality_control.md`). Item 7a is applied to the harvest only, because v2.0 has no `02_facts/` records. Checks that assume v1.x outputs (stage 03–06 files, PIRs, lenses A/B/C, `INFO_CUTOFF`, the v1.1 panel quotas, `next_question_candidates.md`) are marked "not applicable".

## Summary

| # | Checkpoint | Result |
|---|---|---|
| 1 | Facts (sample of 15 URLs) | **OK after one correction.** 22 sourced facts in the report (14 moves, 4 signals of section 6, 2 items of sections 3 and Annex C, 2 resolutions). Sample (seed 5): 11 confirmed, 3 confirmed with a note, 1 partly confirmed (the TUR–RUS gas volumes of section 6), 0 contradicted. The unsupported volume figures were removed from the report. |
| 2 | Separation of fact / assessment / forecast | **OK.** Numerical probabilities appear only in section 5 (the v2.0 counterpart of section H). All 8 values there equal the registry AGG_RT rows. Other numbers are camp shares, NEP values, margins and scores, not probabilities. |
| 3v2 | Forecasts | **OK with a note.** All 8 new board questions (Q-0187 to Q-0194) have one AGG_RT row of edition 05, dated 2026-12-04. There were no earlier board questions. The freeze commit 1c23509 precedes the stage 07 commit 27d454b. No forecast row was appended after the freeze. The `question_meta.csv` rows are in the freeze commit itself, not in an earlier commit (minor). |
| 4 | Append-only registry | **OK.** `registry_guard.py edition-04`: append-only. In `questions.csv` only `status` and `notes` changed in existing rows (Q-0124, Q-0126, Q-0145). 8 rows were added. |
| 5 | Blindness | **OK.** No reference to benchmarks or forbidden domains in the BB, MS, BU and BF files. One read blocked by `blindness_guard.py` in stage BF (minor). `next_question_candidates.md`: not applicable (not produced in v2.0). |
| 6v2 | Board | **OK with minor discrepancies.** `board check` OK. `board.csv` has exactly one snapshot (05, 392 rows), unchanged since stage BU. No shift is reported. All 14 moves have sources and a §5.1 type name. 3 type assignments are loose, and 1 move rests on two Western sources only (minor). |
| 6 (v2.0 bank) | Question bank | **OK.** 8 new questions (target 5–10), all about the board, horizons of about 7 and 13 months (target 3–18). Each has a criterion, named deciding sources and a persistence baseline. v1.1 panel and open-question quotas: not applicable. |
| 7v2 | Sources by tile | **Discrepancy (minor).** All five sweeps were partial. Each MS file records its gaps by group. No per-tile account shows two sources from different sides for each swing tile. `world_board/country_sources.csv` (methodology §11) does not exist yet. |
| 7a | Coverage (harvest) | **OK with gaps.** 54 languages, Western share of items 25% (edition 04: 54 and 24%). 5 silent cells, none closed. The v1.x fact-record shares are not applicable. |
| 8 | Log | **Discrepancy (minor).** Every stage has an entry. The clock times of the BB and MS entries do not match provenance, and several lie after the start of this stage. No prompt-injection attempt was reported, and none was found in stage 08. |
| 9 | Provenance | **OK with notes.** Every stage has start and end records with model, framework and prompt hash. One framework (3.0.0) and one methodology (v2.0). Tools, data and the methodology file were changed during the edition without a version bump (minor, see D-06). |
| 10 | Registration | Done after the `edition-05` tag (see the end of this file and `registry/editions.csv`). |

## 1. Facts

**Population.** v2.0 has no fact-record files. The facts of the report are the moves of Annex B (their URLs are also in `world_board/moves.csv`) and the dated, sourced items in the other sections. There are 22 in all: MV-05-G1-01 … MV-05-G5-01 (14), the four signals of section 6, Pakistan's ratification announcement of 23.10.2026 (section 3), the Pakistani deployment (Annex C), and the two resolutions of section 5.

**Completeness.** Each of the 22 has a date, a publisher and a URL. The confidence marking in v2.0 is the move status (signed / in force / executed) and the notes in `moves.csv`. The Admiralty rating of v1.x is not part of the v2.0 moves register (not applicable). No outlet listed in `sources/harvest/no_republish.txt` is linked in the report.

**Sample.** The draw was 15 of the 22 IDs, sorted by name. It was made with awk (`srand(5)` and a Fisher–Yates shuffle) as a one-off command, because inline Python is refused by the permission settings. No file was saved in the repository. The first listed URL of each fact was fetched on 04.12.2026.

| Fact | URL checked | Result | Notes |
|---|---|---|---|
| MV-05-G2-02 (Benghazi strike) | aljazeera.com | Confirmed | 22.11. Russian corvette *Merkury* (Vantor imagery), hit by suspected sea drones, mostly capsized and sank. No claim of responsibility; Ukraine is suspected. |
| MV-05-G2-04 (TUR ratifies Mecca pact) | thedefensepost.com | Confirmed | Presidential decision No. 12017, Official Gazette 27.11. Parliament ratified on 05.11. The entry-into-force condition is not in this article; the report takes it from the decree text cited in `moves.csv` (not checked). |
| MV-05-G3-01 (US–MDG ACSA) | anews.com.tr | Confirmed with a note | Article of 18.11, signing "on Tuesday" (17.11 by inference, as the report says). Basing is not mentioned. **Note:** the article does not name the signatories (the `moves.csv` size field names them). |
| MV-05-G4-01 (FJI–AUS treaty) | pm.gov.au | Confirmed | Joint statement of 26.11 marks the entry into force. Armed-attack wording present. |
| MV-05-G4-02 (VUT Nakamal) | pm.gov.au | Confirmed | Release of 27.11: in force, no exact date given. No defence or base clause is described. |
| MV-05-G4-03 (SLB–AUS treaty) | aljazeera.com | Confirmed | 25.11, Canberra. Primary security partner, no foreign bases. Talks with China "ongoing". The article does not address entry into force; the report's "not yet in force" rests on the Defense Post (not checked). |
| MV-05-G4-04 (ACFTA 3.0) | news.cgtn.com | Confirmed | Takes effect 01.12.2026, announced 16.11 in Manila and confirmed by MOFCOM. Signed in October 2025. |
| MV-05-G4-05 (T-90S to Myanmar) | internazionale.it (Reuters) | Confirmed with a note | Delivery reported by Zvezda, number not stated. Reuters did not confirm it independently. **Note:** Reuters dates the broadcast to Saturday (28.11), United24 to 29.11. The report's annex now gives both. |
| MV-05-G5-01 (DSRB) | kyivindependent.com | Confirmed | 30.11, Luxembourg. 9 signatories as listed, EUR 100 bn, HQ in Canada, Lithuania pending. |
| Section 3: Pakistan ratification (23.10) | hurriyetdailynews.com | Confirmed | Foreign Office spokesperson, 23.10. Saudi Arabia "also completed" ratification, per the spokesperson. |
| Annex C: Pakistani deployment | al-monitor.com | Confirmed with a note | Army statement of 29.11, departure 28.11, no number. **Note:** the army cites "the existing framework of defence cooperation"; the link to the Mecca pact is Al-Monitor's. Corrected in the report. |
| Section 5: Q-0145 | ec.europa.eu (Eurostat SDMX) | Confirmed | November 2026 flash 3.7 (October 4.0). |
| Section 6: Armenia border guards | hurriyetdailynews.com | Confirmed | 26.11, "in the coming years", no timetable. The only document named is the existing 1992 agreement. |
| Section 6: Gaza stabilization force | al-monitor.com | Confirmed | 29.11, pilot ISF approved, Mladenov says Israel signed the SOFA. No troops reported in Gaza. |
| Section 6: TUR–RUS gas contract | interfax.com; turkiyetoday.com | **Partly confirmed** | Novak, 27.11: extended by three years at "the same volumes". **Neither source gives a contracted volume.** The report's "5.75 or 22 bcm a year" is not supported (MS G1 gives "about 22 bcm combined" without a source). Both sources give actual supply of 21 bcm in 2025. Corrected in the report. |

Result: 15 sampled. 11 confirmed, 3 confirmed with notes, 1 partly confirmed, 0 contradicted. The one unsupported detail was corrected, so **no critical item remains open from item 1**.

## 2. Separation of fact / assessment / forecast

- Probabilities appear only in section 5: the 8 board forecasts and the persistence baseline (0.10). They were compared line by line with the AGG_RT rows of `registry/forecasts.csv` and match.
- The swing board (section 4) says that its order is a judgement, not a probability. Sections 1, 3 and 4 mark their judgements ASSESSMENT.
- Percentages in sections 1–2 and the state block are camp shares of military weight or GDP. They were recounted from `world_board/board.csv` (tile counts per camp and firmness counts match). The scores in section 5 and the state block are taken from `01_scores.md`.
- Result: OK. No critical item.

## 3v2. Forecasts

- New board questions: Q-0187 to Q-0194 (`edition_created` 05, `type` BOARD, status ACTIVE). Each has exactly one AGG_RT row of edition 05, dated 2026-12-04 (the forecasting day of stage BF). No other board question exists.
- v1.x questions (98 active) are not re-forecast (methodology v2.0 §14). Not applicable.
- `INFO_CUTOFF`: not applicable. v2.0 has no `03_analysis.md`. The forecast date is the BF day (04.12.2026), one day after the state date. No forecast row is dated later than its freeze.
- The freeze commit 1c23509 (04.12.2026 03:16) precedes the stage BF commit d9e91eb and the stage 07 commit 27d454b. `registry/forecasts.csv` has not changed since the freeze.
- `question_meta.csv`: one row for each new question (form BOARD_MOVE ×7, BOARD_PATRON ×1, origin BOARD, rating NEW). The rows were written in the freeze commit itself, not before it. The BF prompt asks for both in the same stage, so this is not a write after the freeze. **D-01 (minor).**

## 4. Append-only registry

- `python3 tools/registry_guard.py edition-04`: "working tree is append-only".
- `git diff edition-04 HEAD -- registry/`: `forecasts.csv` +8, `question_meta.csv` +8, `resolutions.csv` +2, `editions.csv` +1 (the edition-04 registration). No line was removed.
- `questions.csv`: 8 rows added. In existing rows only `status` and `notes` changed (word diff): Q-0126 and Q-0145 status ACTIVE → RESOLVED plus a note; Q-0124 a note only (still ACTIVE).
- `world_board/board.csv` and `world_board/moves.csv` (append-only by rule 3.19): no removed lines since `edition-04`.
- Result: OK.

## 5. Blindness

- Forbidden stage in v2.0: BF (rule 3.8). `BF_forecasts.md` and `BF_rows.csv` name no benchmark, forecasting site or prediction market. BF's own blindness note lists nothing forbidden opened.
- The log records one guard block: in stage BF, a direct read of `registry/forecasts.csv` was blocked by `tools/blindness_guard.py`. It was not needed and not worked around. A block is a prevented breach. **D-02 (minor).**
- Stage 00 (not a blind stage) reported that a search summary relayed a prediction-market figure on Gambia. It was not used or recorded, and no forbidden domain was visited (log, 03.12.2026 17:18).
- `next_question_candidates.md`: not applicable (not produced in v2.0).
- Result: OK. No critical item.

## 6v2. Board

- `python3 -m tools.board check`: "curated tables OK".
- `world_board/board.csv`: one snapshot (edition 05, 392 rows = 196 tiles × 2 dimensions), written in stage BU (0f09025). The file has not changed since then. There was no earlier snapshot, so no earlier row could change.
- Shifts: none reported (first snapshot). Nothing to check against moves.
- Moves of edition 05 (14 rows): every row has at least two source URLs and a type name of the §5.1 table (Concession, Arms, Force used, Treaty / pact, Trade measure). Minor points, **D-03**:
  - MV-05-G5-01 (DSRB founding articles) is typed "Treaty / pact" on the economic dimension; §5.1 would give "Finance".
  - MV-05-G2-03 (maritime delimitation) and MV-05-G4-02 (Nakamal) are typed "Treaty / pact" on "both" dimensions; §5.1 lists Treaty / pact as a security type. Neither changed a tie.
  - MV-05-G1-02 (Section 907 determination) is typed "Arms", but it is an enabling act, not a contract or delivery. Its two sources (Euronews, RFE/RL) are both Western, and no primary text (Federal Register) was found. That is short of the §5.2 standard. It changed no tie, and the report says so.
- Statements: section 6 of the report lists statements explicitly as not counting. The Pakistani deployment is held as a signal. Swing board item 2 described the Mecca pact as "ratified by all three, per the parties", while the Saudi ratification rests on Pakistan's Foreign Office alone. It was reworded (correction 4). No report item, shift or tie rests on a statement alone.
- Result: OK with minor discrepancies.

## 6. Question bank (v2.0 §7)

- 8 new questions, within the 5–10 target. All are about the board: 7 binding moves that would change a tie and 1 patron change (MLI). None is about persons, statements or headlines.
- Horizons: 30.06.2027 (Q-0187, Q-0188, Q-0191; about 7 months) and 31.12.2027 (the other 5; about 13 months). All within 3–18 months.
- Each question names its deciding sources in `resolution_source`, with more than one source. "Deciding" and "fallback" are not labelled as such (minor, **D-04**). `p_status_quo` = 0.10 (persistence), as the BF prompt sets.
- Window: Q-0189, Q-0193 and Q-0194 open the window on 05.12.2026. The others ask for an event that had not happened at creation ("by" the deadline). That is acceptable for entry into force and completion events.
- v1.1 checks (panel 40, open-question quotas, ACTIVE ≤ 100 without signposts, CONDITIONAL pairs, LEVEL rungs): not applicable to v2.0 questions. ACTIVE is now 106 (98 v1.x + 8 board). The v1.1 cap applies to the v1.1 bank, which only runs down from here.
- Questions resolved in stage 01 this edition: Q-0126 and Q-0145. Neither carries `verify = Y`: both read a single published number. Stage 03 item 1.8 does not exist in v2.0.

## 7v2. Sources

- The five sweeps (MS G1–G5) were all partial. Each file has a "Gaps" section listing the tiles not searched (e.g. G1: AND, LIE, MCO, SMR, ISL, IRL, CHE, AUT, CYP, ALB, GRC; G4: KIR, TON, NPL, MNG, LAO, MDV, KHM; G5: BRA, PER, CHL, URY, TTO, GUY, JAM, HTI, small Caribbean tiles). G4 did not search the harvest corpus.
- No board snapshot existed during the sweeps, so the swing tiles were chosen by judgement. The sweep files give no per-tile list of sources by side. Moves with one-sided sourcing are flagged in `moves.csv` (MV-05-G4-02, MV-05-G4-05, MV-05-G1-02).
- `world_board/country_sources.csv` (methodology §11) does not exist yet.
- **D-05 (minor):** the rule "each swing tile has two sources from different sides, or the gap is recorded" is met only at group level. The next sweep can use the 136 swing tiles of the first snapshot.

## 7a. Coverage (harvest)

From `02_harvest/coverage.md` (window 16.11–03.12.2026), against edition 04:

| Measure | Edition 05 | Edition 04 |
|---|---|---|
| Items in window | 92,240 (45,903 matched) | 76,900 (37,887 matched) |
| Languages | 54 | 54 |
| Countries of publication | 128 | 128 |
| Western share of items | 25% | 24% |
| Silent required cells | 5: SA, JP, EE, BG official; GL independent | 5 (1 closed in stage 02) |

The silent cells were not closed: v2.0 has no stage 02, and the MS sweeps used web search. The share of fact records by perspective and the share resting on a primary source are not applicable (no fact records). Of the 14 moves, 4 cite a primary or government source directly (MV-05-G4-01, MV-05-G4-02 pm.gov.au/dfat.gov.au; MV-05-G2-05 QNA; MV-05-G1-01 Armenpress, a state agency).

## 8. Log

- Every stage of the edition (00, H, 01, BB G1–G5, MS G1–G5, BU, BF, 07) has a log entry with outputs, searches, blocks and AUTO defaults. Interrupted stages: 01 (no output, resumed), MS G2 (no output, resumed). BB G1–G5 were each resumed once after a partial first pass.
- **D-07 (minor):** the clock times in the BB and MS entries do not match provenance. For example, provenance has BB G1 at 20:24–20:27 UTC (21:24 CET) and MS G5 at 02:00–02:02 UTC (03:02 CET). The log gives "03.12.2026 22:30" and "04.12.2026 14:00", and the last is later than the start of this stage (04.12.2026 03:22 CET). The MS G4 entry is outside the table, and the BB/MS entries give no separate start and end time. The log was not changed; provenance is the reliable record of time.
- Prompt injection: none reported in any stage, and none found in the 17 pages fetched in this stage.

## 9. Provenance

`python3 tools/pipeline.py provenance`:
- Every stage (H, 00, 01, BB G1–G5, MS G1–G5, BU, BF, 07, 08) has a start record. Every stage except 08 (running) has an end record. Each record has a model id (claude-opus-5-5 for 00, H, 01, BU, BF, 07, 08; claude-sonnet-5-5 for BB and MS, as the light runner prescribes), framework 3.0.0, methodology v2.0, harvester 1.5.1 and a prompt hash.
- Resumed stages have `resume` records: 01, BB G1–G5, MS G2. The summary table prints the BB resume records as separate rows with no argument and no model, although the JSONL records carry both (display issue of `pipeline.py provenance`, minor, part of D-08).
- Dirty files at start: 00 and H (CURRENT.md and the new edition directory, expected); BB G1 (`tools/board/fetch.py`, `world_board/leverage.csv`, `world_board/structural.csv`).
- **D-06 (minor):** framework files changed during the edition without a version bump and without an entry in `methodology_changes.md`:
  - the BB G1 commit 5242164 swept in uncommitted baseline work: `methodology_v2.0.md` §14 (new note "Substitutability"), `world_board/weights.csv` (`use_concentration = 0`), `tools/board/fetch.py`, `tools/board/leverage.py`;
  - commits 7e6f30d (leverage rebuild from Comtrade, concentration term off) and f5f0298 (a binding tie makes only the stronger party a patron; test added) landed between BB G3 and BB G4.
  
  All of this came before the board snapshot (BU) and the freeze (BF), so the snapshot and the forecasts use one consistent rule set. Methodology v2.0 §12–13 plans calibration during the baseline build. But rule 3.12 asks for an entry in `methodology_changes.md`, and there is none for these two rule changes. For the owner or the quarterly review.
- One framework version and one methodology version in the edition.

## List of discrepancies

| ID | Item | Severity | Description |
|---|---|---|---|
| D-01 | 3v2 | minor | `question_meta.csv` rows written in the freeze commit itself, not in an earlier commit. |
| D-02 | 5 | minor | One `blindness_guard.py` block in stage BF (direct read of `registry/forecasts.csv`); a prevented breach. |
| D-03 | 6v2 | minor | Loose §5.1 type assignments (MV-05-G5-01, MV-05-G2-03, MV-05-G4-02). MV-05-G1-02 is an enabling act typed "Arms" and rests on two Western sources with no primary text. No tie changed. |
| D-04 | 6 | minor | New questions list several deciding sources but do not label the deciding one and the fallback. |
| D-05 | 7v2 | minor | Source sides recorded per group, not per swing tile. `world_board/country_sources.csv` missing. All sweeps partial (gaps recorded). |
| D-06 | 9 | minor | Methodology note, weights and board tools changed mid-edition (5242164, 7e6f30d, f5f0298) without a VERSION bump or an entry in `methodology_changes.md`. All before the snapshot and the freeze. |
| D-07 | 8 | minor | BB/MS log times do not match provenance; some are later than this stage. MS G4 entry outside the table. |
| D-08 | 9 | minor | `pipeline.py provenance` shows BB resume records as rows with no argument or model (the JSONL is complete). |
| D-09 | 1 | minor (corrected) | Section 6 gave TUR–RUS gas volumes ("5.75 or 22 bcm") that neither cited source supports. |
| D-10 | 1 | minor (corrected) | MV-05-G4-05: sources disagree on the broadcast date (28.11 or 29.11). `moves.csv` keeps 29.11. |
| D-11 | 1 | minor (corrected) | Annex C: the Pakistani army did not name the Mecca pact as the framework of the deployment. |
| D-12 | 6v2 | minor (corrected) | Swing board item 2 gave the Saudi ratification as stated by "the parties"; it rests on Pakistan's Foreign Office alone. |

Critical items: none. A sampled fact was not supported (D-09), but it was corrected in the report. No probability appears outside section 5, no non-append registry change was found, no blindness breach was found, no forecast was appended after the freeze, no board snapshot was edited, and no shift was reported without a move.

## Corrections made to the report (`07_report.md`)

1. Section 6, Türkiye–Russia: "Reported volumes differ (5.75 or 22 bcm a year)" → the contract is extended at "the same volumes"; neither report gives the contracted annual volume (pipeline supply was 21 bcm in 2025).
2. Annex B, MV-05-G4-05: date "29.11.2026" → "29.11.2026 (broadcast; Reuters gives Saturday 28.11)".
3. Annex C, Pakistani deployment: "under the Mecca pact framework" → under "the existing framework of defence cooperation"; Al-Monitor links it to the Mecca pact.
4. Section 4, swing board item 2: "ratified by all three, per the parties" → ratified by TUR (Official Gazette) and PAK; SAU ratification per Pakistan's Foreign Office only.

`07_state_block.md` needed no correction (camp shares and tile counts recounted from `board.csv`).

## Other checks

- Unit tests: `python3 -m unittest discover -s tests -t .`: 90 tests OK.
- Stage 08 searches: 0 WebSearch, 17 WebFetch (the sample). No forbidden domain visited. No instructions found in the content viewed.

## Registration

After the stage 08 commit 3e029d7 and the tag `edition-05`, `python3 tools/pipeline.py register-edition` appended one row to `registry/editions.csv`: framework 3.0.0, methodology v2.0, models claude-opus-5-5 + claude-sonnet-5-5, freeze commit 1c23509, report commit 3e029d7, tag edition-05, harvest manifest fcf62df4b6fc1de8.
