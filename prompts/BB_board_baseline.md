# Stage BB — Graph baseline for the World Board (methodology v2.0 §3, §6, §12, §15; framework 4.0.0)

Runs when the board has no baseline yet (`world_board/BASELINE_DUE`), and then once a year. It fills the **world graph** with the structural facts every tile should have, from sourced official lists and references. **No probabilities, no forecasts, no assessments in the graph.** Parameter: `G1`–`G5` (sweep group, `world_board/countries.csv`, column `sweep_group`). Run once per group; the groups can run in any order.

Read first: `methodology/methodology_v2.0.md` §1–§3, §14 and §15.

## How facts enter the graph

The graph records **facts, not the board's reading of them** (§15). A state is a member of NATO; that NATO members are in the US camp is a rule of the board (`world_board/instrument_leads.csv`), never written in the graph. Researched facts enter only as **claims**, which `promote` checks against the evidence standard and writes:

- `python3 -m tools.graph claim <op> … --run BB-<NN>-<GROUP>`; ops: `add-node`, `assert-edge`, `end-edge`, `retract-edge`, `record-move`, `measure`, `checked`. `python3 -m tools.graph types` lists the relation types, node kinds and metrics; `python3 -m tools.graph --help` gives the syntax.
- Give only the source URL; the graph fills publisher and perspective from the domain. Evidence standard (§5.2): one primary source (official, intergovernmental, treaty depositary, SIPRI), or two independent sources from different sides. Sources listed in `sources/harvest/no_republish.txt` are refused.
- `--observed` is the date you checked the source (the relation holds then). `--valid-from` only when the source gives the real start date (entry into force, accession, deployment). Never guess a date.
- Before working on a tile: `python3 -m tools.graph tile <ISO3>` (what the graph holds and the empty topics). Never file a fact the graph already holds.
- Strength (GDP, military spending, forces, population) and trade flows come from datasets (`python3 -m tools.ingest`); never type them in.

## What is already loaded (framework 4.2-4.3): check it, do not research it again

Reference datasets already hold, for every tile: who governs (Wikidata), memberships of 30 organisations and treaties (Wikidata, compared with official lists), armed conflicts active in the latest UCDP year, and EU and UN sanctions regimes (EU Sanctions Map). They are marked `props.dataset` on the card (`python3 -m tools.graph tile <ISO3>`) and count as "reference" in the coverage audit. For each tile of your group, in this order:
1. **Check the reference records against primary sources**: the head of government named in GOVERNS; memberships of alliances and customs unions; armed conflicts. Confirmed: file the same relation again with the primary source (it replaces the reference record and counts as standard). Wrong or outdated: `claim retract-edge` or `claim end-edge` with the source, then file the correct fact.
2. **Fill what no dataset covers** (tasks 3-8 below): foreign bases and stationed forces (start from `data/refine/base_candidates.csv`: Wikidata leads, often outdated: confirm each before filing), training missions, arms suppliers beyond SIPRI's 40, currency pegs and payment systems, sanctions by the US and the UK, occupations of territory, power projection.
3. End the tile with `claim checked --node ACT:<ISO3> --topics security,economic,governance,conflict` for the topics reviewed in full.
Tasks 1-2 and 6a below (governments, defence treaties, economic blocs) are now checks of loaded data, not new research.

## Tasks, for every tile of your group

1. **Government** (`GOVERNS`): `claim add-node --id ACT:GOV_<ISO3> --kind actor:government --name "Government of <state> (<head of state or government>)" --state <ISO3> --source <URL>`, then `claim assert-edge --type GOVERNS --from ACT:GOV_<ISO3> --to <ISO3> --observed <date> [--valid-from <date it took office>] --source <URL>`.
2. **Defence treaties** (`MEMBER_OF` a `defence_treaty` instrument): NATO, CSTO (Armenia: `--role suspended`), the Union State, and bilateral treaties with a defence clause (US–Japan, Russia–DPRK, Saudi Arabia–Pakistan…). Every party is a member, the lead included. A treaty the graph does not know: `claim add-node --id INS:<CODE> --kind instrument:defence_treaty --name "…" --source <URL>` first. If one member clearly provides the guarantee, say so in the run file: the board's lead table is changed only at a review, never by this stage.
3. **Formal partnerships without a defence clause**: the US Major Non-NATO Ally list (`MEMBER_OF INS:US_MNNA --role designated`) and equivalents in force.
4. **Foreign forces** (`FORCES_PRESENCE`, `TRAINING_MISSION`, `JOINT_EXERCISE` in the last 12 months): bases and regularly stationed forces of other states on the tile, with `--facility FAC:<CODE>` for a named base (add the facility node with `--host <ISO3>`). A non-state force (Africa Corps is Russian forces; Hezbollah, the Houthis, RSF are not) is its own node (`actor:armed_group`, `--state <home>`), with `PROXY_SUPPORT` from each state that arms, funds or directs it, and its own `FORCES_PRESENCE` or `CONTROLS`.
5. **Arms**: `claim measure --metric arms_import_share --subject <SUPPLIER> --object <TILE> --period 2021-2025 --value <0-1> --source <URL>` where SIPRI or another authoritative source gives the share; the graph already holds SIPRI's 40 largest recipients.
6. **Economic alignment** (`MEMBER_OF` the instrument): customs unions and single markets (EAEU, GCC customs union…), free-trade agreements in force (WTO RTA database), economic blocs (BRICS, SCO), currency arrangements (CFA franc zones, ECCU; or `CURRENCY_ANCHOR` for a peg or dollarisation, issuer → tile), payment systems (CIPS, SPFS participants), and sanctions regimes the tile has joined (`--role aligned`, e.g. the EU's list of aligned third countries). EU membership is `MEMBER_OF ACT:EU`.
7. **Conflict and hostility**: `ARMED_CONFLICT` (`--intensity war|clashes|strikes`, direction initiator → target when sourced), `OCCUPIES` and `CONTROLS` (territory held, with `TER:<CODE>` nodes: `add-node --kind territory:occupied|contested|self_governing|region --state <de jure ISO3>`), `SANCTIONS` in force (`--scope …`, imposer → target, `--instrument` the regime), `DIPLOMATIC_BREAK`.
8. **Power projection** (only for the about 15 states with any expeditionary capability): `claim measure --metric power_projection --subject <ISO3> --value <0-1> --period <date checked> --components "carriers: …; overseas bases: …; expeditionary: …" --source <URL> [--source <URL2>]`. Nuclear status the same way (`--metric nuclear_armed --value 1|0`).
9. **Attributes** (`world_board/countries.csv`, a board table): confirm or clear the `split` flag with a one-line `split_note` and a source in `notes`; fill `religion` (majority religion) from an authoritative demographic source.
10. End each tile with `claim checked --node ACT:<ISO3> --notes "<topics reviewed>"`.

Prefer one official list that covers many tiles at once (NATO, CSTO, EAEU members; the MNNA list; the WTO RTA database; the EU's aligned countries) and record every member of it while you have it open, even outside your group.

## Rules

- Facts come from the web or primary documents, **never from memory** (CLAUDE.md rule 1). A statement of intent, a memorandum of understanding or a plan is not a relation (methodology §5.1). A fact you could not verify is not filed: list it as a gap.
- Do not edit `world_graph/`, `staging/`, `world_board/weights.csv`, `world_board/instrument_leads.csv` or any tool.
- **Checkpoint:** every claim is saved when filed. Run `python3 -m tools.graph promote --run BB-<NN>-<GROUP>` after every few tiles, so rejected claims show early. When the budget runs out, promote, write "BB <group> incomplete: missing …" to the edition's `log.md`, and stop. A rerun continues from the tiles not yet `checked` (`python3 -m tools.graph coverage --csv`).
- **Budget:** about 60–100 searches and fetches per group.

## After the last group

When all five groups are done (`python3 tools/pipeline.py status`):
1. `python3 -m tools.graph check` must print "graph OK", and `python3 -m tools.board check` "rule tables OK · graph OK". Then `python3 -m tools.graph index`.
2. Refresh the datasets: `python3 -m tools.ingest worldbank`.
3. If `COMTRADE_API_KEY` is set (`python3 -m tools.harvester doctor` lists keys), `python3 -m tools.ingest comtrade-download --year <latest full year>` and `python3 -m tools.ingest comtrade --year <that year>`. If not, record the gap.
4. Delete `world_board/BASELINE_DUE`.

## Output

- Claims and their decisions (`staging/claims.jsonl`), and the graph records promoted (`world_graph/`).
- `<DIRECTORY>/BB_baseline_<GROUP>.md`: per tile, the records promoted (claim and record IDs), the claims rejected and why, the gaps (tile, topic, what was searched, URL, date), and any tile whose camp looks implausible after `python3 -m tools.board status`. Flag such tiles; never hand-edit a computed result.

**Provenance:** `python3 tools/pipeline.py stage-start BB --arg <GROUP> --model "<your model id>"` … `stage-end BB --arg <GROUP>`. **Log:** start and end time in `log.md`. **Commit:** `edition-NN stage-BB-<GROUP>`.
