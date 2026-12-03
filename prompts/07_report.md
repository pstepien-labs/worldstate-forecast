> **Methodology v2.0 editions (from edition 05):** follow `prompts/07_report_v2.md` instead of this file.

# Stage 07 — Edition report

**Input:** all files of the current edition, the previous report, `01_scores.md`.

## Outputs

1. **`07_report.md`** — report following the structure in the methodology (v1.0 §11; v1.1 §12). From methodology v1.1:
   - **Section B** ends with the table of active chains: chain, last move, expected next move, linked questions (from `03W_world_model.md`).
   - **Section G** is written from the power-ledger changes since the previous edition: actor, factor, old → new value, source, trend.
   - **Section J** gains "J.6 Driver coverage": questions per driver (active and panel), the panel's mean `impact`, ledger cells marked NO DATA, and the unmatched share and source balance by power from `02_harvest/coverage.md`.
   - **Section 0** adds, labelled "methodology v1.1, indicative below 30", one line each: scores by driver (best and worst), importance-weighted Brier, and actor-model scores, with the v1.0 and v1.1 cohorts kept apart.
   - **Provenance line** directly under the title (from framework 1.1): `Framework <VERSION> · methodology <METHODOLOGY> · commit <short hash at stage 07 start> · models: <from provenance.md> · harvest: <items in window>, <languages>, <countries>, Western share <x>% (02_harvest/manifest.json)`. Run `python3 tools/pipeline.py provenance` first. The same values go into section J.5 (process quality).
   - Section **0 (Accuracy scores)**, from edition 02: the key numbers from `01_scores.md` — number of resolved questions, Brier and BSS for AGG_RT vs status quo, best and worst lens (marked "indicative" below 30 questions), directional bias. From framework 1.5 also give, labelled "diagnostic, not the official measure", one line each from the diagnostics section:
     - BSS vs the other reference baselines, and the YES rate by `p_status_quo` value;
     - lens diversity: correlation and median spread of A, B and C;
     - forecasts left out because the question had already resolved.
   - Section **H**:
     - scenarios in three horizons with probabilities, triggers and dated signals;
     - full list of AGG_RT forecasts grouped by vector: ID, question, deadline, AGG_RT, lens spread (min–max), change vs the previous edition.
   - **Do not put crowd or market forecasts in the main report.**
   - Section **K** in the format K.1–K.7, ready to paste into a national report.
2. **`07_annex_benchmarks.md`** — comparison with the crowd and discrepancies (from `06_benchmarks.md`). This file is forbidden to stages 03–05 in all future editions.
3. **`07_state_block.md`** — block L in a one-line-per-indicator format. Extension relative to edition 00: `active_questions=… | resolved_total=… | Brier_AGG_RT=… | BSS_vs_SQ=…`. From framework 1.1 add a last line `framework=<VERSION> | methodology=<METHODOLOGY> | edition_commit=<hash>`. Where a value comes from a harvested primary dataset, give that dataset as the source.
4. **`07_report.pdf`** — if `pandoc` or another converter is available; otherwise Markdown only, with a note in `log.md`.

## Editorial rules

- Outlets in `sources/harvest/no_republish.txt`: paraphrase only ("according to state agency X"), no quotations, no headlines; the report is published.

- Carry facts over from the previous edition only if stage 02 confirmed them; mark them "confirmed unchanged, dd.mm.yyyy". List removed facts in section J with the reason.
- Section J.3 (missing perspectives): copy the "Incomplete key events" tables of G1–G4 (`02_facts/`, Coverage section); add events only, never drop one.
- All rules of CLAUDE.md item 3: distinction between fact / assessment / forecast, publisher and date with every fact, two interpretations for disputes, numbers instead of adjectives.
- Verbal text about probabilities — according to the scale in methodology §10.
- Length: main text 15–25 A4 pages; the forecast list as an annex.
- No padding or repetition. Section titles exactly as in the methodology, so that editions are comparable.

**Log:** the stage entry in `log.md` gives the start and end time of the stage (dd.mm.yyyy hh:mm).

Commit: `edition-NN stage-07`.
