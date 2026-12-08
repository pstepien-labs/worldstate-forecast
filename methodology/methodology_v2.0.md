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

## 11. Data files

| File | Content |
|---|---|
| `world_graph/` | the world graph (§15): nodes, edges (relations), events (moves), measures; append-only JSONL, schema 4; the schema-3 files frozen in `legacy/v3/` |
| `staging/claims.jsonl` | claims filed by refinement and their decisions (promoted or rejected, with the reason); append-only |
| `world_board/countries.csv` | tiles: iso3, name, region, split flag, religion/civilisation attribute, sweep group, tier |
| `world_board/weights.csv` | the parameters of this specification (points, k_c, thresholds, margin), so every change is versioned |
| `world_board/instrument_leads.csv` | board rule: the member a membership of an instrument ties the others to (NATO → USA) |
| `world_board/board.csv` | append-only snapshot per edition: edition, tile, dimension, direct patron, bloc, firmness, top tie, second tie, margin, change flag, causing move IDs |
| `world_board/legacy/` | the tables the graph replaced (ties, moves, structural data, leverage, EU members), frozen |
| `registry/question_subjects.csv` | the graph nodes and relation each question turns on (append-only) |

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
- **Tools.** `python3 -m tools.board` (build, maps, status, check; reads the graph only); parameters in `world_board/weights.csv` and `world_board/instrument_leads.csv`; every sourced input in the world graph (§15), written through claims (`python3 -m tools.graph claim / promote`) and dataset ingest (`python3 -m tools.ingest`).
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

## 15. The world graph: the data model (schema 4; owner decisions 04.12.2026; framework 4.0.0)

**Why.** The graph is the foundation of the project and its product: a current, queryable record of who holds what over whom, built from binding acts. Everything else reads it: the World Board is one set of rules over it, and later views (trends, action–reaction patterns) are others. Refinement of the news has one job: keep the graph complete and current. The shape of the graph frames that job: for each node, what is known, what is missing, what changed.

**Principles.**
- **Facts, not interpretation.** The graph says that Poland is a member of NATO, not that Poland is in the US camp. A rule of a view ("a NATO member is in the US security camp", the patron-strength rule, the leverage formula) lives in the view (`tools/board/`, `world_board/weights.csv`, `world_board/instrument_leads.csv`). A view can change without touching a record.
- **Raw figures.** Measures hold figures as published (GDP, trade flows by partner and channel, arms-import shares). Shares of totals, dependence and exposure are computed by the views.
- **Only acts.** A move is a binding or physical act (§5). Words — statements, threats, plans, MoUs — are not stored (owner decision 04.12.2026: no capacity is spent on them).
- **Present forward.** The graph records what holds now and builds its history from now on. A start date (`valid_from`) is written only when a source gives it; otherwise a relation counts from the date it was first attested (`observed`). The past is not reconstructed.
- **Every tile equal.** Coverage is measured per tile, with no weight for size or for the owner's location.
- **Append-only, bitemporal.** Nothing is rewritten: a relation that ended gets an `end` record, a wrong record a `retract` record. `recorded_at` says when the project learned it, so any earlier state can be rebuilt as it was known.

**Nodes** (`tools/graph/schema.py` is the authority):

| Type | Kinds | Id |
|---|---|---|
| actor | state, eu, organisation, government (who holds power in a state), armed_group, company, economy (a trade partner that is not a tile) | `ACT:` ISO3 or a code |
| territory | region, occupied, contested, self_governing (inside or across states; `state` = de jure state) | `TER:` |
| instrument | defence_treaty, partnership, customs_union, fta, sanctions_regime, currency_arrangement, bloc, payment_system, base_agreement, supply_contract, arms_contract, loan, concession, peace_agreement | `INS:` |
| facility | base, port, pipeline, cable, mine, plant, chokepoint, other (`host` = where it is) | `FAC:` |
| dataset | statistics, trade, reference (where measures come from) | `DS:` |

Governments, armed groups, companies, territories and facilities carry a source. Nodes may carry `aliases` (names in any language) for matching the harvest.

**Relations** (edges), in six families; direction follows the meaning:

| Family | Types |
|---|---|
| membership | MEMBER_OF (actor → instrument or organisation; role member, aligned, designated, observer, suspended). A bilateral treaty is an instrument with two members. |
| security | FORCES_PRESENCE (forces or bases of A in B; facility), TRAINING_MISSION, JOINT_EXERCISE (last 12 months), PROXY_SUPPORT (a state arms, funds or directs a non-state force) |
| economic | CURRENCY_ANCHOR (B pegs to or uses A's currency) |
| control | GOVERNS (government → state), CONTROLS (actor → territory or state; extent full or partial) |
| ownership | OWNS (share), OPERATES |
| hostile | ARMED_CONFLICT (intensity war, clashes, strikes), OCCUPIES, SANCTIONS (scope; the regime as instrument), DIPLOMATIC_BREAK |

Every relation carries its sources (URL; publisher and perspective W/A/T filled from the domain), `observed`, `valid_from` when known, the record that created it (`by`: a run or a move ID), and the harvest items it came from.

**Moves** (events): actor, targets (states, territories or non-state actors), type (§5.1, plus Territory), dimension, channel, status (signed, in force, executed), decisive flag, the instruments and facilities involved, `responds_to` (the earlier moves it answers: action and reaction, often through another lever or in another place), effect, sources, harvest items. A relation written because of a move names it in `by`. Ids: `MV-<edition>-<group>-<nn>` (edition sweeps) or `MV-<yyyymmdd>-<nn>` (daily refresh).

**Measures:** `gdp_usd`, `population`, `milex_usd`, `forces` (World Bank, every year it returns), `nuclear_armed`, `power_projection` (with components), `arms_import_share` (supplier → recipient, period such as 2021-2025), `trade_value_usd` (partner → reporting tile, per channel and year; imports, or exports for the market channel), `debt_usd` (creditor → debtor). A refresh appends only new or changed figures.

**The layers and their tools.**

| Layer | What | Tool |
|---|---|---|
| Harvest | news items, continuously (local, never published) | `tools/harvester/` |
| Ingest | datasets, deterministic: statistics as measures (World Bank, UN Comtrade); and, from framework 4.2.0, reference data as relations: who governs and memberships (Wikidata, CC0), armed conflicts (UCDP/PRIO, CC BY 4.0), EU and UN sanctions regimes (EU Sanctions Map). Reference relations carry `props.dataset` and count as "reference" until a primary source confirms them | `python3 -m tools.ingest worldbank / comtrade / wikidata / ucdp / eu-sanctions` (weekly: `reference`) |
| Refinement | leads: harvested items matched to nodes by name and to act words (`sources/refine/`), tiles rotated by days since review | `python3 -m tools.refine plan / card` |
| Claims | researched facts are filed as claims; `promote` applies the evidence standard (§5.2: a primary source, or two independent sources from different sides; `no_republish.txt` outlets refused) and writes what passes | `python3 -m tools.graph claim … / promote` |
| Graph | the store, validated at every write | `world_graph/*.jsonl`, `tools/graph/store.py` |
| Queries | the same question gives the same answer: a tile's card and gaps, the levers between two actors, the changes since a date, the response chain of a move, coverage | `python3 -m tools.graph tile / levers / changes / responses / coverage`; SQLite cache `python3 -m tools.graph index`, `sql` |
| Views | the World Board's camps, firmness, leverage, scoreboard | `tools/board/` (reads only) |
| Forecasts | registry questions, linked to graph nodes and relations in `registry/question_subjects.csv` | `registry/` |

**Cadence.** A daily refresh (stage G, `prompts/G_graph_refresh.md`, on a lower-cost model) records the moves in the news for about 8 tiles with fresh leads, and checks the reference records of about 4 tiles against primary sources and fills what no dataset covers. Reference datasets are reloaded weekly; the coverage audit (`python3 -m tools.refine completeness`) runs daily and feeds the roadmap on the public page. Board rule (framework 4.2.0): a multilateral organisation, or any instrument of more than three parties, ties its members to a patron only when `world_board/instrument_leads.csv` names a lead; naming new leads is a decision for the quarterly review. The edition's sweep (stage MS) closes the window; the baseline (stage BB) fills the structural facts once a year.

**Migration (04.12.2026).** The schema-3 graph (ties as player → tile edges, arms shares as edges, trade exposure as a transformed figure, start and check dates mixed) was moved unchanged to `world_graph/legacy/v3/` and re-expressed in schema 4 (`tools/graph/migrate_v4.py`): treaty, union, FTA and MNNA ties became memberships of 19 instruments (11 bilateral treaties added as instruments), EU membership moved from a curated table into the graph, Iran's presence in Iraq, Yemen and Lebanon became three armed-group nodes with Iran's proxy support, 119 arms shares became measures, the trade exposure was replaced by 53,183 raw Comtrade flows, every old date became `observed`, every source got a publisher and a perspective, and the one recorded signal (MV-05-G5-01) was dropped. Rebuilt from the schema-4 graph at 03.12 and 17.12.2026, the board equals the one from schema 3 in all 588 rows (patrons, blocs, firmness, challengers, changes); leverage values differ by less than 0.01% (schema 3 stored exposure rounded).
