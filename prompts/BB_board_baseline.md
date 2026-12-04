# Stage BB — World Board baseline (methodology v2.0 §3, §6, §12)

Runs when the board has no baseline yet, and then once a year. It builds the **structural security and economic alignment ties** of every tile, as edges of the world graph, from sourced facts, and refreshes the structural data. **No probabilities, no forecasts.** Parameter: `G1`–`G5` (sweep group, `world_board/countries.csv`, column `sweep_group`). Run once per group; the groups can run in any order.

Read first: `methodology/methodology_v2.0.md` §1–§3, §14 and §15, and `world_board/weights.csv`.

**Where ties are written: the world graph only** (`world_graph/`, methodology §15). Every tie is an edge from a player to a tile, written with `python3 -m tools.graph` — never by editing a file. The old tables in `world_board/legacy/` are frozen since 04.12.2026 and the registry guard refuses changes to them. Strength (GDP, military spending, forces, population) and trade exposure are also in the graph, as dated measures written by `python3 -m tools.board base` and `leverage`; never type them in by hand. Before working on a tile, list what the graph already holds: `python3 -m tools.graph ties --tile <ISO3>` (e.g. SIPRI arms shares for the 40 largest recipients). `python3 -m tools.graph types` lists the edge types.

How to write:
- **New or updated tie:** `python3 -m tools.graph assert-edge --type <EDGE_TYPE> --from <PLAYER> --to <TILE> --valid-from <YYYY-MM-DD> --source <URL> [--publisher P --perspective W|A|T --rating A1] [--instrument NATO] [--share 0.44 --period 2021-2025] --by BB-<NN>-<GROUP>`. `--valid-from` is **the date the tie started in reality** (entry into force, accession, deployment, first delivery), not today. If only the year is known, use YYYY-01-01 and say so in `--notes`. Asserting an existing key again replaces its values (e.g. a new arms share).
- **A tie that ended in reality** (treaty left, base closed): `end-edge --key <KEY> --valid-to <YYYY-MM-DD> --source <URL> --by BB-<NN>-<GROUP>`.
- **A record that was wrong** (never true): `retract --key <KEY> --notes "<why>" --by BB-<NN>-<GROUP>`.
- **A new treaty or bloc** that the graph does not know: `add-node --id INS:<CODE> --kind instrument:<defence_treaty|partnership|customs_union|fta|currency_union|bloc|sanctions_regime|payment_system> --name "..." --lead <ISO3> --by BB-<NN>-<GROUP>`, then name it with `--instrument <CODE>` on each edge. A non-state force: `add-node --id ACT:<CODE> --kind actor:armed_group …`.
- The tool refuses a record with no http source, an unknown actor, a tie of an actor to itself, a date not in YYYY-MM-DD, or an arms share outside (0, 1]. A refusal means the fact is not written; fix the input, never the tool.

## Tasks, for every tile of your group

1. **Treaties** (`DEFENCE_TREATY`). Mutual defence treaties in force: NATO (members: nato.int), CSTO (members and any suspension), the Union State of Russia and Belarus, and bilateral treaties with a defence clause. Examples: US–Japan, US–South Korea, US–Philippines, ANZUS, Russia–DPRK (2024), China–DPRK (1961), Türkiye–Azerbaijan (Shusha Declaration), Saudi Arabia–Pakistan (2025). One edge per tile–player pair, with `--instrument`, sourced to the treaty text or the organisation's official member list. For NATO members, `--from USA --instrument NATO` (owner rule, methodology §3.1). Do not add NATO edges from other NATO members.
2. **Formal partnerships without a defence clause** (`DESIGNATED_PARTNER`, `--instrument US_MNNA` for the US list): US Major Non-NATO Ally status (official list, state.gov). Add equivalents only where a binding security agreement is in force.
3. **Bases and stationed troops** (`FORCES_PRESENCE`): a player's military bases or regularly stationed forces on the tile, including a naval-access agreement in use. Non-state forces count as their patron's presence (methodology §2): for example, Russia's Africa Corps or Wagner, or Iran-backed forces. Source: an official statement by either side, or two independent reports. Absence is not recorded.
4. **Trainers, advisers, contractors** (`TRAINING_MISSION`): a foreign military training mission or private military contractors present in the last 12 months.
5. **Joint exercises** (`JOINT_EXERCISE`): bilateral or small-group exercises with a player in the last 12 months.
6. **Arms** (`ARMS_SUPPLY`, `--share` = the supplier's share 0–1, `--period` e.g. 2021-2025): keep the SIPRI edges. For tiles not among the 40 largest recipients, add the main supplier only where a primary or authoritative source gives the share or clearly names the dominant supplier (`--share 0.5` when only "main supplier" is known).
6a. **Economic alignment ties** (graph edges of the economic dimension; methodology v2.0 §3.2 as amended 04.12.2026). These record which economic camp a tile acts with, not who holds leverage over it. EU members are the EU camp by rule and need no edges; for ties to the EU use `--from EU`. For every other tile of your group, record:
   - `CUSTOMS_UNION`: membership of a customs union or single market led by a player, e.g. the Eurasian Economic Union (RUS) or the GCC customs union (SAU). Source: the union's official member list.
   - `CURRENCY_ANCHOR`: a currency pegged to a player's currency or replaced by it, e.g. dollarisation or a USD peg (USA), or a CFA franc or EUR peg (EU). Source: the IMF AREAER classification or the central bank.
   - `SANCTIONS_ALIGNMENT`: the tile joined a player's sanctions regime against a rival, e.g. adopted the EU or US sanctions on Russia. Source: the tile's official gazette, or the EU's list of aligned third countries.
   - `FREE_TRADE`: a free-trade agreement in force with the player. Source: the WTO RTA database, or the player's trade ministry.
   - `PAYMENT_SYSTEM`: the tile uses CIPS (CHN) or SPFS (RUS) as an alternative network, or is cut off from SWIFT. Source: an official participant list or the central bank.
   - `BLOC_MEMBERSHIP`: membership of an economic bloc a player leads, e.g. BRICS or SCO (CHN), from the bloc's official member list.
   
   Prefer one official list that covers many tiles at once.
7. **Power projection** (graph measure `power_projection`, only for the about 15 states with any expeditionary capability): score 0–1 from aircraft carriers, overseas bases and long-range expeditionary capability, each component named and sourced: `python3 -m tools.graph measure --metric power_projection --subject <ISO3> --value <0-1> --period <date checked> --source <URL> [--source <URL2>] --components "carriers: …; overseas bases: …; expeditionary: …" --by BB-<NN>-<GROUP>`. The board counts projection only once at least `min_projection_rows` (5) states have a score. A change in nuclear status is recorded the same way (`--metric nuclear_armed --value 1|0`). `python3 -m tools.graph history --metric power_projection --subject <ISO3>` shows earlier scores.
8. **Attributes** (`world_board/countries.csv`):
   - confirm or clear the `split` flag, with a one-line `split_note` and a source in `notes`;
   - fill `religion`, the majority religion, from an authoritative demographic source (e.g. Pew Research Center).

## Rules

- **Every edge carries** at least one source URL (http…), the real start date and `--by BB-<NN>-<GROUP>`. A fact you could not verify is not written. Record it in the output file as a gap instead. Prefer two sources from different sides (`--perspective`).
- Facts come from the web or primary documents, **never from memory** (CLAUDE.md rule 1). A statement of intent, a memorandum of understanding or a plan is not a tie (methodology §5.1).
- Use only the edge types listed. Do not edit `world_board/weights.csv`, `world_graph/` files or any tool.
- **Checkpoint:** every CLI call is saved at once. When the budget runs out, write "BB <group> incomplete: missing …" to the edition's `log.md`, and stop. A rerun continues from the tiles the graph does not cover (`python3 -m tools.graph sql "SELECT too, count(*) FROM edges_now GROUP BY too"` after `python3 -m tools.graph index`).
- **Budget:** about 60–100 searches and fetches per group. Prefer official lists that cover many tiles at once: NATO and CSTO members, the US Major Non-NATO Ally list, and official basing and deployment pages.

## After the last group

When all five groups are done (`python3 tools/pipeline.py status`):
1. `python3 -m tools.graph check` must print "graph OK", and `python3 -m tools.board check` "curated tables OK · graph OK". Then `python3 -m tools.graph index`.
2. Refresh the structural data: `python3 -m tools.board base`.
3. If `COMTRADE_API_KEY` is set (`python3 -m tools.harvester doctor` lists keys), run `python3 -m tools.board trade` and then `python3 -m tools.board leverage`. If the key is not set, record the gap: the economic dimension stays empty this edition.

## Output

- Graph edges and measures (`world_graph/`, via the CLI); `world_board/countries.csv`, updated.
- `<DIRECTORY>/BB_baseline_<GROUP>.md`: the edges written per tile (record IDs and keys the tool printed), the gaps (tile, indicator, what was searched, URL, date), and any tile whose camp looks implausible after `python3 -m tools.board status`. Flag such tiles; never hand-edit a computed result.

**Provenance:** `python3 tools/pipeline.py stage-start BB --arg <GROUP> --model "<your model id>"` … `stage-end BB --arg <GROUP>`. **Log:** start and end time in `log.md`. **Commit:** `edition-NN stage-BB-<GROUP>`.
