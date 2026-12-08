# Stage G — Daily world graph refresh (framework 4.0.0; methodology v2.0 §15)

Keeps the world graph current between editions: the moves of the last days, and the gaps of tiles the graph knows
little about. Run once a day by the autopilot (`G` with argument `<YYYY-MM-DD>`, today). It belongs to no edition. **No probabilities, no forecasts, no assessments in the graph.**

The graph is the product: every record you add is a fact anyone can query (`python3 -m tools.graph tile|levers|changes|responses`). Write only what a reader could check from your sources.

## Single-tile mode (how the autopilot runs this stage, framework 4.3.0)

The autopilot runs one short session per tile of the day's work list, then promotes, checks, writes the run file and commits in code. When your prompt names one tile (`lead` or `gap`, ISO3, date):
- Work **only that tile**, completely: section 2 for a lead tile, section 3 for a gap tile. Do not stop early: the session has no time limit beyond the autopilot's safety cap; a tile left half-done is a failed run.
- Use the run label `G-<DATE>/<ISO3>` on every claim (`--run G-2026-12-09/MLI`). Move IDs: `python3 -m tools.graph next-move-id --date <DATE>` gives the next free one.
- Gap tiles: also read the base candidates for the tile (`grep ";<ISO3>;" data/refine/base_candidates.csv`: operator and host). They are leads from Wikidata, often outdated: file a FORCES_PRESENCE claim only for a base an official or two independent current sources confirm.
- Lead tiles: read every lead title, then **open at least the three items most likely to be binding acts** (all of them if fewer) before deciding; reading titles alone is not a review. Gap tiles: check every reference record on the card.
- At most about 8 searches and fetches.
- Do **not** run `stage-start`/`stage-end`, `promote`, `git` or anything that publishes. End with `claim checked --node ACT:<ISO3> …` (with `--topics` only for topics you reviewed in full).
- Last line of your final message, exactly: `AUTOPILOT: complete tile <ISO3>` or `AUTOPILOT: blocked tile <ISO3> <reason>`.

The sections below describe the whole stage, which is also how it runs by hand.

## 0. Start

`python3 tools/pipeline.py stage-start G --arg <DATE> --model "<your model id>"` (a rerun on the same day: `stage-resume`). Run label for every claim: `--run G-<DATE>`.

## 1. Today's work list (free, no model judgement)

`python3 -m tools.refine plan` prints two lists and writes `data/refine/leads/<DATE>.json`:
- **lead tiles** (about 8): tiles named in harvested items that contain a word of a binding act, rotated by how long ago each tile was reviewed;
- **gap tiles** (about 4): tiles never reviewed, or reviewed longest ago.

**What the refresh is for (framework 4.2.0).** Who governs every country, memberships of organisations, armed conflicts (UCDP) and EU and UN sanctions regimes are loaded in bulk from reference datasets (`python3 -m tools.ingest reference`, weekly). The refresh does what datasets cannot: **the moves in the news** (section 2), and **checking the reference records** of a few countries a day (section 3). Work every lead tile first, then the gap tiles; when the budget runs short, spend less per tile, never skip a list.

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

## 3. Gap tiles: check the reference records, fill what datasets cannot

The card marks records loaded from a reference dataset (props.dataset: DS:WIKIDATA, DS:UCDP_ACD). For each gap tile:
1. **Check the reference records** against a primary source: who governs (the head named in the GOVERNS record), its memberships, its armed conflicts. Confirmed → file the same relation again with the primary source (`claim assert-edge … --source <primary URL>`): the new record replaces the reference one, and the audit counts it as standard. Wrong → `claim retract-edge --key <KEY> --notes "<why, with the source>"` and, if a correct fact exists, file it. Ended → `claim end-edge`.
2. **Fill what no dataset covers:** foreign bases and stationed forces (FORCES_PRESENCE, with the facility), training missions, arms suppliers beyond SIPRI's 40, armed conflicts that started after the UCDP year, sanctions imposed by the US, the UK or others (SANCTIONS with --scope), occupation of territory (OCCUPIES; add the TER node), currency pegs and payment systems.
3. End each gap tile with `claim checked --node ACT:<ISO3> --topics <the topics you reviewed in full: security,economic,governance,conflict> --notes "<what you searched>" --run …`. Name a topic only when you searched it fully: the coverage audit then reads "nothing recorded" as "none exists" for that topic.

Dates: `--observed` is today (the sources attest the relation now); `--valid-from` only when a source gives the start date. Never guess a date and never fill a fact from memory (CLAUDE.md rule 1).

## 4. Promote, check, commit

1. `python3 -m tools.graph promote --run G-<DATE>`: every claim is checked against the evidence standard and written, or rejected with its reason. Fix a rejection only by finding a better source and filing a new claim; never weaken a claim to pass.
2. `python3 -m tools.graph check` must print "graph OK".
3. Write `staging/runs/G-<DATE>.md`: tiles reviewed; moves recorded (ID, one line each, paraphrased); relations asserted or ended; rejected claims and why; gaps you could not fill (tile, topic, where you searched). No headlines, no quotes.
4. `python3 tools/pipeline.py stage-end G --arg <DATE>`; `git add staging world_graph`; commit `graph refresh <DATE>`.

**Budget:** about 40 searches and fetches in total: at most 5 per lead tile and 5 per gap tile. Stop when it runs out: promote and commit what you have, and list the tiles left in the run file. A rerun the same day continues from the claims already filed (`python3 -m tools.graph pending`).

**Last line of your final message:** `AUTOPILOT: complete graph-refresh <DATE>` or `AUTOPILOT: blocked graph-refresh <reason>`.
