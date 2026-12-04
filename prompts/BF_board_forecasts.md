# Stage BF — Board forecasts (methodology v2.0 §7)

One forecasting session gives the official forecasts of this edition: new questions about the board, and updates of the active board questions. Recorded as run `AGG_RT` (methodology v2.0 §14).

**Blindness (CLAUDE.md rule 3.8 applies as for stage 04):** no benchmarks, no prediction markets, no forecasting sites, no `06_*` or `07_annex_benchmarks.md` files, no `registry/benchmarks.csv`. Read earlier forecasts only through `python3 tools/pipeline.py lens-rows AGG_RT`.

## Inputs

- `<DIRECTORY>/BU_board.md`, `world_board/board_latest.json`, the moves of the window from the world graph (`python3 -m tools.graph index`, then `python3 -m tools.graph sql "SELECT id, date, actor, targets, type, effect, responds_to FROM moves WHERE date > '<PERIOD_FROM>' AND date <= '<STATE_DATE>'"`), and the facts of a tile and of a pair (`python3 -m tools.graph tile <ISO3>`, `python3 -m tools.graph levers <A> <B>`: the levers a player holds over another, for questions about responses);
- `registry/questions.csv` and `registry/question_meta.csv`: active questions with `form` starting with `BOARD`, and the open ones under v1.x (v1.x questions are not re-forecast);
- the base rate of shifts: until the board has three or more editions, use the change rates you can document for the tile's firmness level, or the persistence baseline.

## Tasks

1. **5–10 new questions**, only about the board (methodology §7):
   - a tile changing direct patron on a dimension;
   - a tile's firmness rising or falling to a level;
   - a camp's share passing a threshold;
   - a specific binding move that would change a tie (a treaty, a base agreement, a supply or debt deal).
   
   Mostly swing tiles, with horizons of 3–18 months. **No question about persons, statements or headlines.** Each question resolves by the published rules on public evidence (methodology §5.2), states its rule in the criterion, and gets a `registry/question_meta.csv` row: `form = BOARD_PATRON`, `BOARD_FIRMNESS`, `BOARD_SHARE` or `BOARD_MOVE`; driver as the closest v1.1 driver; impact 1–5; decision 0–2; origin `BOARD`; `rating = NEW`.
   
   `p_status_quo` is the persistence baseline: 0.10 when YES needs a change, 0.90 when YES is the board staying as it is.

   Link each new question to the graph in `registry/question_subjects.csv` (append-only; framework 4.0): `question_id`, `subjects` (node ids separated by `|`, e.g. `ACT:MLI|ACT:RUS`), `relation` (the relation type the answer turns on, e.g. `MEMBER_OF`, `FORCES_PRESENCE`; `move:<type>` for a move; `board:<view>` for a board result such as `board:security_patron`), `metric` (if any), `dimension`, `recorded` (today), `notes`. `python3 -m tools.graph tile <ISO3>` then lists the question with the tile.
2. **Forecast** every new question and every active board question. For each, give:
   - p (0.01–0.99);
   - the reasoning in 3–5 sentences: the tile's ties and their margin, the recent moves of the players involved, the regional context, the base rate;
   - analytic confidence (low, medium or high);
   - the change from the previous forecast, with its reason.
   
   Write the rows to `<DIRECTORY>/BF_rows.csv` and append them with `python3 tools/pipeline.py append-forecasts <DIRECTORY>/BF_rows.csv --run AGG_RT`.
3. **Freeze.** Commit `edition-NN forecasts frozen` right after appending. The freeze commit is the proof that the forecasts came before any outcome.

## Output

- `<DIRECTORY>/BF_forecasts.md`: the new questions with criteria, and the forecast table with reasoning.
- The registry rows.

**Provenance:** `python3 tools/pipeline.py stage-start BF --model "<your model id>"` … `stage-end BF`. **Log:** start and end time in `log.md`. **Commit:** `edition-NN stage-BF` (after the freeze commit).
