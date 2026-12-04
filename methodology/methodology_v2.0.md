# Methodology v2.0: World Board

**In force from edition 05** (state date 03.12.2026), the first World Board edition. Agreed with the owner on 03.12.2026 (design discussion, then "build the baseline and edition 05 on the new logic"). Methodology v1.0 and v1.1 stay unchanged, and the questions created under them are still resolved and scored as their own cohorts.

**Why the change.** Edition 04 (v1.1) read as a well-organised summary of two weeks of news with about 100 forecasts on questions of uneven relevance (e.g. whether a named minister leaves office). It was costly (three lenses × 100 questions, 186 sourced fact records, about three days of frontier-model use) and not different from following the news. v1.1 improved how questions were chosen but kept the product shape. The World Board changes the product.

---

## 1. Axiom

**The world is a board game of domination.** Every state is a piece of the board. A few players (great powers and regional powers) try to extend their control over the board and to prevent others from extending theirs. **Only moves change the board:**
- troops on land;
- a strike that hit;
- a law, tariff or sanction in force;
- a treaty signed;
- a base opened;
- a government replaced;
- a supply or debt agreement that creates dependence.

**Words are noise.** Threats, statements, opinions, summit language and media framing do not change the board. They are recorded, if at all, as signals with zero weight until they become a move.

Consequences:
- The project measures the **state of the board and its changes**, not events in the news.
- A question is asked only if its answer changes the board.
- Inside one camp, frictions (Germany and France, Türkiye and Israel) are not analysed. Only camp against camp counts.

## 2. Definitions

| Term | Meaning |
|---|---|
| **Tile** | A state (about 193; list in `world_board/countries.csv`). Split states (Libya, Sudan, Yemen, Syria, Myanmar) are flagged `split`. The tile takes the camp of the authority holding the capital, and the competing authority's patron is recorded as a secondary tie. |
| **Player** | Any state that is the strongest tie (patron) of at least one other tile on a dimension. Players emerge from the data; no fixed list. Expected: US, China, Russia, the EU (economic dimension), and regional players such as Türkiye, Iran, India, Saudi Arabia, the UAE, Israel. |
| **Direct patron** | The player holding the strongest tie over a tile on a dimension (may be regional). |
| **Top-level bloc** | The camp of the direct patron's own patron, followed up the chain to a player with no patron. Named after its biggest player (e.g. "US camp"). |
| **Camp** | All tiles whose top-level bloc is the same player, on one dimension. Camps differ by dimension. |
| **Firmness** | 0–3 per tile and dimension. 3 = locked; 2 = aligned; 1 = leaning; 0 = contested or neutral. |
| **Move** | A binding or physical act by one actor towards another that changes a tie (section 5). |
| **Swing board** | Tiles with firmness ≤ 1 on either dimension, or with their top two patrons within the change margin, or with a move in the last three editions. |

Non-state forces (Hezbollah, the Houthis, private military companies such as Africa Corps) count as the presence of their patron's camp in the host tile.

## 3. Dimensions

Start with two dimensions. A political dimension (bloc membership, UN voting, recognition of the PRC or Taiwan) is a later extension. Religion and civilisation are an **attribute** of each tile (`world_board/countries.csv`), not a ranking. They explain which shifts are plausible (Saudi Arabia–US works, Türkiye–Israel stays tense) and inform the forecasts.

### 3.1 Security dimension

**Ties.** For each tile, the security tie strength of every player is computed from fixed rules. Initial points, calibrated in the baseline build:

| Indicator | Source (to verify in build phase 1) | Points for the player |
|---|---|---|
| Mutual defence treaty in force (NATO, CSTO, bilateral) | treaty texts, official lists | 40 |
| Player's bases or regularly stationed troops on the tile | official lists, independent reporting | 25 |
| Main arms supplier, by share of the tile's arms imports, last 5 years | SIPRI Arms Transfers Database | 25 × share |
| Military trainers, advisers or private military contractors present | independent reporting, two sources | 10 |
| Joint exercises in the last 12 months | official announcements | 5 |

**Owner rule:** every NATO member is in the US security camp. Israel, Japan, South Korea and Australia enter it through their bilateral treaties or ties.

**Military weight** of a tile (for camp shares), with initial weights to calibrate:

> MW = 0.5 × share of world defence spending + 0.2 × share of world active forces + 0.3 × power-projection score (0–1: carriers, bases abroad, expeditionary capability; curated table) — all × 1.5 if the state has nuclear weapons, then normalised to sum to 1.

Sources: World Bank `MS.MIL.XPND.CD` (spending, already harvested), `MS.MIL.TOTL.P1` (forces). The power-projection table and the nuclear list are curated and public in the repository.

### 3.2 Economic dimension: leverage, not size

**Leverage is defined between pairs.** Player A has leverage over tile B only if B depends on A for something critical and cannot easily replace it. Leverage is neutral towards tiles that do not use what A supplies: Poland has about no leverage over Sudan or Qatar.

For each pair (A, B) and channel *c*:

> L_c(A→B) = s_c(A,B) × d_c(B) × k_c × (1 − r_c)

- s_c(A,B): A's share of B's supply in channel *c* (for the market channel, A's share of B's exports).
- d_c(B): how much B depends on channel *c* (imports of *c* relative to B's use, or exports relative to B's GDP).
- k_c: criticality of the channel (initial weights below).
- r_c: substitutability, from how concentrated world supply is (1 − the normalised Herfindahl index of world exporters).

The total is L(A→B) = Σ_c L_c(A→B).

**Channels**, with initial criticality:

| Channel | k | Main sources (to verify in build phase 1) |
|---|---|---|
| Energy (oil, gas, LNG, electricity) | 1.0 | UN Comtrade (HS 2709, 2710, 2711, 2716); Energy Institute Statistical Review |
| Critical materials (rare earths, battery metals, uranium, graphite) | 0.9 | UN Comtrade (curated HS list) |
| Technology inputs (chips, telecom equipment, lithography) | 0.9 | UN Comtrade (HS 8541, 8542, 8517, 8486) |
| Food and fertiliser | 0.8 | UN Comtrade (HS 10, 3102–3105); FAO |
| Export markets (buyer leverage) | 0.6 | UN Comtrade / IMF Direction of Trade |
| Finance (creditor, payment system) | 0.8 | World Bank International Debt Statistics (by creditor), central-bank swap lines; SWIFT, CIPS or SPFS use |

**Owner rule:** the member states of the European Union act as one economic player (the EU), because trade policy is decided at EU level. Their leverage and dependencies are summed.

**Economic camp of a tile:** the player with the highest L(·→B), with regional players allowed.

**Net economic power** of a player, judged externally (population and living standards do not enter):

> NEP(A) = Σ_B L(A→B) × V(B) − Σ_B L(B→A) × V(A)

V is GDP at market exchange rates, so leverage over a large economy counts more than leverage over a small one.

### 3.3 Nested camps

Each tile has, per dimension:
- a **direct patron**, which may be regional (e.g. Azerbaijan → Türkiye);
- a **top-level bloc** (Türkiye → US camp on security).

Maps colour the top-level bloc. Inside it, the shade shows the regional sphere. Regional spheres are where most of the quiet movement happens.

### 3.4 Firmness

Per tile and dimension, from the margin between the strongest and the second-strongest tie. Initial thresholds:

| Firmness | Rule |
|---|---|
| 3 locked | security: a treaty plus bases or troops; economic: a customs union, or top leverage at least 3× the second |
| 2 aligned | top tie at least 1.5× the second |
| 1 leaning | top tie at least 1.2× the second |
| 0 contested | otherwise, or a split tile |

### 3.5 Change of camp (hysteresis)

A tile changes direct patron when:
- **gradually:** the challenger's tie exceeds the current patron's by at least 20% in **two consecutive editions**; or
- **decisively, at once:** a single decisive move transfers it. Decisive moves are a defence treaty, a base or troop deployment by invitation, a coup or government change that reverses alignment, a customs union, or an occupation of the capital.

Firmness changes apply at once. Every change is logged with the moves that caused it.

## 4. Scoreboard and trends

Per edition:
1. **Two nested maps:** security and economic.
2. **Scoreboard:**
   - **security:** each camp's share of world military weight, and its number of tiles;
   - **economic:** each camp's leverage reach (share of world GDP whose top leverage holder is in the camp), the NEP of the leading players, and the number of tiles.
3. **Shifts this edition:** each tile that changed patron or firmness, the move or moves that caused it, and the evidence.
4. **Swing board:** the contested tiles and where they lean now.
5. **Momentum:** net tiles and share gained or lost per camp over 6 months.

Trend lines of the camp shares go back to the baseline.

## 5. Moves

### 5.1 What counts

A move is a **binding or physical act**: signed and in force, executed, delivered, deployed, or enacted. MoUs, declarations of intent, threats and statements are **signals**: they are recorded and given zero weight until they become a move.

| Type | Dimension | Examples |
|---|---|---|
| Treaty / pact | security | defence treaty signed or ended; joining or leaving an alliance |
| Presence | security | base opened or closed; troops deployed or withdrawn; trainers or contractors arriving or leaving |
| Arms | security | arms contract signed; delivery confirmed |
| Force used | security | strike on a tile's territory confirmed; change of territorial control |
| Regime | both | coup; government change; election result that reverses alignment |
| Trade measure | economic | tariff, quota, sanction or export control in force; entity listing |
| Supply deal | economic | energy, mineral or technology supply contract signed or ended; pipeline or cable built or cut |
| Concession | economic | port, mine, telecom or infrastructure concession awarded |
| Finance | economic | loan, debt restructuring, debt-for-asset swap; swap line; payment-system adoption |
| Trade bloc | economic | free-trade agreement or customs union signed, joined or left |

### 5.2 Evidence

- A move needs a **primary source** (official gazette, ministry, customs, treaty registry, company filing) **or** two independent sources from different sides.
- Because only verifiable acts count, propaganda has little to work with.
- The three-perspective rule of v1.x is kept for **disputed** moves only.

### 5.3 Effect on the board

Each move is recorded in the world graph as an event (`world_graph/events.jsonl`, append-only, §15; until 04.12.2026 in `world_board/moves.csv`): date, actor, target tile, type, dimension, channel, size, status (signed, in force, executed), sources, and the tie it changes with the estimated change. The board is recomputed from the yearly base plus the moves since.

## 6. Collection

- **Yearly structural rebuild:** trade by product (UN Comtrade), arms transfers (SIPRI), debt by creditor (World Bank), energy flows, defence spending and forces (World Bank, already harvested), treaty and base lists.
- **Fortnightly sweep, swing board only (about 50–70 tiles):** moves since the last edition, from 2–3 sources per tile from different sides (the actor's own state source, an independent or exile source, and a foreign source) plus primary sources where available. The source list per tile is in `world_board/country_sources.csv`, built on the existing harvester and source universe.
- **Monthly check of locked tiles** (firmness 3): moves only. For example, the EU members, Japan and Australia.
- The harvester keeps running. Its feeds and GDELT event dyads become leads for the sweep, never evidence on their own.

## 7. Forecasts and scoring

- **Questions only about the board.**
  - "Will tile X change direct patron on security from Russia to another player by date Y?"
  - "Will firmness of tile X fall to 0?"
  - "Will the China camp's leverage reach exceed Z% by date Y?"
  - "Will player A and tile B sign a defence treaty?" (only where it would change a tie)
- No question about persons, statements or headlines.
- **5–10 new questions per edition,** mostly on the swing board, with horizons of 3–18 months. Fewer questions, more thought per question.
- **Resolution:** by the published rules of this specification, on the evidence standard of 5.2.
- **Scoring:** Brier against two baselines:
  - **persistence** ("no change", the natural baseline of a board);
  - the **base rate** of shifts per firmness level, from the board's own history.
  
  The v1.x track record stays and is scored as its own cohort.
- **Forecasting method:** one forecasting session per question, reasoning from the tile's ties, the patrons' recent moves, the regional context and the base rate. The three blind lenses and the red team of v1.x are retired. A red-team check may return later if the scoring shows it helps.

## 8. The edition report

One page plus annexes:
1. **The board in one paragraph:** the biggest shift and what it means for the balance.
2. **Maps** (security, economic) and the **scoreboard** with changes since the last edition.
3. **Shifts:** for each tile that moved, the cause in moves, with evidence links.
4. **Swing board:** the 10 tiles most likely to move next, and why.
5. **Forecasts:** new ones, updated ones, and resolutions.
6. **Annex:** the full board table, the moves register for the window, method notes.

The public site shows the maps, the scoreboard, the trends, the shifts and the official forecasts.

## 9. Cadence

| Rhythm | What |
|---|---|
| Continuous | harvester |
| Every two weeks | edition: sweep of the swing board, board update, report, forecasts, resolution of due questions (v1.x and v2.0) |
| Monthly | check of locked tiles |
| Quarterly | review of the rules and weights, the channel list, and forecast performance |
| Yearly | structural rebuild of the base |

The autopilot and its stages are restated for this cadence as the last step of the pivot.

## 10. Kept and dropped from v1.x

- **Kept:** the harvester and its source configuration; the autopilot, the infrastructure and the power-cut setup; the append-only registry and the scoring tools; the public site; the world-model ledger (as input to military weight); the chains (as sequences of moves).
- **Dropped:** about 100 questions per edition; three blind lenses plus a shadow run plus a red team; 186 sourced fact records; the long regional report; question selection by news gate.
- **Existing v1.x questions** run to their deadlines and are resolved and scored as before.

## 11. Data files (draft)

| File | Content |
|---|---|
| `world_board/countries.csv` | iso3, name, region, split flag, religion/civilisation attribute, tier (swing / locked), GDP (market), military-weight inputs |
| `world_board/security_ties.csv` | tile, player, indicator, value, source, date — replaced by the world graph on 04.12.2026 (§15), frozen |
| `world_board/leverage_inputs/` | channel tables from the yearly rebuild (pair, channel, s, d, k, r, source) |
| `world_board/board.csv` | append-only snapshot per edition: edition, tile, dimension, direct patron, bloc, firmness, top tie, second tie, margin, change flag, causing move IDs |
| `world_board/moves.csv` | append-only moves register (section 5.3) — replaced by `world_graph/events.jsonl` on 04.12.2026 (§15), frozen |
| `world_board/weights.csv` | the parameters of this specification (points, k_c, thresholds, margin), so every change is versioned |
| `world_board/country_sources.csv` | sources per tile and side |

## 12. Build plan

1. **Baseline (edition 05).**
   - Country list and attributes.
   - Data access: a UN Comtrade key (the owner registers, free), the SIPRI export, World Bank debt statistics, energy data.
   - Security ties and military weight for all tiles.
   - Leverage for all pairs on the six channels.
   - First board, maps and scoreboard.
   - Calibration of the thresholds against tiles whose alignment is not in doubt.
2. **First sweep and report (edition 05).** Moves since 16.11.2026 on the swing board; the first one-page report; the first 5–10 board forecasts.
3. **Cadence.** Restate the autopilot stages (sweep, board update, report, forecasts, resolutions), the site and the documentation for the new rhythm.

## 13. Open questions for the baseline

- Calibrating the points, the weights, the firmness thresholds and the 20% margin against tiles whose alignment is not in doubt, before anything is published.
- The power-projection table and the nuclear list: curated, public, and reviewed quarterly.
- Where to draw the line between a signal and a move for ambiguous instruments (e.g. strategic-partnership agreements without binding clauses).
- Whether Taiwan, Kosovo, Palestine, Western Sahara and similar entities are separate tiles. Initial answer: yes, where they have their own authority, with a recognition flag.
- Model tiers to keep cost down: a cheaper model for the sweep and the classification of moves; the frontier model for the board update, the shifts, the forecasts and the report.

## 14. Implementation notes (03.12.2026, framework 3.0.0)

- **Patron strength.** A tie without a binding instrument (a treaty or bases for security; for the economy, any tie except the EU) makes a patron only if the patron's military weight (economic: GDP) is at least `patron_ratio` (2.0) times the client's. Buying arms from a power, or trading with it, does not make a great power its client. The dry run of 03.12.2026 put China under Russia through arms imports before this rule.
- **Camp leaders.** A tile with no patron that heads a camp is shown as its own camp, with firmness 3.
- **Data coverage at the first build.**
  - Arms suppliers: only the 40 largest recipients (SIPRI fact sheet, March 2026); SIPRI's database export is not open to scripts. Other tiles rely on treaties, bases, trainers and exercises.
  - Finance channel: no source yet. The World Bank debt-by-creditor API refused scripted access on 03.12.2026.
  - Trade channels: the UN Comtrade data API with the owner's free key. The keyless preview is rate-limited to a few calls.
- **Forecasts.** One forecasting session per edition gives the official forecast, recorded as run `AGG_RT` so that the scoring tools and the site need no change. The v1.x lenses (A, B, C, B2) and the red team are retired for v2.0 editions. Forecasts of v1.x questions are not renewed; they keep their last official forecast until resolved.
- **Tools.** `python3 -m tools.board` (base, trade, leverage, build, maps, status, check); parameters in `world_board/weights.csv`; every sourced input in the world graph (§15) from 04.12.2026.
- **Substitutability (03.12.2026).** The world-supply concentration term (1 − r) is computed and stored, but it is not applied by default (`use_concentration = 0`). As one constant per channel, it worked as a hidden channel weight, about 3 times higher for technology and materials than for energy and markets. In the dry run that locked Japan, South Korea, Australia and the UK into the China camp and left Mexico with no camp. Channels are weighted only by k_c until a supplier-specific measure of how hard a supplier is to replace is built. Gap: India, Belarus and Cuba have no reported Comtrade data for 2023; filling from the exporters' side is planned.
- **Economic camps and leverage are two views (owner decision 04.12.2026; from edition 06).**
  - **Economic camp = alignment:** countries that act together economically against the rest, as the EU does. Computed like the security camps, from sourced and binding ties (economic edges of the world graph, §15; until 04.12.2026 `world_board/curated/economic_ties.csv`):
    - customs union or single market, 40 points, binding;
    - currency pegged to or replaced by a player's currency, 25, binding;
    - joining a player's sanctions regime against a rival, 25;
    - free-trade agreement in force, 20;
    - payment-system alignment (CIPS, SPFS, or cut off from SWIFT), 15;
    - membership of a player-led economic bloc, 10.
    
    The patron must be the stronger party (GDP), and the EU rule stands.
  - **Leverage = exposure:** who could hurt a country most, from the pairwise leverage of §3.2. It is a third dimension (`leverage`) with no strength rule and no chaining, shown as one map per holder (China, the US, the EU, Russia) and counted per holder in the scoreboard.
  - **Edition 05** computed its economic map from leverage. Its snapshot is unchanged, and the site shows its leverage maps with a note.

## 15. The world graph: one data model for ties and moves (owner decision 04.12.2026; framework 3.2.0; from edition 06)

**Why.** Ties and moves were rows in separate tables, written by hand in each stage. The same fact could be written twice, a tie that ended could only be "overwritten" by a later row, and nothing checked a row when it was written. The board is a graph: players tied to tiles by typed, sourced, dated relations, changed by moves. The data now has that shape, and every later refinement of the harvest has one job: keep the graph current.

**Model** (a time-aware property graph; `tools/graph/schema.py` is the authority):

- **Nodes.** `actor` (state ACT:ISO3, the EU as ACT:EU, armed groups, companies), `instrument` (a treaty, partnership, customs union, FTA, currency union, bloc, sanctions regime or payment system, with its lead player) and `facility` (a base, with its host tile).
- **Edges, player → tile.** Each edge type maps to one dimension and one tie indicator of §3:

  | Edge type | Dimension | Indicator | Binding |
  |---|---|---|---|
  | DEFENCE_TREATY | security | treaty | yes |
  | FORCES_PRESENCE | security | bases | yes |
  | ARMS_SUPPLY (share 0–1) | security | arms | no |
  | TRAINING_MISSION | security | trainers | no |
  | JOINT_EXERCISE | security | exercises | no |
  | DESIGNATED_PARTNER | security | mnna | no |
  | CUSTOMS_UNION | economic | customs_union | yes |
  | CURRENCY_ANCHOR | economic | currency | yes |
  | SANCTIONS_ALIGNMENT | economic | sanctions | no |
  | FREE_TRADE | economic | fta | no |
  | PAYMENT_SYSTEM | economic | payments | no |
  | BLOC_MEMBERSHIP | economic | bloc | no |

  Every edge carries its sources (URL, publisher, perspective W/A/T, rating), the instrument it rests on when there is one, and the record that created it (`by`: a baseline group or a move ID).
- **Two times.** `valid_from` / `valid_to` say when the relation held in the world; `recorded_at` says when the project learned it. The board of an edition is built from the relations valid at its state date, so a later edition can rebuild an earlier board exactly as the project knew it (`state_at(T, R)`).
- **Events (moves).** A move (§5) is an event: actor, target tiles, type, dimension, channel, status, decisive flag, effect, sources. An edge written because of a move names that move in `by`; the tool refuses it if the move is not recorded first. A statement is never a move; a move with no target tile is recorded only as a `Signal`.
- **No rewriting.** Records are append-only JSONL in `world_graph/` (nodes, edges, events), versioned in git and guarded by `tools/registry_guard.py`. A relation that ended gets an `end` record with its `valid_to`; a record that was wrong gets a `retract` record with the reason. Nothing is deleted.

**Writing.** Stages BB and MS write only through `python3 -m tools.graph` (add-node, assert-edge, end-edge, retract, record-move). The tool validates every record at write time: known nodes, allowed node types per edge, no tie of an actor to itself, dates in YYYY-MM-DD, arms share in (0, 1], at least one http source, unique move IDs, targets that are state tiles. `python3 -m tools.graph check` re-validates the whole graph and must print "graph OK" before the board is built.

**Reading.** `tools/board/build.py` derives the ties of each dimension from the graph at the state date (`tools/graph/derive.py`); the rules of §3 and §14 are unchanged. A SQLite index (`data/graph/index.sqlite`, rebuilt by `python3 -m tools.graph index`, not committed) answers queries (`python3 -m tools.graph sql "SELECT …"`); it is a cache, never the source of truth.

**Migration (04.12.2026).** The tables `curated/security_ties.csv`, `curated/economic_ties.csv` and `moves.csv` were migrated once (`python3 -m tools.graph migrate`): 228 nodes, 246 edge records, 14 moves. They stay in the repository, frozen. Two edition-05 move rows that broke the one-move-one-target rule were migrated faithfully: the ASEAN row as one move with ten targets, the Canadian self-move as a Signal. The migration used the tables' check dates as `valid_from` where no start date was recorded; the next baseline (edition 06) records real start dates. The edition-05 board rebuilt from the graph at 17.12.2026 is identical to the one built from the tables.

**Measures (framework 3.3.0, 04.12.2026; owner decision).** The absolute strength of the players and their pairwise exposure are in the graph as well, so that one append-only, dated store holds every input of the board:

- A **measure** is a dated observation: metric, subject (and object and channel for pairs), period (a year for statistics, a date for checked facts), value, and its origin: a **dataset node** (the World Bank WDI, UN Comtrade) or sourced URLs.
- Metrics: `gdp_usd`, `population`, `milex_usd`, `forces` (every year the World Bank returns), `nuclear_armed`, `power_projection` (with its components), and `trade_exposure` (supplier → tile per channel and year: the share of the tile's imports, or exports for the market channel, times the tile's dependence on the channel; share, dependence and world-supply concentration in props).
- Measures hold facts and plain transformations of facts. The rule weights (criticality k_c, the concentration switch, tie points) stay in `weights.csv` and are applied by the build.
- A refresh appends only figures that are new or changed; a revised figure is a new record and the earlier one stays readable as it was known (`measures_at(metric, T, R)`). A pair that drops out of a recomputed year is retracted with a reason. The build uses, per series, the latest period up to the state date; trade exposure always comes from one year, never mixed.
- Migration: `structural.csv` (from the cached World Bank responses, so all six years rather than only the latest), `nuclear.csv`, `power_projection.csv` and `leverage.csv` became 38,887 measures; 21 trade partners that are not tiles (e.g. Anguilla, the Holy See) became actor nodes of kind `economy`. The frozen tables moved to `world_board/legacy/`. The board rebuilt from the measures at 03.12 and 17.12.2026 equals the one from the tables in all 588 rows.
- Queries: `python3 -m tools.graph history --metric gdp_usd --subject CHN` (a series over time); the SQLite index has a `measures` table.
