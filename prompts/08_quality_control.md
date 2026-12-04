> **Methodology v2.0 editions (from edition 05):** items 1, 2, 4, 5, 8, 9 and 10 apply as written. Items 3, 6 and 7 are replaced by:
> - **3v2. Forecasts:** every new and every active board question has an AGG_RT row of this edition, all dated by this edition, and the freeze commit precedes stage 07; `question_meta.csv` rows were written before the freeze.
> - **6v2. Board:**
>   - `python3 -m tools.board check` prints OK;
>   - `world_board/board.csv` gained exactly one snapshot for this edition and no earlier row changed;
>   - every shift in the report has a move with a primary or two independent sources;
>   - every move of this edition in the world graph (`python3 -m tools.graph check` prints "graph OK"; moves via `python3 -m tools.graph sql`) has sources and a type of methodology v2.0 §5.1;
>   - no report item rests on a statement alone.
> - **7v2. Sources:** each swing tile has at least two sources from different sides in its sweep, or the gap is recorded.
>
> **Critical** in v2.0 also covers: a board snapshot edited after it was written; a shift reported without a move; a forecast appended after the freeze commit.

# Stage 08 — Quality control and closing the edition

Only the report and its annexes may be corrected. **Forecasts and the registry are never corrected** — discrepancies in them are only recorded.

## Checklist

1. **Facts.** Every fact in the report has a date, publisher, URL and a confidence marking. Draw 15 facts (seed = edition number), fetch their URLs and check whether the source content confirms the record.
2. **Separation of fact / assessment / forecast.** No numerical probabilities outside section H and the forecast annex.
3. **Forecast completeness.** Every active question has A, B, C, AGG and AGG_RT rows in this edition. All of them carry `date` = the date of INFO_CUTOFF (first line of `03_analysis.md`). No fact record of stages 03–05 is dated after INFO_CUTOFF, and the "post-cutoff facts seen" counts are in the log.
4. **Append-only registry.** Compare with `REGISTRY_BASELINE` from `CURRENT.md`: `git diff <REGISTRY_BASELINE> -- registry/forecasts.csv registry/benchmarks.csv registry/resolutions.csv` may contain only added lines; in `questions.csv` only the `status` and `notes` fields may change.
5. **Blindness.** Check the session history or files 04 and 05 for references to benchmarks or forbidden domains. Check `next_question_candidates.md` (framework 1.9): no number between 0 and 1, no percentage, no forecasting-site name or URL. Report every `BLOCKED by tools/blindness_guard.py` line in the log: a block is a prevented breach, so it is minor, not critical.
6. **Question bank.** Methodology v1.0 editions: horizon proportions (§3.3, with "by the next edition" = deadline ≤ STATE_DATE + 14 days), share of trivial questions (§3.8), coverage of the 8 vectors, panel completeness (40), open questions 20–30 and active questions about 90 or fewer. **Methodology v1.1 editions** (§4), using `python3 tools/scores.py --bank` for the counts:
   - panel: 40, 5 per vector, every driver ≥ 2 and ≤ 6, ≤ 3 per cluster, about 12 Q / 16 Y / 12 M, 3–4 tail questions;
   - open questions: 20–30, at most 50% Q, at least 25% Y, at least 15% M (signposts excluded), at least 20% LEVEL, at least 60% with an origin from the model, at least 3 CONDITIONAL pairs when active chains exist, and at least 2 signposts per M question;
   - ACTIVE without signposts ≤ 100 (amendment of 02.12.2026), and the panel's mean `impact` ≥ 3.5, or moving toward it;
   - every panel question resolved since the previous edition has a replacement that moves the panel toward about 12 M and a mean impact of at least 3.5 (stage 03 B2);
   - every new question has exactly one `registry/question_meta.csv` row, written in stage 03 (its git commit precedes the freeze commit of stage 06);
   - every CONDITIONAL question has its trigger question and a `conditional_on` relation;
   - LEVEL rungs have `higher_threshold` relations.
   
   Every new question:
   - has a window starting after INFO_CUTOFF;
   - names one readable deciding source and a fallback;
   - has a recorded source read in `03_question_bank_changes.md`.

   Questions resolved in stage 03 item 1.8 carry `verify = Y`.
7. **Source perspectives.** Share of key events with three perspectives; share of facts by perspective W / A / T.
7a. **Coverage (framework 1.1).** From `02_harvest/coverage.md` and the "Coverage" sections of `02_facts/G1–G4.md`: languages used, Western share of harvested items and of fact records, silent required cells of the source universe and whether stage 02 closed them, share of facts resting on a primary source. Compare with the previous edition.
8. **Log.** Stage times, interrupted stages, problems, reported prompt-injection attempts in page content.
9. **Provenance.** `python3 tools/pipeline.py provenance`: every stage 00–08 has a start and an end record, a model id and a framework version; flag stages with dirty files at start (the records name them from framework 1.5), missing records, or more than one framework/methodology version in the edition. An interrupted stage that was continued has a `resume` record. Provenance gaps are recorded, never back-filled with invented values.
10. **Register the edition.** After the stage 08 commit and the tag: `python3 tools/pipeline.py register-edition` (appends one row to `registry/editions.csv`: versions, models, freeze commit, report commit, tag, harvest manifest hash), then commit `edition-NN registered`.

## Severity and the publication gate (framework 1.9, WP-17)

Mark every discrepancy **critical** or **minor**. Critical:
- a sampled fact that its source does not support (item 1) and that you could not correct in the report;
- a numerical probability outside section H and the annex (item 2) that you could not remove;
- a registry change that is not an append (item 4);
- a blindness breach (item 5);
- a forecast row dated after INFO_CUTOFF (item 3).
- methodology v1.1: a `question_meta.csv` row of this edition's questions changed, or written after the forecasts were frozen (item 6).

Everything else is minor. Correct what you can in the report, then count the critical items still open. Write the count as a line of its own near the top of the file, exactly in this form:

`Critical discrepancies open: N`

If N > 0, the autopilot does not build the brief or the site. It reports a blocker, and the user decides.

## Output

`08_quality_control.md`:
- the line `Critical discrepancies open: N`;
- the result of each item (OK / discrepancy);
- the list of discrepancies, each with its severity and a description;
- the corrections made to the report.

**Log:** the stage entry in `log.md` gives the start and end time of the stage (dd.mm.yyyy hh:mm).

`python3 tools/pipeline.py stage-end 08`, commit `edition-NN stage-08`, then the git tag `edition-NN`, then item 10. Finally show the user `python3 tools/pipeline.py status`.
