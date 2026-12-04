# Stage MS — Moves sweep (methodology v2.0 §5, §6)

Collects the **moves** of the window `PERIOD_FROM`–`STATE_DATE` (`editions/CURRENT.md`) for one sweep group. Parameter: `G1`–`G5` (`world_board/countries.csv`, column `sweep_group`). **Only moves count.** Statements, threats, plans, MoUs and summit language are signals. Signals may be listed in the output file, never in `moves.csv`. **No probabilities.**

## Inputs, in this order

1. `python3 -m tools.board status`, then the previous edition's board (`world_board/board_latest.json`): the swing board of your group (firmness 0–1, a challenger, or a move in the last three editions) comes first.
2. Harvest leads: `<DIRECTORY>/02_harvest/` (digests, `indicators.md`) and `python3 -m tools.harvester search "<country>" --from <PERIOD_FROM> --to <STATE_DATE>`. A lead is never evidence on its own.
3. For each tile, 2–3 sources from different sides (`sources/source_map.md`): the actor's own state or official source, an independent or exile source, and a foreign source. Primary documents first: an official gazette, a ministry, customs, a treaty registry, a company filing.
4. Web search and fetch, to verify.

## Tasks

1. **Swing tiles of your group: every one.** Look for moves of every type in methodology §5.1:
   - treaty or pact;
   - presence: a base, troops, trainers or contractors;
   - arms contracts and deliveries;
   - force used, or territorial control changing;
   - regime change;
   - trade measures, supply deals, concessions, finance;
   - a trade bloc joined or left.
2. **Locked tiles (firmness 3): decisive moves only.** That means a treaty ended, a base closed, a coup, or a customs union left. Spend at most one search per tile, through official lists or news of the window.
3. **For every move found, append a row to `world_board/moves.csv`** (append-only), with this header:
   `id;edition;date;actor;tile;type;dimension;channel;size;status;decisive;effect;sources;notes`
   - `id`: `MV-<edition>-<group>-NN`;
   - `tile`: exactly one ISO3 code from `world_board/countries.csv`. A move covering several tiles (e.g. a bloc agreement) gets one row per tile; a move of an actor towards itself is not a move. `python3 -m tools.board check` enforces this;
   - `type`: one of the §5.1 types;
   - `dimension`: security, economic or both;
   - `channel`: for economic moves, energy, materials, technology, food, market or finance;
   - `status`: signed, in force or executed;
   - `decisive`: Y only for the decisive moves of §3.5;
   - `effect`: the tie it changes, e.g. "RUS bases on MLI: added" or "CHN share of KEN finance: up";
   - `sources`: primary or two independent sources, `|`-separated URLs.
4. **Keep the structural ties current.** When a move adds or ends a tie that `world_board/curated/security_ties.csv` records (treaty, bases, trainers, exercises), or that `economic_ties.csv` records (customs union, currency, sanctions, FTA, payments, bloc), append the new row with `verified = Y`, its source and the move ID in `notes`. For an ended tie, append a row with `value = 0` and the move ID; the build counts the latest row. Never delete rows.
5. **Disputed moves:** give both versions, one line each, with sources from both sides. Record the move only if its execution is confirmed by both sides or by an independent source.

## Output

- `world_board/moves.csv` and `world_board/curated/security_ties.csv`, appended.
- `<DIRECTORY>/MS_moves_<GROUP>.md`:
  - moves by tile (date, actor, type, effect, sources);
  - signals not counted (one line each);
  - swing tiles with no move found, with the places searched;
  - gaps.

**Budget:** 40–70 searches and fetches per group; swing tiles first. **Checkpoint:** append after every 5 tiles. When the budget runs out, save, write "MS <group> incomplete: missing …" to `log.md` and stop.

**Provenance:** `python3 tools/pipeline.py stage-start MS --arg <GROUP> --model "<your model id>"` … `stage-end MS --arg <GROUP>`. **Log:** start and end time in `log.md`. **Commit:** `edition-NN stage-MS-<GROUP>`.
