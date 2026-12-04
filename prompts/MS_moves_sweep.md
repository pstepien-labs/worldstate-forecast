# Stage MS — Moves sweep (methodology v2.0 §5, §6, §15; framework 4.0.0)

Closes the edition's window `PERIOD_FROM`–`STATE_DATE` (`editions/CURRENT.md`) for one sweep group. The daily graph refresh (stage G) already records moves as they happen; this sweep covers what it missed, so the board of the edition rests on a complete window. Parameter: `G1`–`G5` (`world_board/countries.csv`, column `sweep_group`). **Only moves count.** Statements, threats, plans, MoUs and summit language are not moves and are not stored. **No probabilities.**

## Inputs, in this order

1. What the graph already has for the window: `python3 -m tools.graph changes --since <PERIOD_FROM>` (moves and relations recorded by the daily refresh), and `python3 -m tools.graph coverage --csv` (when each tile was last reviewed).
2. `python3 -m tools.board status`, then the previous edition's board (`world_board/board_latest.json`): the swing board of your group (firmness 0–1, a challenger, or a move in the last three editions) comes first.
3. Harvest leads: `python3 -m tools.harvester search "<country>" --from <PERIOD_FROM> --to <STATE_DATE>`, and `<DIRECTORY>/02_harvest/`. A lead is never evidence.
4. For each tile, 2–3 sources from different sides (`sources/source_map.md`), primary documents first: an official gazette, a ministry, customs, a treaty registry, a company filing.

## Tasks

1. **Swing tiles of your group: every one** not reviewed by the daily refresh since `PERIOD_FROM`. Look for moves of every type in methodology §5.1: a treaty or pact; presence (a base, troops, trainers or contractors); arms contracts and deliveries; force used, or territorial control changing; regime change; trade measures, supply deals, concessions, finance; a trade bloc joined or left.
2. **Locked tiles (firmness 3): decisive moves only** (a treaty ended, a base closed, a coup, a customs union left). At most one search per tile.
3. **File every new move** (check `python3 -m tools.graph tile <ISO3>` first: never record an act twice):
   `python3 -m tools.graph claim record-move --id MV-<NN>-<GROUP>-<SEQ> --edition <NN> --date <YYYY-MM-DD> --actor <ISO3 or node> --targets <ISO3 or node>[,…] --type <§5.1 type> --dimension security|economic|both [--channel energy|materials|technology|food|market|finance] --status signed|in force|executed [--decisive] [--responds-to MV-…] [--instrument INS:…] --effect "<what changed>" --source <URL> [--source <URL2>] --run MS-<NN>-<GROUP>`
   - `--date`: the date the act happened (signature, entry into force, delivery, deployment), not the report date;
   - `--targets`: the states, territories or non-state actors acted on. A bloc agreement names every member state in one move. An actor never targets itself;
   - `--decisive` only for the decisive moves of §3.5;
   - `--responds-to`: the earlier recorded move this act answers, when the sources state or show it (`python3 -m tools.graph levers <A> <B>` lists the moves between two actors);
   - sources: a primary source or two independent sources from different sides; the graph fills publisher and perspective and refuses `no_republish.txt` outlets.
4. **Keep the relations current — through the move.** When a move adds or ends a relation, file the move first, then the relation with `--by <the move ID>`:
   - new: `claim assert-edge --type <TYPE> --from <A> --to <B> --observed <STATE_DATE or the date checked> [--valid-from <date it took effect>] --source <URL> --by MV-… --run …`;
   - ended: find its key with `python3 -m tools.graph tile <ISO3>`, then `claim end-edge --key <KEY> --valid-to <date it ended> --source <URL> --by MV-… --run …`.
   A treaty signed but not in force is a move (`--status signed`), not yet a `MEMBER_OF`. Relation types: `python3 -m tools.graph types` (memberships, presence, proxy support, governance and control, ownership, armed conflict, occupation, sanctions, diplomatic breaks).
5. **Disputed moves:** give both versions in the output file, one line each, with sources from both sides. File the move only if its execution is confirmed by both sides or by an independent source.
6. A tile with nothing new: `claim checked --node ACT:<ISO3> --notes "no binding act in the window" --run …`.

## End

`python3 -m tools.graph promote --run MS-<NN>-<GROUP>`; `python3 -m tools.graph check` prints "graph OK".

## Output

- Claims and decisions (`staging/claims.jsonl`), the graph records promoted (`world_graph/`).
- `<DIRECTORY>/MS_moves_<GROUP>.md`:
  - moves by tile (ID, date, actor, type, effect, sources, the relation keys written), including the daily-refresh moves of the window for your group, marked as such;
  - statements and plans seen but not counted (one line each);
  - swing tiles with no move found, with the places searched;
  - rejected claims and why; gaps.

**Budget:** 40–70 searches and fetches per group; swing tiles first. **Checkpoint:** every claim is saved when filed. When the budget runs out, promote, write "MS <group> incomplete: missing …" to `log.md` and stop.

**Provenance:** `python3 tools/pipeline.py stage-start MS --arg <GROUP> --model "<your model id>"` … `stage-end MS --arg <GROUP>`. **Log:** start and end time in `log.md`. **Commit:** `edition-NN stage-MS-<GROUP>`.
