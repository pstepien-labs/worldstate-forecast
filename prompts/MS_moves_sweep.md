# Stage MS — Moves sweep (methodology v2.0 §5, §6)

Collects the **moves** of the window `PERIOD_FROM`–`STATE_DATE` (`editions/CURRENT.md`) for one sweep group. Parameter: `G1`–`G5` (`world_board/countries.csv`, column `sweep_group`). **Only moves count.** Statements, threats, plans, MoUs and summit language are signals. Signals may be listed in the output file; they are never recorded as moves. **No probabilities.**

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
3. **Record every move in the world graph** (methodology §15; `world_board/moves.csv` is frozen since 04.12.2026):
   `python3 -m tools.graph record-move --id MV-<NN>-<GROUP>-<SEQ> --edition <NN> --date <YYYY-MM-DD> --actor <ISO3> --targets <ISO3>[,<ISO3>…] --type <§5.1 type> --dimension security|economic|both [--channel energy|materials|technology|food|market|finance] --status signed|in force|executed [--decisive] --effect "<the tie it changes>" --source <URL> [--source <URL2>] [--publisher … --perspective W|A|T --rating …]`
   - `--date`: the date the act happened (signature, entry into force, delivery, deployment), not the report date;
   - `--targets`: the tiles acted on, ISO3 codes. A bloc agreement names every member tile in one move. An actor never targets itself; a statement with no target is a signal, not a move;
   - `--decisive` only for the decisive moves of §3.5;
   - `--effect`: e.g. "RUS bases on MLI: added" or "CHN share of KEN finance: up";
   - sources: a primary source or two independent sources from different sides.
   The tool refuses a duplicate ID, a target that is not a state tile, a self-move or a move without an http source.
4. **Keep the structural ties current — through the move.** When a move adds or ends a tie (security: `DEFENCE_TREATY`, `FORCES_PRESENCE`, `TRAINING_MISSION`, `JOINT_EXERCISE`, `ARMS_SUPPLY`, `DESIGNATED_PARTNER`; economic: `CUSTOMS_UNION`, `CURRENCY_ANCHOR`, `SANCTIONS_ALIGNMENT`, `FREE_TRADE`, `PAYMENT_SYSTEM`, `BLOC_MEMBERSHIP`), record the move first, then write the edge with `--by <the move ID>`:
   - new tie: `python3 -m tools.graph assert-edge --type <TYPE> --from <PLAYER> --to <TILE> --valid-from <date it took effect> --source <URL> --by MV-…`;
   - ended tie: find its key with `python3 -m tools.graph ties --tile <TILE>`, then `end-edge --key <KEY> --valid-to <date it ended> --source <URL> --by MV-…`.
   A signed but not yet ratified treaty is a move (`--status signed`) but not yet an edge; the edge is written when it enters into force. The tool refuses an edge whose `--by` names a move that is not recorded.
5. **Disputed moves:** give both versions, one line each, with sources from both sides. Record the move only if its execution is confirmed by both sides or by an independent source.

## Output

- Moves and edges in the world graph (`world_graph/`, written only through `python3 -m tools.graph`); at the end `python3 -m tools.graph check` prints "graph OK".
- `<DIRECTORY>/MS_moves_<GROUP>.md`:
  - moves by tile (ID, date, actor, type, effect, sources, and the edge keys written);
  - signals not counted (one line each);
  - swing tiles with no move found, with the places searched;
  - gaps.

**Budget:** 40–70 searches and fetches per group; swing tiles first. **Checkpoint:** every CLI call is saved at once. When the budget runs out, write "MS <group> incomplete: missing …" to `log.md` and stop.

**Provenance:** `python3 tools/pipeline.py stage-start MS --arg <GROUP> --model "<your model id>"` … `stage-end MS --arg <GROUP>`. **Log:** start and end time in `log.md`. **Commit:** `edition-NN stage-MS-<GROUP>`.
