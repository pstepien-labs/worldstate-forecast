# Stage BB — World Board baseline (methodology v2.0 §3, §6, §12)

Runs when the board has no baseline yet, and then once a year. It builds the **structural security ties** of every tile from sourced facts, and refreshes the structural data. **No probabilities, no forecasts.** Parameter: `G1`–`G5` (sweep group, `world_board/countries.csv`, column `sweep_group`). Run once per group; the groups can run in any order.

Read first: `methodology/methodology_v2.0.md` §1–§3 and §14, `world_board/weights.csv`, and `world_board/curated/security_ties.csv` (rows already present, e.g. SIPRI arms shares for the 40 largest recipients).

## Tasks, for every tile of your group

1. **Treaties** (`indicator = treaty`, value 1). Mutual defence treaties in force: NATO (members: nato.int), CSTO (members and any suspension), the Union State of Russia and Belarus, and bilateral treaties with a defence clause. Examples: US–Japan, US–South Korea, US–Philippines, ANZUS, Russia–DPRK (2024), China–DPRK (1961), Türkiye–Azerbaijan (Shusha Declaration), Saudi Arabia–Pakistan (2025). One row per tile–player pair, sourced to the treaty text or the organisation's official member list. For NATO members, `player = USA` (owner rule, methodology §3.1). Do not add NATO rows for other NATO members.
2. **Formal partnerships without a defence clause** (`indicator = mnna`, value 1): US Major Non-NATO Ally status (official list, state.gov). Add equivalents only where a binding security agreement is in force.
3. **Bases and stationed troops** (`indicator = bases`, value 1): a player's military bases or regularly stationed forces on the tile, including a naval-access agreement in use. Non-state forces count as their patron's presence (methodology §2): for example, Russia's Africa Corps or Wagner, or Iran-backed forces. Source: an official statement by either side, or two independent reports. Absence is not recorded.
4. **Trainers, advisers, contractors** (`indicator = trainers`, value 1): a foreign military training mission or private military contractors present in the last 12 months.
5. **Joint exercises** (`indicator = exercises`, value 1): bilateral or small-group exercises with a player in the last 12 months.
6. **Arms** (`indicator = arms`, value = the supplier's share 0–1): keep the SIPRI rows. For tiles not among the 40 largest recipients, add the main supplier only where a primary or authoritative source gives the share or clearly names the dominant supplier (value 0.5 when only "main supplier" is known).
6a. **Economic alignment ties** (`world_board/curated/economic_ties.csv`, same columns; methodology v2.0 §3.2 as amended 04.12.2026). These record which economic camp a tile acts with, not who holds leverage over it. EU members are the EU camp by rule and need no rows. For every other tile of your group, record:
   - `customs_union`: membership of a customs union or single market led by a player, e.g. the Eurasian Economic Union (RUS) or the GCC customs union (SAU). Source: the union's official member list.
   - `currency`: a currency pegged to a player's currency or replaced by it, e.g. dollarisation or a USD peg (USA), or a CFA franc or EUR peg (EU). Source: the IMF AREAER classification or the central bank.
   - `sanctions`: the tile joined a player's sanctions regime against a rival, e.g. adopted the EU or US sanctions on Russia. Source: the tile's official gazette, or the EU's list of aligned third countries.
   - `fta`: a free-trade agreement in force with the player. Source: the WTO RTA database, or the player's trade ministry.
   - `payments`: the tile uses CIPS (CHN) or SPFS (RUS) as an alternative network, or is cut off from SWIFT. Source: an official participant list or the central bank.
   - `bloc`: membership of an economic bloc a player leads, e.g. BRICS or SCO (CHN), from the bloc's official member list.
   
   Prefer one official list that covers many tiles at once.
7. **Power projection** (`world_board/curated/power_projection.csv`, only for the about 15 states with any expeditionary capability): score 0–1 from aircraft carriers, overseas bases and long-range expeditionary capability, each component named and sourced.
8. **Attributes** (`world_board/countries.csv`):
   - confirm or clear the `split` flag, with a one-line `split_note` and a source in `notes`;
   - fill `religion`, the majority religion, from an authoritative demographic source (e.g. Pew Research Center).

## Rules

- **Every row carries:** `source_url` (http…), a `date` (YYYY-MM-DD, or the period for arms) and `verified = Y`. A fact you could not verify is not written. Record it in the output file as a gap instead.
- Facts come from the web or primary documents, **never from memory** (CLAUDE.md rule 1). A statement of intent, a memorandum of understanding or a plan is not a tie (methodology §5.1).
- Use only the indicators listed. Do not edit `world_board/weights.csv` or any tool.
- **Checkpoint:** append rows after every 5 tiles. When the budget runs out, save, write "BB <group> incomplete: missing …" to the edition's `log.md`, and stop. A rerun continues from the tiles without rows.
- **Budget:** about 60–100 searches and fetches per group. Prefer official lists that cover many tiles at once: NATO and CSTO members, the US Major Non-NATO Ally list, and official basing and deployment pages.

## After the last group

When all five groups are done (`python3 tools/pipeline.py status`):
1. `python3 -m tools.board check` must print "curated tables OK".
2. Refresh the structural data: `python3 -m tools.board base`.
3. If `COMTRADE_API_KEY` is set (`python3 -m tools.harvester doctor` lists keys), run `python3 -m tools.board trade` and then `python3 -m tools.board leverage`. If the key is not set, record the gap: the economic dimension stays empty this edition.

## Output

- `world_board/curated/security_ties.csv`, `power_projection.csv` and `countries.csv`, updated.
- `<DIRECTORY>/BB_baseline_<GROUP>.md`: the rows added per tile, the gaps (tile, indicator, what was searched, URL, date), and any tile whose camp looks implausible after `python3 -m tools.board status`. Flag such tiles; never hand-edit a computed result.

**Provenance:** `python3 tools/pipeline.py stage-start BB --arg <GROUP> --model "<your model id>"` … `stage-end BB --arg <GROUP>`. **Log:** start and end time in `log.md`. **Commit:** `edition-NN stage-BB-<GROUP>`.
