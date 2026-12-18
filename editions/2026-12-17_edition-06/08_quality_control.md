# Stage 08 — Quality control and closing of edition 06

Critical discrepancies open: 0

Date of check: 18.12.2026 · Edition state date: 17.12.2026 · Directory: `editions/2026-12-17_edition-06` · Model: claude-opus-5-5 · Framework 4.3.0 · Methodology v2.0, the World Board (second edition under it) · AUTO mode (autopilot)

Stage 08 was started at 17.12.2026 23:15 UTC and interrupted before it wrote any output. It was continued with `stage-resume` at 18.12.2026 03:16 UTC (rule 3.10). All checks below were run in the resumed session.

Scope of corrections: only `07_report.md` was changed (10 corrections, listed at the end). Forecasts, the registry, `world_board/`, `world_graph/`, `staging/` and the files of stages 00–BF were not changed. Discrepancies in them are only recorded here.

How the checklist was applied: this is a methodology v2.0 edition. Checklist items 1, 2, 4, 5, 8, 9 and 10 apply as written. Items 3, 6 and 7 are replaced by 3v2, 6v2 and 7v2 (header of `prompts/08_quality_control.md`). Item 7a is applied to the harvest only, because v2.0 has no `02_facts/` records (the directory is empty). Checks that assume v1.x outputs are marked "not applicable": stage 03–06 files, PIRs, lenses A/B/C, `INFO_CUTOFF`, the v1.1 panel quotas and `next_question_candidates.md`.

## Summary

| # | Checkpoint | Result |
|---|---|---|
| 1 | Facts (sample of 15) | **OK after corrections.** 29 sourced facts in the report. Sample (seed 6): 9 confirmed, 4 confirmed with a note, 1 partly confirmed (UKR training mission: the source does not place trainers in Ukraine), 1 not verifiable here (MV-06-G1-04: both sources unreadable). 0 contradicted. The report was corrected or annotated for each. Two unsampled facts had no URL; links were added. |
| 2 | Separation of fact / assessment / forecast | **OK.** Numerical probabilities appear only in section 5 (the v2.0 counterpart of section H). All 13 values and the 8 "05" values match the AGG_RT rows of `registry/forecasts.csv`. Other decimals are rule weights, leverage scores and margins. |
| 3v2 | Forecasts | **OK with a note.** All 13 active board questions (8 carried over, 5 new) have one AGG_RT row of edition 06, dated 2026-12-18. The freeze commit 40e828a precedes the BF commit 4557f26 and the stage 07 commit 6e0cc7c. `forecasts.csv` has not changed since the freeze. The `question_meta.csv` rows are in the freeze commit itself (minor, D-01). |
| 4 | Append-only registry | **OK.** `registry_guard.py edition-05`: append-only. `git diff edition-05 HEAD` removes no line from `forecasts.csv`, `benchmarks.csv`, `resolutions.csv`, `question_meta.csv`, `relations.csv`, `question_subjects.csv` or `board.csv`. In `questions.csv` only `status` and `notes` changed in 7 existing rows, and 5 rows were added. |
| 5 | Blindness | **OK.** BB, MS, BU and BF files name no benchmark, forecasting site or prediction market. The guard blocked two shell commands in stage BF (minor, D-02). `next_question_candidates.md`: not applicable. |
| 6v2 | Board | **OK with minor discrepancies.** `board check`: "rule tables OK · graph OK". `graph check`: "graph OK". `board.csv` gained exactly one snapshot (06, 588 rows), and no earlier row changed. No shift is reported, and no snapshot row carries a move. All 14 moves of the window have sources and a §5.1 type name, but 5 type assignments are loose (D-03). No report item rests on a statement alone. |
| 6 (v2.0 bank) | Question bank | **OK with a minor point.** 5 new questions (target 5–10), all about the board. Horizons are about 6.5 to 18.4 months; Q-0197 is just over the 18-month limit (D-04). |
| 7v2 | Sources by tile | **Discrepancy (minor).** All five sweeps were partial, and G2–G5 made no primary-source checks. Source sides are recorded per move, not per swing tile. `world_board/country_sources.csv` still does not exist (D-05). |
| 7a | Coverage (harvest) | **Discrepancy (minor).** Western share of items 24% (edition 05: 25%), but the harvest is narrower: 38 languages (54) and 88 countries of publication (128). There are 7 silent cells (edition 05: 5), none closed. GDELT event dyads have failed since 04.12 (D-06). |
| 8 | Log | **Discrepancy (minor).** Every stage has an entry. Several BB and MS clock times contradict provenance and the git commits. Four MS entries are dated after their own commits, and three of them after the start of this stage (D-07). No prompt injection was reported. None was found in stage 08. |
| 9 | Provenance | **OK with notes.** Every stage has start and end records with model, framework 4.3.0, methodology v2.0 and a prompt hash. Resumed stages have `resume` records. The summary table hides the arg and model of resume records (D-08). No framework file changed during the edition. |
| 10 | Registration | Done after the `edition-06` tag (see the end of this file and `registry/editions.csv`). |

## 1. Facts

**Population.** v2.0 has no fact-record files. The facts of the report are the 29 dated, sourced items below:
- the 14 moves of Annex B (9 dated in the window, 5 recorded in it with earlier dates);
- the Colombian diplomatic breaks (Annex B);
- the US–India conclusion of talks (section 1);
- four structural facts behind the firmness changes of section 3 (Mecca pact signature, US port access in Greece, the UK training mission, the end of the US presence in Iraq) and the UCDP ingest;
- three resolutions (section 5);
- five statements of section 6.

**Completeness.** Each fact has a date, a publisher and a URL, with two exceptions: the Council's authorisation of the EU–India FTA (section 1, 09.12.2026) and the Federal Register publication of the Section 907 determination (section 5, Q-0194). Links were added for both (corrections 1 and 2). In v2.0 the confidence marking is the move status (signed / in force / executed); Annex B gives it for every move. The Admiralty rating of v1.x is not part of the v2.0 moves register (not applicable). The report links no outlet of `sources/harvest/no_republish.txt` (checked again for the links added in this stage).

**Sample.** 15 of the 29 IDs were drawn, sorted by name, with `random.Random(6).sample` (seed = edition number) as a one-off command. No file was saved in the repository. On 18.12.2026, the first listed URL of each fact was fetched, or the second when the first could not be read.

| Fact | URL checked | Result | Notes |
|---|---|---|---|
| Annex B: COL breaks with CUB and NIC | aljazeera.com (video page) | Confirmed | 15.12.2026. President De la Espriella "formally severed diplomatic relations with Cuba and Nicaragua". |
| MV-06-G1-01 (22nd package; Kulevi) | eur-lex.europa.eu (not readable: empty page / HTTP 202); oc-media.org | Confirmed with a note | OC Media confirms that the Kulevi refinery was delisted as part of the 22nd package, effective 25.01.2027. Stage V read the OJ entry for Reg. (EU) 2026/2846 on 17.12. The report said "in the same act"; the source says "package". Corrected (correction 6). |
| MV-06-G1-02 (EPF BIH, MNE) | consilium.europa.eu (HTTP 403); brusselstimes.com | Confirmed | 15.12.2026: EUR 95 m non-lethal in total (BIH 22 m, Ghana 40 m, MNE 33 m). |
| MV-06-G1-04 (Kyrgyz crypto tool) | thediplomat.com (HTTP 403); eur-lex.europa.eu (not readable); 2 web searches, 1 fetch (24.kg) | **Not verifiable here** | The Commission proposed the measure on 23.11.2026, and EU envoys agreed the package on 11.12. No readable source in this stage confirms that the adopted act contains the measure. The source was not read, so it was not found to contradict the report. The report already said "Act text not read"; it now says that stage 08 could not confirm the measure (correction 7). For stage G: recheck the move against the OJ text (D-13). |
| MV-20261205-02 (PAK troops to SAU) | dawn.com | Confirmed with a note | Send-off on 28.11.2026; no number given. **Note:** the army statement (ISPR) cites "agreed commitments and the established framework of defence cooperation" and names no agreement. The report said "under the 2025 defence agreement". Corrected (correction 5). |
| MV-20261208-01 (GBR–CHE FTA) | gov.uk | Confirmed with a note | 07.12.2026. The page refers to "today's signing" of a Swiss/UK FTA at a Downing Street meeting. No entry into force is mentioned. "Updated" and "London" come from the second source (Anadolu headline). |
| MV-20261208-02 (Faisaliah Tower) | al-monitor.com | Confirmed | 06.12.2026 (Sunday evening). Houthis claimed it; limited damage, no injuries. They had threatened the strike after a Saudi-led coalition attack in Sanaa. |
| Section 1: US–India talks concluded | thewire.in | Confirmed | 15.12.2026 (IST). The announcement of 14.12 at the G20 in Miami gave a "substantial conclusion"; the "final text would still have to be prepared for signature". |
| Section 3: Mecca pact signed 07.08.2026 | aljazeera.com | Confirmed with a note | Signed in Mecca on Friday 07.08.2026 by Erdoğan, Mohammed bin Salman and Shehbaz Sharif. The article's text calls it the "Mecca Joint Deterrence Agreement" (the URL says "joint defence agreement"). Neither entry into force nor ratification is mentioned, which is consistent with the report. |
| Section 3: UKR training mission | gov.uk | **Partly confirmed** | 05.06.2026. Operation Interflex is a UK-led multinational programme, with training "in the UK and overseas". **The page does not place UK trainers in Ukraine.** The security rule counts trainers present on the tile, so the GBR tie on UKR, and the UKR firmness change it causes, may be wrong in the data. The report's wording ("UK training mission recorded") is accurate, but a note was added to section 3 and Annex C (correction 8). For stage G or the quarterly review (D-14). |
| Section 5: Q-0017 | ecb.europa.eu | Confirmed | 17.12.2026: deposit facility rate +25 bp to 2.75%, effective 23.12.2026. |
| Section 6: Kaliningrad | spiegel.de (fetch refused by the tool); aljazeera.com via web search | Confirmed | On 10.12.2026, the Russian president said Moscow would reinforce its military presence in Kaliningrad, naming no systems (Al Jazeera, Defense Post, The Star). Transport flights were reported, but no deployment was confirmed. The Al Jazeera link was added as a second source (correction 9). A shell read of spiegel.de was refused by the permission layer. It was not retried. |
| Section 6: TRIPP Accords Declaration | rferl.org; aa.com.tr | Confirmed with a note | 15.12.2026, Miami. Signatories: USA, ARM, AZE, TUR, KAZ, UZB. **Note:** neither source says the text is non-binding. Anadolu describes pledges to cooperate and contrasts them with the binding US–Armenia framework agreement. The report's "creates no binding obligation" was reworded (correction 4). |
| Section 6: US–India "will sign" | aa.com.tr | Confirmed | 14.12.2026. The US president: "I'm actually signing two trade deals: one with Vietnam, one with India". |
| Section 6: US troop and Ukraine threat | arabnews.com | Confirmed with a note | The statement was made on Monday 07.12.2026 (Truth Social). **Note:** the article is dated 08.12.2026, not 07.12. Corrected (correction 3). |

Result: 15 sampled. 9 confirmed, 4 confirmed with notes, 1 partly confirmed, 1 not verifiable here, 0 contradicted. Each finding was corrected or annotated in the report, so **no critical item remains open from item 1**.

## 2. Separation of fact / assessment / forecast

- Probabilities appear only in section 5: the 13 board forecasts, the 8 earlier values in the "05 → 06" column, the persistence baseline (0.10) and the last official forecasts of the three resolved v1.0 questions. Each was compared with `registry/forecasts.csv` and matches.
- The swing board (section 4) says that its order is a judgement, not a probability. Sections 1 and 3 mark their judgements ASSESSMENT. One phrase, "the 10 most likely to move next", is a ranking and gives no number.
- Other decimals outside section 5:
  - rule weights and power-projection values (section 2);
  - leverage scores (GEO 0.279 / 0.266, section 4);
  - margins (Annex A).
- Percentages in sections 1–2 and in `07_state_block.md` are camp shares. Tile counts per camp were recounted from `world_board/board.csv`, as were the security firmness counts (14/59/2/121), the economic counts (34/20/0/142) and the 17 firmness changes. All match. Scores are taken from `01_scores.md`.
- Result: OK. No critical item.

## 3v2. Forecasts

- Active board questions: Q-0187 to Q-0199 (13; `type` BOARD, status ACTIVE). Each has exactly one AGG_RT row of edition 06, dated 2026-12-18. That is the BF day in local time; BF ran 23:02–23:10 UTC on 17.12. No active board question is missing a row.
- v1.x questions (92 active) are not re-forecast under v2.0 (methodology v2.0 §10). Not applicable.
- `INFO_CUTOFF`: not applicable. v2.0 has no `03_analysis.md`. No forecast row is dated later than its freeze.
- Commit order: freeze 40e828a (18.12.2026 00:09 CET), then BF 4557f26 (00:10) and stage 07 6e0cc7c (00:15). `registry/forecasts.csv` has not changed since 40e828a.
- `question_meta.csv` and `question_subjects.csv`: one meta row per new question (Q-0195 to Q-0199: BOARD_MOVE ×4, BOARD_SHARE ×1) and 14 subject rows. They were written in the freeze commit itself, as the BF prompt asks, not in an earlier commit. **D-01 (minor)**, as in edition 05.

## 4. Append-only registry

- `python3 tools/registry_guard.py edition-05`: "registry guard OK: edition-05 -> working tree is append-only".
- `git diff edition-05 HEAD -- registry/` adds lines only: `forecasts.csv` +13, `question_meta.csv` +5, `question_subjects.csv` +14, `resolutions.csv` +8, `editions.csv` +1 (the edition-05 registration). `benchmarks.csv` and `relations.csv` are unchanged.
- `questions.csv`: 5 rows were added (Q-0195 to Q-0199). The field-by-field comparison of existing rows shows changes only in `status` and `notes`:
  - Q-0017, Q-0019 and Q-0146: ACTIVE → RESOLVED (stage 01);
  - Q-0124, Q-0128 and Q-0142: ACTIVE → RESOLVED (interim resolutions between the editions);
  - Q-0169: a note only.
- `world_board/board.csv`, `world_graph/*.jsonl` and `staging/claims.jsonl` (append-only by rule 3.19): no line removed since `edition-05`.
- Result: OK.

## 5. Blindness

- In v2.0 the blind stage is BF (rule 3.8). `BF_forecasts.md` and `BF_rows.csv` name no benchmark file, forecasting site or prediction market. BF's blindness note says that earlier forecasts were read only with `pipeline.py lens-rows AGG_RT`.
- Guard blocks in the log:
  - BF: two shell commands were blocked because their text (a generator script) named forbidden file names. No forbidden file was read, and the text was reworded. A block is a prevented breach. **D-02 (minor).**
  - Stage 01 (not a blind stage): one block, because a log text named a rule-3.9 domain.
- Stage 01 also reported that a search summary quoted a price from a rule-3.9 exchange. The domain was not visited, and the figure was not used or recorded.
- `next_question_candidates.md`: not applicable (not produced in v2.0).
- Result: OK. No critical item.

## 6v2. Board

- `python3 -m tools.board check`: "rule tables OK · graph OK". `python3 -m tools.graph check`: "graph OK".
- `world_board/board.csv` holds one snapshot of edition 06: 588 rows (196 tiles × security, economic, leverage), written in stage BU (ac555eb). The edition 05 snapshot (392 rows) is unchanged. The file has not changed since BU.
- Shifts: none reported. No tile changed patron or bloc, and the `moves` column is empty for every row of the snapshot. The 17 firmness changes (11 from 2 to 0, 5 from 3 to 0, 1 from 2 to 3) are reported as structural or tool changes, not as shifts.
- Moves of the window: 14 assert records plus 1 retraction (MV-20261204-02). Every record has at least one source and a type name from the §5.1 table. Three have a single source, all primary (consilium.europa.eu ×2, eur-lex.europa.eu). Loose type assignments, **D-03 (minor)**:
  - MV-06-G1-03 (EU–India FTA) is typed "Trade measure"; §5.1 gives "Trade bloc" for a signed FTA.
  - MV-20261208-01 (UK–Switzerland FTA) is typed "Treaty / pact" on the economic dimension; it should be "Trade bloc".
  - MV-06-G1-01 (22nd sanctions package) and MV-06-G1-04 (Kyrgyz crypto measure) are typed "Finance"; §5.1 lists a sanction in force as "Trade measure".
  - MV-20261212-01 (deportee flights to Jamaica) is typed "Treaty / pact", executed. It rests on a memorandum whose text is unpublished, and §5.1 treats MoUs as signals.
  
  None of these changed a tie.
- Statements: section 6 lists statements explicitly as not counting. The US–India announcement is held as a signal (disputed, Q-0196). No report item, shift or tie rests on a statement alone.
- Result: OK with minor discrepancies.

## 6. Question bank (v2.0 §7)

- 5 new questions, within the 5–10 target. All are about the board: 4 binding moves that would change a tie (BOARD_MOVE) and 1 camp-count question (BOARD_SHARE, Q-0198). None is about persons, statements or headlines.
- Horizons from 18.12.2026: Q-0196 30.06.2027 (about 6.5 months), Q-0195, Q-0198 and Q-0199 31.12.2027 (about 12.5 months), and Q-0197 30.06.2028 (about 18.4 months). Q-0197 is just over the 3–18 month range. **D-04 (minor).**
- Each question names its deciding sources in `resolution_source`, several in each case, plus the evidence standard of §5.2. "Deciding" and "fallback" are not labelled as such (minor, part of D-04, as in edition 05). `p_status_quo` = 0.10 (persistence).
- Windows: Q-0197 and Q-0199 open on 18.12.2026. Q-0198 counts only moves dated on or after 18.12.2026. Q-0195 and Q-0196 ask for an event that had not happened at creation (application or entry into force; signature plus entry into force).
- v1.1 checks (panel 40, open-question quotas, CONDITIONAL pairs, LEVEL rungs): not applicable to v2.0 questions. ACTIVE is 105 (92 v1.x + 13 board).
- Questions resolved in stage 01 this edition: Q-0019 carries VERIFY and was auto-verified by stage V (`user_approved` A). Q-0017 and Q-0146 read a single published decision. Stage 03 item 1.8 does not exist in v2.0.

## 7v2. Sources

- All five sweeps (MS G1–G5) were partial, and each file lists its gaps. G1 searched locked tiles only through harvest titles. G2–G5 made no primary-source checks (gazettes, ministries, customs). G3 and G4 searched most swing tiles only regionally. MS G4 notes that the search tool returned little dated December 2026, so a missing move is weak evidence.
- The sweep files record sides per move or relation: G5 marks W/A/T for the Colombian breaks. They do not record two sources from different sides for each swing tile. Moves sourced from one side only: MV-06-G1-03 rests on AP and Business Standard (both sides, no primary source); MV-06-G4-01 rests on the Taipei Times and Anadolu.
- `world_board/country_sources.csv` (methodology §11) still does not exist.
- **D-05 (minor):** the rule "each swing tile has two sources from different sides, or the gap is recorded" is met only at group level. This repeats edition 05's D-05.

## 7a. Coverage (harvest)

From `02_harvest/coverage.md` (window 03.12–17.12.2026), against edition 05:

| Measure | Edition 06 | Edition 05 |
|---|---|---|
| Items in window | 75,395 (36,662 matched) | 92,240 (45,903 matched) |
| Languages | 38 | 54 |
| Countries of publication | 88 | 128 |
| Western share of items | 24% | 25% |
| Silent required cells | 7: NATO, SA, JP, EE, BG official; VE state/loyal; GL independent | 5 |

The Western share held, but the corpus is narrower, by 16 languages and 40 countries of publication. The window is 14 days against 17. GDELT event dyads have failed since 04.12 (TLS error), and some feeds failed intermittently (`harvest_notes.md`). No silent cell was closed: v2.0 has no stage 02, and the sweeps used web search. **D-06 (minor).** The fact-record shares by perspective and by primary source are not applicable (no fact records). Of the 14 moves of the window, 5 cite a primary or official source directly:
- MV-06-G1-01 and MV-06-G1-04 (EUR-Lex);
- MV-06-G1-02 and MV-20261216-01 (Council);
- MV-20261212-02 (Federal Register, OFAC).

MV-20261208-01 (gov.uk) and MV-20261204-01 (DVIDS) are official pages.

## 8. Log

- Every stage of the edition has a log entry with outputs, searches, blocks and AUTO defaults: H, 00, 01, V, BB G1–G5, MS G1–G5, BU, BF and 07. Interrupted and resumed stages: BB G1, BB G2 (twice), MS G2, MS G4 and 08.
- **D-07 (minor):** log times contradict provenance and the commits:
  - MS G3: log 18.12.2026 00:40, commit 17.12 23:47 CET.
  - MS G4 and its resume: log 00:55 and 01:20, commits 23:49 and 23:50 CET.
  - MS G5: log 01:50, commit 23:52 CET.
  - MS G2 resume: log 00:10, commit 23:46 CET.
  
  Three of these times are later than the start of this stage (18.12 00:15 CET). The BB G2 resume entries are bullet lines outside the table. Provenance gives MS G2, G3 and G4 runs of about 1 minute each and G1 and G5 runs of about 2–4 minutes, while their entries report 6 to 22 web calls each. The search counts in those entries cannot be verified. The log was not changed; provenance and git are the reliable record of time.
- Prompt injection: none reported in any stage, and none found in the pages read in stage 08.

## 9. Provenance

`python3 tools/pipeline.py provenance`:
- Every stage has a start record: H, 00, 01, V, BB G1–G5, MS G1–G5, BU, BF, 07 and 08. All except 08 (running) have an end record. Each record has:
  - a model id: claude-opus-5-5 for H, 00, 01, V, BU, BF, 07 and 08; claude-sonnet-5-5 for BB and MS, as the light runner prescribes;
  - framework 4.3.0, methodology v2.0, harvester 1.5.1 and a prompt hash.
- Resume records: BB G1, BB G2 (×2), MS G2, MS G4 and 08 (this stage). In the JSONL they carry arg, model and framework. The summary table shows them as rows with no argument, model or framework. **D-08 (minor)**, a display issue repeated from edition 05.
- Dirty files at start:
  - 00 and H: `editions/CURRENT.md` and the new edition directory (expected).
  - BB G2 second resume: 6 paths (`BB_baseline_G2.md`, `log.md`, `provenance.jsonl`, `staging/claims.jsonl`, `world_graph/edges.jsonl`, `world_graph/nodes.jsonl`). These are uncommitted work of the interrupted run, committed with the resume (8548310).
  - 08 resume: the two provenance files of the interrupted start.
- No framework, methodology, rule-table, prompt or tool file changed between the stage H commit (4e3144e) and the stage 07 commit. The only commits between those that are not edition commits are autopilot heartbeats. One framework version and one methodology version in the edition.

## List of discrepancies

| ID | Item | Severity | Description |
|---|---|---|---|
| D-01 | 3v2 | minor | `question_meta.csv` and `question_subjects.csv` rows for Q-0195 to Q-0199 were written in the freeze commit itself, not in an earlier commit. |
| D-02 | 5 | minor | Two `blindness_guard.py` blocks in stage BF (shell command text naming forbidden file names). These are prevented breaches; nothing was read. |
| D-03 | 6v2 | minor | Loose §5.1 type assignments: MV-06-G1-03 and MV-20261208-01 (FTAs, not typed "Trade bloc"); MV-06-G1-01 and MV-06-G1-04 (sanctions typed "Finance"); MV-20261212-01 (an unpublished memorandum typed as an executed treaty). No tie changed. |
| D-04 | 6 | minor | Q-0197 horizon about 18.4 months (target 3–18). Deciding and fallback sources are not labelled. |
| D-05 | 7v2 | minor | Source sides are recorded per move, not per swing tile. `world_board/country_sources.csv` is missing. All sweeps were partial, and G2–G5 made no primary-source checks. |
| D-06 | 7a | minor | The harvest narrowed: 38 languages (54) and 88 countries (128). 7 silent cells, none closed. GDELT dyads have failed since 04.12. |
| D-07 | 8 | minor | MS and BB log times contradict provenance and commits; four entries are dated after their commits. MS run lengths of 1–4 minutes do not fit the search counts in the entries. |
| D-08 | 9 | minor | `pipeline.py provenance` shows resume records without arg, model or framework (the JSONL is complete). |
| D-09 | 1 | minor (corrected) | MV-20261205-02: the source names no agreement for the Pakistani deployment; the report said "under the 2025 defence agreement". |
| D-10 | 1 | minor (corrected) | Section 6: the Arab News article is dated 08.12.2026, not 07.12. |
| D-11 | 1 | minor (corrected) | Section 6: TRIPP declaration "creates no binding obligation" is not stated by either source. |
| D-12 | 1 | minor (corrected) | MV-06-G1-01: Kulevi delisted in the 22nd package (effective 25.01.2027); "in the same act" not supported by the readable source. |
| D-13 | 1 | minor (annotated) | MV-06-G1-04 (Kyrgyz crypto measure, "in force"): both sources unreadable in this stage, and no other source confirms it is in the adopted act. For stage G: check against the OJ text. |
| D-14 | 1 | minor (annotated) | The GBR tie on UKR rests on a page that does not place UK trainers in Ukraine; the UKR firmness change may be a data error. For stage G or the quarterly review. |
| D-15 | 1 | minor (corrected) | Two facts without URL: the Council authorisation of 09.12.2026 (section 1) and the Federal Register publication of 08.12.2026 (Q-0194). Links added. |
| D-16 | 1 | minor (corrected) | Section 6 Kaliningrad rested on one link (spiegel.de), which this stage could not read; a second source was added. |

Critical items: none open.
- No sampled fact was contradicted by its source. The partly supported and unverifiable facts were corrected or annotated in the report.
- No probability appears outside section 5.
- No registry change other than an append was found.
- No blindness breach was found.
- No forecast row was appended after the freeze or dated later than it.
- No `question_meta.csv` row was changed or written after the freeze.
- No board snapshot was edited after it was written.
- No shift was reported without a move.

## Corrections made to the report (`07_report.md`)

1. Section 1: "the Council authorised its provisional application on 09.12.2026" now reads "the Council authorised its signature and provisional application on 09.12.2026", with a link to the Brussels Times report of 10.12.2026.
2. Section 5, Q-0194: Federal Register link (document 2026-24970, 08.12.2026) added to "published in the Federal Register (08.12)".
3. Section 6, US threat: "Arab News, 07.12.2026" → "Arab News, 08.12.2026" (the statement date, 07.12, is unchanged).
4. Section 6, TRIPP: "The text creates no binding obligation (MS G1)." now reads "Neither report describes a binding obligation: the signatories pledge to cooperate on the route (MS G1 read the text as non-binding)."
5. Annex B, MV-20261205-02: "under the 2025 defence agreement" now reads "under 'agreed commitments and the established framework of defence cooperation' (army statement; no agreement named)".
6. Annex B, MV-06-G1-01: "delisted in the same act" → "delisted in the same package (effective 25.01.2027)".
7. Annex B, MV-06-G1-04: "Act text not read" is extended: stage 08 could not confirm the measure in the adopted act (EUR-Lex and The Diplomat not readable; proposed by the Commission on 23.11.2026).
8. Section 3, UKR row, and Annex C: note added that the source places Interflex training "in the UK and overseas", not in Ukraine, so the GBR tie may be wrong under the rules.
9. Section 6, Kaliningrad: second source added (Al Jazeera, 10.12.2026).
10. None to `07_state_block.md`. Camp shares, tile counts and firmness counts were recounted from `board.csv` and match.

## Other checks

- Unit tests: `python3 -m unittest discover -s tests -t .`: 124 tests OK.
- Stage 08 web use: 5 WebSearch and 20 WebFetch. Of the fetches, 2 returned HTTP 403 (consilium.europa.eu, thediplomat.com), 1 returned an empty page (eur-lex.europa.eu) and 1 was refused by the tool (spiegel.de). There were also 3 curl reads: EUR-Lex (×2, empty HTTP 202), The Wire (read), and the Federal Register API. One curl read of spiegel.de was refused by the permission layer and was not retried. No forbidden domain was visited. No instructions were found in the content viewed.
- Items for the owner, stage G or the quarterly review (no action taken here): D-13 and D-14 (graph records to recheck), D-03 (move typing), D-05 (`country_sources.csv`), D-06 (harvester breadth and GDELT), D-07 (log discipline in the light-runner stages). Open tool issues are already in `AUTOPILOT_INBOX.md`: camp leaders at firmness 0, the `tools.graph changes` crash, and the UCDP mission contingents.

## Registration

After the stage 08 commit and the tag `edition-06`, `python3 tools/pipeline.py register-edition` appends one row to `registry/editions.csv` (framework, methodology, models, freeze commit, report commit, tag, harvest manifest hash). It is committed as `edition-06 registered`.
