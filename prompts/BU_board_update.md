# Stage BU — Board update (methodology v2.0 §3.4–§4)

Computes this edition's board from the world graph (the facts) and the board's rules, and explains what shifted. **No probabilities.**

## Tasks

1. `python3 -m tools.board check` must print "rule tables OK · graph OK", and `python3 -m tools.graph pending` must list no claims of this edition (promote them first: `python3 -m tools.graph promote`). If the check names a problem, list it as a gap; never edit `world_graph/` or a rule table.
2. `python3 -m tools.board build --edition <NR>`, then `python3 -m tools.board maps --edition <NR>`. Snapshots are append-only: never edit `world_board/board.csv`.
3. **Shifts.** From `world_board/board_latest.json`, every tile with a non-empty `change`: the old and new patron or firmness, and the move or moves that caused it (the moves of the window, from the edition's sweep and the daily refresh: `python3 -m tools.graph index`, then `python3 -m tools.graph sql "SELECT id, date, actor, targets, type, effect FROM moves WHERE date > '<PERIOD_FROM>' AND date <= '<STATE_DATE>' ORDER BY date"`), with their sources. `python3 -m tools.graph responses <MOVE>` shows when a move answered another. A change with no move behind it (e.g. structural data refreshed by stage BB) is labelled "structural update", not a shift.
4. **Swing board.** The tiles with firmness 0–1 or a challenger. For the 10 most likely to move next, give one line each: which player is gaining, through which lever, and which move would decide it.
5. **Scoreboard.** Three views, compared with the previous edition when there is one:
   - security camps: military weight and number of tiles;
   - economic camps (alignment): GDP reach and number of tiles;
   - leverage (goods trade only: finance, services and technology control are not measured yet): for each holder, the number of tiles where it holds the biggest leverage and where it is second or third, and its GDP reach. One map per holder (CHN, USA, EU, RUS), for the report, not the main page.
   
   Keep alignment and leverage apart in the text: a tile can be in one economic camp while another player could hurt it most (e.g. Australia).
6. **Plausibility check.** List every tile whose computed camp looks wrong against well-established fact, with the reason (e.g. "a treaty membership missing from the graph", or "the lead rule of an instrument"; `python3 -m tools.graph tile <ISO3>` shows the facts). This is the input for the next stage BB or the quarterly review. **Never change the result by hand.**

## Output

`<DIRECTORY>/BU_board.md`:
- the board in one paragraph: the biggest shift and what it means for the balance;
- scoreboard;
- shifts;
- swing board;
- plausibility list;
- data gaps (e.g. the economic dimension empty without the trade data).

Also the maps in `world_board/maps/`.

**Provenance:** `python3 tools/pipeline.py stage-start BU --model "<your model id>"` … `stage-end BU`. **Log:** start and end time in `log.md`. **Commit:** `edition-NN stage-BU`.
