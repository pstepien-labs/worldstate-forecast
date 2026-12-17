# Stage BU — Board update, edition 06 (state date 17.12.2026)

Methodology v2.0 §3.4–§4, framework 4.3.0 (world graph schema 4). Computed with `python3 -m tools.board build --edition 06` and `python3 -m tools.board maps --edition 06` on 17.12.2026 (graph read at the state date). `board check`: "rule tables OK · graph OK". Snapshot: 588 rows (196 tiles × 3 views: security, economic alignment, leverage) appended to `world_board/board.csv`; `world_board/board_latest.json` written. Maps: `world_board/maps/security_06.svg`, `economic_06.svg`, `leverage_CHN_06.svg`, `leverage_USA_06.svg`, `leverage_EU_06.svg`, `leverage_RUS_06.svg`. Window moves read from the graph index (`tools.graph sql` on `moves`; `tools.graph changes` was not used because of the known KeyError, see AUTOPILOT_INBOX.md). No probabilities in this file.

**Comparison base.** Edition 05 is the only earlier snapshot. Its security rows are comparable. Its "economic" rows were leverage under the pre-split rules of 04.12.2026 (framework 3.1.0 split economic alignment from leverage), so the tool compares no economic or leverage row with edition 05, and the scoreboard comparison for those views below is indicative only.

## 1. The board in one paragraph

ASSESSMENT. **No tile changed camp or direct patron this edition, and no move of the window changed a tie.** All 17 recorded changes are firmness changes on the security dimension, and every one is a structural update (data added by stage BB and the dataset ingest, or tool rules changed since edition 05), not a shift. The biggest of them is the Gulf: recording the Mecca Joint Defence Agreement (Saudi Arabia, Türkiye, Pakistan; signed 07.08.2026) as a treaty gives Türkiye a treaty tie on Saudi Arabia and Pakistan. That drops both tiles from "aligned" to "contested". Saudi Arabia is still in the US camp (US 44.25 points against Türkiye's 40). Pakistan keeps Saudi Arabia as patron only through the hysteresis rule (Türkiye 41.75 against Saudi Arabia 40). The pact's entry into force is still unconfirmed (see §6). The balance of security camps is unchanged in tiles (US 70, Russia 13, China 4, Iran 4, Rwanda 2). It moved in military weight because the power-projection table now has six rows instead of one: the US camp falls from 74.3% to 64.9% and the China camp rises from 9.9% to 16.4%. This is a correction of an edition 05 artefact, not a gain by China. On the economy, alignment camps are thin (EU 42 tiles, Russia 5, US 3, South Africa 4; 142 tiles have no alignment tie). Leverage (goods trade, 2023 flows) is spread: China holds the biggest leverage over 37 tiles, the EU over 29, the US over 25 and Russia over 10. The pressures to watch are agreements signed in the window but not yet in force: EU–India FTA, Japan–Taiwan framework, UK–Switzerland FTA. Under the rules they enter the board only when they come into force.

## 2. Scoreboard

### 2.1 Security: camps by military weight and tiles

| Camp | Tiles 05 | Tiles 06 | Military weight 05 | Military weight 06 |
|---|---|---|---|---|
| USA | 70 | 70 | 74.3% | 64.9% |
| CHN | 4 | 4 | 9.9% | 16.4% |
| RUS | 13 | 13 | 5.5% | 8.4% |
| IRN | 4 | 4 | 0.9% | 0.9% |
| RWA | 2 | 2 | 0.03% | 0.03% |
| NONE (no patron or no data) | 103 | 103 | 9.4% | 9.4% |

Members outside the US camp (unchanged from edition 05): CHN camp = CHN, KHM, PRK, SRB. RUS camp = RUS, ARM, BLR, BFA, CAF, KAZ, KGZ, MDA, MLI, MMR, NER, NIC, TJK. IRN camp = IRN, IRQ, LBN, YEM. RWA camp = RWA, MOZ. No tile changed camp or direct patron.

Firmness (security), 05 → 06: locked 18 → 14, aligned 71 → 59, leaning 2 → 2, contested or no data 105 → 121 (see §3 for why).

Largest single military weights, 05 → 06: USA 0.529 → 0.338, CHN 0.085 → 0.150, RUS 0.049 → 0.077, GBR 0.018 → 0.061, FRA n/a → 0.058, IND 0.043 → 0.043. Cause: the projection weight (0.3) now applies because the table has 6 rows (USA 1.0, CHN 0.45, GBR 0.3, FRA 0.3, RUS 0.2, TUR 0.12; BB-06-G1 and later), above the rule minimum of 5 (`weights.csv` `min_projection_rows`). In edition 05 the single US row gave the whole 0.3 to the US.

### 2.2 Economic camps (alignment: customs union, currency, sanctions, FTA, payments, bloc; the EU as one camp)

| Camp | Tiles | GDP reach (share of world GDP) |
|---|---|---|
| EU | 42 | 18.6% |
| USA | 3 | 30.0% |
| RUS | 5 | 2.6% |
| ZAF | 4 | 0.4% |
| NONE (no alignment tie) | 142 | 48.5% |

EU camp = the 27 members (owner rule, locked) and 15 tiles of the CFA franc and Comorian franc zones through France (BEN, BFA, CAF, CIV, CMR, COG, COM, GAB, GNB, GNQ, MLI, NER, SEN, TCD, TGO; aligned). USA camp = USA, CAN, MEX (USMCA). RUS camp = RUS, ARM, BLR, KAZ, KGZ (EAEU, locked). ZAF camp = ZAF, LSO, NAM, SWZ (rand area). China has no economic camp in this view (see §6). No comparison with edition 05: that snapshot measured leverage under the name "economic".

Firmness (economic): locked 34, aligned 20, contested or no data 142.

### 2.3 Leverage (exposure, not alignment; goods trade only)

Finance, services and technology control are not measured yet. Who could hurt a tile most through its goods trade (2023 flows): energy, critical materials, technology inputs, food and fertiliser, export markets. One map per holder: `world_board/maps/leverage_{CHN,USA,EU,RUS}_06.svg`.

| Holder | Biggest leverage (tiles) | Second (tiles) | Third (tiles) | GDP reach (tiles where it is biggest) |
|---|---|---|---|---|
| CHN | 37 | 51 | 24 | 28.2% |
| EU | 29 | 10 | 13 | 32.5% |
| USA | 25 | 15 | 18 | 6.7% |
| RUS | 10 | 12 | 5 | 5.3% |

Other holders with the biggest leverage over a tile: ARE 11 tiles (0.7%), ZAF 6, SGP 5, IND 3 (second on 13, third on 17), CHL 2 (16.8%, because one of them is China itself; see §6), GBR 2 (2.2%), and 19 others with 1–2 tiles each. No leverage data: 38 tiles (3.4% of world GDP). Second and third places were computed in this stage with a one-off command over `tools.board.build.leverage()` (the snapshot stores only the top two). The CHN/USA/EU/RUS ranks are from the snapshot.

Indicative comparison with edition 05 (its "economic" view was leverage under older rules, with bloc chaining and EU members counted as one EU camp): CHN 62 tiles / 35.2% → 37 / 28.2%; USA 22 / 31.2% → 25 / 6.7%; EU 60 / 25.8% → 29 / 32.5%; RUS 7 / 2.9% → 10 / 5.3%. The difference comes from the method. EU members are now leverage tiles in their own right, holders are counted directly without bloc chaining, and the US tile's top holder (EU) moves the reach. **It is not a trend.**

Alignment and leverage differ, and the difference is the story: Japan, Australia, South Korea, Saudi Arabia, the UAE, Qatar and Singapore are in the US security camp and have no economic alignment camp, but China holds the biggest leverage over them (JPN and AUS locked). Hungary is in the EU economic camp, yet Russia holds the biggest leverage over it. The US itself is most exposed to the EU, and Canada and Mexico, US-aligned through the USMCA, have the US as their top leverage holder.

Net economic power (spec §3.2; stored top 20): highest TWN, CHL, RUS, CAN, MYS. The edition 05 caveat still applies: the formula measures exposure more than power (China and the EU rank lowest as large importers; Taiwan ranks high because it reports no imports in the data). Not a result to quote.

## 3. Shifts this edition

**No shift.** No tile changed direct patron or camp, and no change in `board_latest.json` is caused by a move. The 17 rows with a non-empty `change` (all security, all firmness) are labelled below.

### 3.1 Structural updates and rule changes (not shifts)

| Tile(s) | Change | Cause | Source of the new fact |
|---|---|---|---|
| SAU | firmness 2 → 0 (patron USA, US camp) | Structural update: BB-06-G2 recorded SAU, TUR and PAK as members of INS:MECCA_PACT (defence treaty, signed 07.08.2026). TUR gets a treaty tie of 40 against the US 44.25 (bases 25 + arms). Entry into force not confirmed (00_plan §3; Q-0188). | https://www.aljazeera.com/news/2026/8/7/turkiye-saudi-arabi-pakistan-sign-joint-defence-agreement-whats-in-it/ |
| PAK | firmness 2 → 0 (patron SAU, US camp) | Structural update: same Mecca pact record. TUR 41.75 (treaty + arms) is now above SAU 40, but by 4%, below the 20% change margin, so SAU stays patron and there is no challenger. CHN (arms 20) drops to third. | as above; INS:SAU_PAK_SMDA: https://mofa.gov.pk/press-releases/joint-statement-on-the-state-visit-of-prime-minister-of-the-islamic-republic-of-pakistan-muhammad-shehbaz-sharif-to-the-kingdom-of-saudi-arabia |
| GRC | firmness 2 → 3 (USA) | Structural update: US forces presence recorded by BB-06-G1 (port access, eucom.mil), which adds bases to the NATO treaty, so the tile is locked. | https://www.eucom.mil/article/42164/strategic-port-access-aids-support-to-ukraine-austin-tells-greek-defense-minister |
| UKR | firmness 2 → 0 (USA) | Structural update: UK training mission (observed 05.06.2026, recorded in the schema 4 migration of 04.12.2026, after the edition 05 build) gives GBR 10 points against the US 10.25 (arms share). | https://www.gov.uk/government/news/uk-led-operation-interflex-enters-new-phase-of-specialist-training-for-ukraine |
| BFA, NER | firmness 2 → 0 (RUS) | Structural update: the UCDP ingest of 08.12.2026 recorded the Sahel neighbours as forces present (MLI in BFA; NGA in NER), 25 points each, equal to the Russian presence. | https://ucdp.uu.se/conflict/13840 · https://ucdp.uu.se/conflict/13639 |
| CAF | firmness 2 → 0 (RUS) | Structural update: UCDP ingest recorded about 40 states as forces present in CAR (conflict 416), Burundi among them at 25 points, equal to Russia. | https://ucdp.uu.se/conflict/416 |
| MOZ | firmness 2 → 0 (RWA) | Structural update: UCDP ingest recorded Tanzanian forces (25), equal to Rwanda's. | https://ucdp.uu.se/conflict/14845 |
| IRQ | firmness 2 → 0 (IRN) | Structural update: UCDP ingest recorded the anti-IS coalition (FRA, GBR, USA) as present 2004–2025. The US presence was ended at 30.09.2026 by BB-06-G2 (CENTCOM). FRA 25 now equals IRN 25 (militias). | https://ucdp.uu.se/conflict/259 · https://www.centcom.mil/MEDIA/PUBLIC-RELEASES/Article/4614532/ |
| MMR, SOM, YEM | firmness 2 → 0 | Rule fix: split tiles are now contested (spec §2/§3.4), as flagged in edition 05 BU §5. | tools/board/build.py |
| USA, CHN, RUS, IRN, RWA | firmness 3 → 0, challenger "NONE" | **Tool artefact (bug), not a change.** A camp leader has no patron. The hysteresis branch keeps the old "patron" (itself, tie 0) and records NONE as a challenger, so the camp-leader rule (firmness 3) is skipped. In edition 07 the tool would log "USA->NONE (margin, 2 editions)" for each leader. See §5, item 1. | tools/board/build.py `compute()` |

### 3.2 Moves of the window and their effect

Moves dated 04.12–17.12.2026 (graph `moves`), plus two moves dated before the window but recorded after edition 05. None is flagged decisive.

| Move | Tile | Effect on the computed board | Sources |
|---|---|---|---|
| MV-20261205-02 Pakistani troops sent to Saudi Arabia under the 2025 defence agreement (dated 28.11, recorded 05.12) | SAU | Counted as a fact (FORCES_PRESENCE PAK→SAU) but no tie: PAK has less military weight than SAU, so it cannot be SAU's patron. | https://www.dawn.com/news/2047878/pakistani-troops-given-send-off-as-they-head-to-saudi-arabia-to-bolster-its-defence-ispr |
| MV-20261204-01 US aircraft destroyed an IRGC sea vessel laying mines in Hormuz (dated 29.11) | IRN | No change: force used, no tie indicator. | https://www.dvidshub.net/news/580363 · https://gulfnews.com/world/mena/us-strikes-iranian-sea-drone-in-strait-of-hormuz-over-alleged-mine-laying-attempt-1.500765588 |
| MV-20261206-01 Saudi-led air operation against the Houthis, 05.12 | YEM (HOUTHIS) | No change: force used; YEM stays IRN camp through the Houthis (split tile, contested). | https://www.arabnews.com/saudi-arabia/coalition-launches-military-operation-against-houthis-amid-escalating-hostilities-3015302 · https://www.middleeasteye.net/news/Houthis-strike-Saudi-Red-Sea-port-attacks-kingdom-infrastructure-escalate |
| MV-20261208-02 Houthi drone strike on Riyadh's Faisaliah Tower, 06.12 (answers MV-20261206-01) | SAU | No change: force used. | https://www.al-monitor.com/originals/2026/12/riyadhs-iconic-faisaliah-tower-struck-drone-houthi-attack · https://www.aa.com.tr/en/middle-east/saudi-led-coalition-says-it-intercepted-houthi-missile-targeting-riyadh-region/4151182 |
| MV-20261208-01 UK–Switzerland updated FTA signed, 07.12 | CHE, GBR | Not counted: signed, not in force. | https://www.gov.uk/government/news/pm-meeting-with-president-parmelin-of-the-swiss-confederation-7-december-2026 · https://www.aa.com.tr/en/europe/uk-switzerland-sign-updated-free-trade-agreement-in-london/4151190 |
| MV-06-G2-01 Israeli strikes on Hezbollah sites in the Bekaa, 14.12 | LBN | No change: force used; LBN stays IRN camp (Hezbollah presence). | https://www.aljazeera.com/news/2026/12/15/israel-strikes-lebanon-in-first-attack-under-new-eisenkot-government · https://thedefensepost.com/2026/12/15/israel-hezbollah-weapons-sites/ |
| MV-06-G1-02 EU European Peace Facility measures for Bosnia and Herzegovina and Montenegro (non-lethal), 15.12 | BIH, MNE | No change: non-lethal assistance is not a tie indicator (arms ties use SIPRI shares). | https://www.consilium.europa.eu/en/press/press-releases/2026/12/15/european-peace-facility-council-adopts-assistance-measures-for-bosnia-and-herzegovina-ghana-and-montenegro-worth-95-million/ |
| MV-06-G1-03 EU–India FTA signed, 16.12 | IND | Not counted: signed, provisional application and EP consent pending. On entry into force a bilateral FTA would give the EU an alignment tie on IND (IND has none now). | https://www.washingtontimes.com/news/2026/dec/16/india-eu-sign-mother-deals-build-trade-partnerships-away-united/ · https://www.business-standard.com/economy/news/india-belgium-strategic-partnership-modi-de-wever-mobility-investment-energy-126121601414_1.html |
| MV-06-G4-01 Japan–Taiwan Economic Framework Agreement signed, 16.12 | TWN | Not counted: signed via the two exchange associations, no tariff liberalisation; TWN has no alignment tie and no leverage data. | https://www.taipeitimes.com/News/front/archives/2026/12/17/2003869604 · https://www.aa.com.tr/en/asia-pacific/china-lodges-protest-over-signing-of-japan-taiwan-economic-framework-agreement/4162746 |
| MV-06-G1-01 EU 22nd sanctions package in force, 17.12 | RUS (GEO: Kulevi refinery delisted) | No change: sanctions are not a leverage channel and the graph holds no sanctions-regime memberships; RUS is a camp leader. | https://eur-lex.europa.eu/eli/reg/2026/2846/oj |
| MV-06-G1-04 EU anti-circumvention tool activated for Kyrgyz crypto providers, 17.12 | KGZ | No change: no finance channel; KGZ stays RUS camp, locked (EAEU). | https://eur-lex.europa.eu/eli/reg/2026/2846/oj · https://thediplomat.com/2026/12/the-eu-activates-crypto-anti-circumvention-tool-for-kyrgyzstan/ |

`tools.graph responses`: MV-20261208-02 answers MV-20261206-01 (Saudi–Houthi exchange). No other chain in the window.

### 3.3 Challengers (first edition of a possible two-edition change)

Tiles with no patron in edition 05 that now have a top tie are held at NONE by the hysteresis rule and get a challenger (streak 1). If the data stay the same, they take that patron in edition 07 with no move behind it: CMR→NGA, COD→IDN, CYP→GBR, HTI→KEN, LBY→RUS, NGA→USA, OMN→GBR, SYR→USA. All come from structural data (UCDP ingest, BB-06). Several are doubtful, see §5.

## 4. Swing board

By the definition of spec §2 (firmness ≤ 1 on security or economic alignment, or a challenger), 165 tiles qualify. 85 of them have neither a security nor an economic patron, and the economic alignment view alone puts 142 tiles at firmness 0 for lack of data. Tiles with data and firmness ≤ 1: security 20 (BFA, BRA, CAF, DJI, IRQ, MMR, MOZ, NER, PAK, PRK, SAU, SGP, SOM, UKR, YEM, plus the five camp leaders through the artefact in §3.1). Economic alignment: none. Leverage: 60 tiles, among them GBR, TUR, BRA, GEO, MNG, KHM, ISR, EGY, AZE.

The 10 most likely to move next (ASSESSMENT; the order is a judgement, not a probability):

1. **SAU (security, contested: USA 44.25, TUR 40).** Türkiye is gaining through the Mecca Joint Defence Agreement. The Saudi–Houthi exchange of 05–06.12 shows the kingdom under fire with US forces present. Deciding move: confirmed entry into force of the Mecca pact, or a change in the US basing in the kingdom.
2. **PAK (security, contested: TUR 41.75, SAU 40; CHN third through arms).** Türkiye is gaining through the same pact and its arms sales. Saudi Arabia is anchored by the troops Pakistan sent in late November. Deciding move: entry into force of the Mecca pact, or a further TUR arms delivery that lifts Türkiye's lead over the 20% margin.
3. **PRK (security, contested: CHN 40 = RUS 40).** Russia is gaining through the 2024 mutual assistance treaty and military cooperation. Deciding move: a verified Russian deployment or base on DPRK soil, or an arms transfer that the arms rows can record.
4. **IRQ (security, contested: IRN 25 militias, FRA 25).** Iran is gaining relatively since the US presence was ended (30.09.2026, CENTCOM). Deciding move: a new US–Iraq security agreement or deployment, or a law integrating or disbanding the militias.
5. **LBY (security, no patron; RUS challenger).** Russia is gaining through its presence in the east (BB-06-G2). Deciding move: a Russian presence or a defence agreement with the authority in Tripoli, or a Turkish deployment recorded on the Tripoli side. Without either, the tool will give LBY to Russia in edition 07 by hysteresis; §5 explains why that would be wrong.
6. **UKR (security, contested: USA 10.25, GBR 10).** The UK is gaining through its training mission. Deciding move: a European reassurance force deployed, or a bilateral treaty with a defence clause in force.
7. **IND (economic, no alignment tie; leverage CHN, aligned).** The EU is gaining through the FTA signed on 16.12.2026 (MV-06-G1-03). Deciding move: provisional application or entry into force, which would make the EU India's only alignment tie.
8. **DJI (security, contested: USA 25 = CHN 25; leverage ETH ≈ SAU).** Neither is gaining in the window; France, Italy and Japan have bases that count only as direct patrons. Deciding move: a base lease ended, extended or expanded.
9. **GEO (leverage contested: EU 0.279, RUS 0.266; no security or alignment patron).** Russia is gaining on trade and energy, and the EU's 22nd package delisted Georgia's Kulevi refinery (MV-06-G1-01). Deciding move: an EU trade or visa measure against Georgia, or a long-term Russian supply contract.
10. **TWN (economic: no alignment tie, no leverage data).** Japan is gaining through the Economic Framework Agreement of 16.12.2026 (MV-06-G4-01). Deciding move: its entry into force or a follow-on agreement with tariff content; a Chinese trade measure in response.

Close behind: SOM (split; TUR 35, USA 25), MNG (leverage CHN 0.873 ≈ RUS 0.862), KHM (leverage VNM = CHN 0.392), TUR (leverage RUS 0.195, EU 0.168, CHN 0.165), ARM (security RUS through the Gyumri base only, CSTO role suspended; TRIPP), SYR (USA challenger), BRA and SGP (security leaning).

## 5. Plausibility check (never changed by hand; input for the next BB or the quarterly review)

| # | Tile(s) | Computed | Why it looks wrong | Likely fix (inputs or rules) |
|---|---|---|---|---|
| 1 | USA, CHN, RUS, IRN, RWA | firmness 0, challenger NONE | Camp leaders lost firmness 3 through the hysteresis branch (previous patron = itself, current candidate = NONE). In edition 07 the tool would log "X->NONE (margin, 2 editions)" for every leader. | Tool fix in `tools/board/build.py` `compute()`: apply the camp-leader rule before hysteresis, or skip hysteresis when the candidate is NONE (approved proposal or quarterly review). |
| 2 | SAU, PAK (and TUR) | TUR treaty tie of 40 on SAU and PAK | The Mecca pact is recorded from signature (07.08.2026), while entry into force is unconfirmed (00_plan; edition 05 BU did not count it for that reason). The graph also holds two instrument nodes for the 2025 Saudi–Pakistan treaty (INS:PAK_SAU_2025 and INS:SAU_PAK_SMDA), counted once per pair, so there are no double points. | Verify entry into force; if not in force, a retract or valid_from correction through a claim; merge the duplicate instrument node. |
| 3 | CAF, SOM, COD, HTI, CMR, NGA, BFA, NER, MOZ, IRQ, SYR | UCDP "secondary warring parties" count as bases (25 points) | UN and AU mission contributors and coalition partners are recorded as FORCES_PRESENCE. In CAR about 40 states appear; COD gets Indonesia as challenger and HTI Kenya. Peacekeeping contingents and coalition members are not patron ties. The rows run to 31.12.2025 (last UCDP year). | Rule: a separate relation type or role for mission contingents and coalition partners that carries no security points; or the ingest maps UCDP secondary parties to a non-tie type. |
| 4 | LBY | security NONE, challenger RUS | Russia's presence is in the east (Haftar-held territory). Spec §2: the tile takes the camp of the authority holding the capital, and the competing authority's patron is a secondary tie. In edition 07 hysteresis would make RUS the patron of LBY. | Record the Russian presence against the eastern authority or territory; tool support for split-tile secondary ties. |
| 5 | SYR | security NONE, challenger USA | From the UCDP anti-IS coalition rows (2013–2025) only; the current US presence in Syria was not verified in this stage. | Verify US and Turkish presence at the state date (stage BB or G). |
| 6 | IRQ | patron IRN, FRA second | French presence from the same UCDP coalition rows, not re-checked after the US exit of 30.09.2026. | Verify; see item 3. |
| 7 | CYP | security NONE, challenger GBR | The UK Sovereign Base Areas are British territory, not a presence by invitation in Cyprus, an EU member outside NATO. | Rule for sovereign enclaves (as with Guantánamo, item 8). |
| 8 | CUB, MDA | security USA (CUB), RUS (MDA) through bases | Carried over from edition 05: bases held against the host's will. | Rule decision (edition 05 §5), still open. |
| 9 | BIH | security NONE | EUFOR Althea presence (recorded 09.12) gives no tie: the EU has no military weight on the security dimension (not a tile). | Rule decision: the EU as a security player or its missions credited to their contributors. |
| 10 | Economic alignment, CHN | China has no alignment camp; 142 tiles have no tie | Only 3 FTA instruments have memberships; RCEP, China–ASEAN FTA 3.0 and other blocs are multilateral without a lead (no ties by rule); 25 sanctions-regime nodes have no memberships; CPTPP memberships are pending (see §6). | Curate FTA and sanctions memberships; decide leads for RCEP, ACFTA, CPTPP, Mercosur (quarterly review). |
| 11 | CHN (leverage) | top holder CHL (0.382), then TWN, KOR | Chile as the player that could hurt China most comes from copper in the critical-materials and market channels of 2023 flows, with world-supply concentration switched off. It also inflates CHL's GDP reach (16.8%). | Quarterly review: switch the concentration term on, or a size floor for holders over large economies. |
| 12 | FRA, HUN, EST, BGR (leverage RUS); ESP (GBR 0.674); NLD (CAN); IRQ (THA) | EU members' and thin-data tiles' top holders | 2023 flows (Russian LNG, oil and products) and re-export hubs; Spain→UK and Iraq→Thailand look like data or re-export artefacts. | Check the inputs; supplier-of-origin correction (edition 05 §5); refresh trade flows. |
| 13 | DJI (leverage ETH ≈ SAU), KHM (VNM = CHN) | contested leverage | Transit and re-export economies (edition 05 §5, unchanged). | As item 12. |
| 14 | PAK | bloc USA through SAU | Carried over from edition 05: bloc chaining through a regional patron that has treaties with both camps. | Quarterly review. |
| 15 | SGP | security DEU (arms) → US camp, leaning | Carried over; US facilities access not recorded. | Curated presence fact. |
| 16 | JPN, AUS (leverage CHN locked) | locked under China | Exposure, not alignment; finance and services channels missing (edition 05 §5). | Finance channel. |

## 6. Data gaps

- **Pending claims (13), not decided at this stage.** `tools.graph promote` returned "0 promoted, 0 rejected" because the evidence check could not reach their sources (Unreachable: the claims stay pending for the next promote). Of this edition's sweep: CPTPP memberships of AUS, BRN, JPN, MYS, NZL, SGP, VNM (C-000491–497, dfat.gov.au), the EGY government (C-000336), the RUS power-projection measure (C-000211). From the daily refresh in the window: governments of AND, ARM, BGD, BTN (C-000026, -041, -087, -138). The board was built without them. The CPTPP rows would add alignment ties for seven tiles if the instrument gets a lead or counts as an FTA tie.
- **Security ties:** 103 of 196 tiles have no security patron. Arms shares cover the 40 largest recipients (SIPRI, March 2026).
- **Economic alignment:** 142 tiles have no alignment tie (see §5 item 10).
- **Leverage:** 38 tiles have no data (incl. TWN, BLR, CUB, VEN, PRK, SYR, LBY, YEM, SDN). The flows are from 2023, and the Comtrade refresh was skipped in BB G5 (no key). Finance, services and technology control are not measured, so the finance moves of the window (EU 22nd package, KGZ crypto tool) cannot enter the board.
- **Power projection:** 6 rows. The RUS value pending in C-000211 is a re-filed claim; a RUS row is already in the table.
- **Moves coverage:** the MS sweeps G2–G5 were partial (no primary-source checks on locked tiles; see MS_moves_G1–G5). The GDELT event dyads were missing for 04–17.12 (harvester source failing).
- **Comparison and momentum:** two snapshots only. The economic and leverage views cannot be compared with edition 05 (different rules), and the 6-month momentum of spec §4 cannot be computed yet.
- **Tool:** `tools.graph changes` still crashes on the retracted move MV-20261204-02 (AUTOPILOT_INBOX.md, stage 00); this stage read the moves from the graph index instead.
