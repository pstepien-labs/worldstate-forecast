# Stage G — Daily world graph refresh (framework 4.0.0; methodology v2.0 §15)

Keeps the world graph current between editions: the moves of the last days, and the gaps of tiles the graph knows
little about. Run once a day by the autopilot (`G` with argument `<YYYY-MM-DD>`, today). It belongs to no edition. **No probabilities, no forecasts, no assessments in the graph.**

The graph is the product: every record you add is a fact anyone can query (`python3 -m tools.graph tile|levers|changes|responses`). Write only what a reader could check from your sources.

## 0. Start

`python3 tools/pipeline.py stage-start G --arg <DATE> --model "<your model id>"` (a rerun on the same day: `stage-resume`). Run label for every claim: `--run G-<DATE>`.

## 1. Today's work list (free, no model judgement)

`python3 -m tools.refine plan` prints two lists and writes `data/refine/leads/<DATE>.json`:
- **lead tiles** (about 8): tiles named in harvested items that contain a word of a binding act, rotated by how long ago each tile was reviewed;
- **gap tiles** (about 4): tiles never reviewed, or reviewed longest ago.

**Order of work: gap tiles first (section 3), then lead tiles (section 2).** Gap tiles fill the foundation every query rests on; a run that skips them has not done its job. Work every tile of both lists; when the budget runs short, spend less per lead tile, never skip the gap tiles.

For each tile, `python3 -m tools.refine card <ISO3> --date <DATE>` shows what the graph holds (relations by family, measures, recent moves), the topics with nothing recorded, and its lead items. Lead items are harvested headlines: **leads, never evidence**, never quoted, never published.

## 2. Lead tiles: moves

For each lead tile, read its lead items and decide which point at a **binding or physical act** (CLAUDE.md rule 3.19, methodology §5.1): in force, executed, delivered, deployed, enacted. Statements, threats, plans, MoUs, talks and summit language are not moves: skip them. Then for each candidate act:

1. **Verify** it: open the item's URL, then find a primary source (an official gazette, ministry, armed forces, treaty depositary, company filing) or a second independent source from another side. A source from `sources/harvest/no_republish.txt` is a lead only; the graph refuses it as a source.
2. **Check that it is new:** `python3 -m tools.graph tile <ISO3>` lists recent moves; `python3 -m tools.graph changes --since <DATE-7>` lists what was recorded lately. Never record the same act twice.
3. **File the move:** `python3 -m tools.graph claim record-move --id MV-<YYYYMMDD>-<NN> --date <date of the act> --actor <ISO3 or node> --targets <ISO3>[,…] --type <§5.1 type> --dimension security|economic|both [--channel …] --status signed|in force|executed [--decisive] [--responds-to MV-…] [--instrument INS:…] --effect "<what changed, in plain words>" --source <URL> [--source <URL2>] --item <harvest id> --run G-<DATE>`
   - IDs: today's date and a running number (`MV-20261205-01`, `-02`, …).
   - `--responds-to`: when the act answers an earlier recorded move by the target (an action and its reaction, possibly in another dimension or place). Check `python3 -m tools.graph levers <A> <B>` for the moves between the two. Leave it out when the link is not stated or evident from the sources.
   - **Sources: copy each URL whole, exactly as the page's address** (never shorten or cut it). `promote` opens every link and rejects a claim with a dead one (HTTP 404, 410, no such domain).
   - Targets may be states, territories (TER:…) or non-state actors (ACT:…). A missing actor or territory is added first: `claim add-node --id ACT:<CODE> --kind actor:armed_group|company|government --name "…" --state <ISO3> --alias "…" --source <URL> --run …`.
4. **File the relations the move changed**, naming the move with `--by MV-…`:
   - new: `claim assert-edge --type <TYPE> --from <A> --to <B> --observed <DATE> [--valid-from <date it took effect>] --source <URL> --by MV-… --run …`;
   - ended: find its key (`python3 -m tools.graph tile <ISO3>`), then `claim end-edge --key <KEY> --valid-to <date it ended> --source <URL> --by MV-… --run …`.
   Relation types (`python3 -m tools.graph types`): MEMBER_OF (a state joins a treaty, union, bloc, sanctions regime; `--role member|aligned|designated|observer|suspended`), FORCES_PRESENCE, TRAINING_MISSION, JOINT_EXERCISE, PROXY_SUPPORT, CURRENCY_ANCHOR, GOVERNS, CONTROLS (`--extent full|partial`), OWNS (`--share`), OPERATES, ARMED_CONFLICT (`--intensity war|clashes|strikes`), OCCUPIES, SANCTIONS (`--scope full|sectoral|financial|export_controls|arms_embargo|trade_embargo|individuals`), DIPLOMATIC_BREAK. A treaty that is signed but not in force is a move, not yet a MEMBER_OF.

If a tile has no act after reading its leads: `claim checked --node ACT:<ISO3> --notes "no binding act in <n> leads read; looked closer at: <topics>" --run …`. Mark a tile `checked` only after reading every lead title on its card and opening the ones that could be acts; "leads scanned" is not a review.

## 3. Gap tiles: the facts every tile should have

For each gap tile, fill the topics the card lists as empty, from official or reference sources, in this order:
1. **government**: who holds power. `claim add-node --id ACT:GOV_<ISO3> --kind actor:government --name "Government of <state> (<head of government or state>)" --state <ISO3> --source <URL>`, then `claim assert-edge --type GOVERNS --from ACT:GOV_<ISO3> --to <ISO3> --observed <DATE> [--valid-from <date it took office>] --source <URL>`. When power changes, the old GOVERNS is ended and a new government node is added.
2. **alliances and economic blocs**: MEMBER_OF the defence treaties, customs unions, free-trade agreements, blocs, currency arrangements and sanctions regimes the tile belongs to. Prefer one official member list that covers many tiles at once, and record every member of it while you have it open.
3. **conflict and sanctions**: active armed conflicts, occupations, territory held by armed groups (CONTROLS), sanctions in force against or by the tile.
4. **foreign forces**: bases, stationed forces, training missions of other states on the tile.
Topics with nothing to record stay empty: an empty topic is not a gap for a state at peace. End each gap tile with `claim checked --node ACT:<ISO3> --topics <the topics you reviewed in full: security,economic,governance,conflict> --notes "<what you searched>" --run …`. Name a topic only when you searched it fully: the coverage audit then reads "nothing recorded" as "none exists" for that topic.

Dates: `--observed` is today (the sources attest the relation now); `--valid-from` only when a source gives the start date. Never guess a date and never fill a fact from memory (CLAUDE.md rule 1).

## 4. Promote, check, commit

1. `python3 -m tools.graph promote --run G-<DATE>`: every claim is checked against the evidence standard and written, or rejected with its reason. Fix a rejection only by finding a better source and filing a new claim; never weaken a claim to pass.
2. `python3 -m tools.graph check` must print "graph OK".
3. Write `staging/runs/G-<DATE>.md`: tiles reviewed; moves recorded (ID, one line each, paraphrased); relations asserted or ended; rejected claims and why; gaps you could not fill (tile, topic, where you searched). No headlines, no quotes.
4. `python3 tools/pipeline.py stage-end G --arg <DATE>`; `git add staging world_graph`; commit `graph refresh <DATE>`.

**Budget:** about 40 searches and fetches in total: at most 5 per lead tile and 5 per gap tile. Stop when it runs out: promote and commit what you have, and list the tiles left in the run file. A rerun the same day continues from the claims already filed (`python3 -m tools.graph pending`).

**Last line of your final message:** `AUTOPILOT: complete graph-refresh <DATE>` or `AUTOPILOT: blocked graph-refresh <reason>`.
