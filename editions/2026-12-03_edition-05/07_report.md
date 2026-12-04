# The World Board — edition 05

Framework 3.0.0 · methodology v2.0 · commit d9e91eb · models: claude-opus-5-5, claude-sonnet-5-5 · moves: 14 · tiles: 196

**Edition 05** · State date: **03.12.2026** · Moves window: 16.11–03.12.2026 · First World Board edition (first board snapshot; no earlier snapshot to compare with) · Forecasts frozen in commit 1c23509 (04.12.2026) · Report written 04.12.2026.

## 1. The board in one paragraph

ASSESSMENT. The strongest pressure of the fortnight was Australia closing the South Pacific security space. In three days, Australia and Solomon Islands signed a treaty that names Australia the primary security partner and bars foreign bases (25.11.2026, MV-05-G4-03, not yet in force). Fiji's mutual-defence treaty with Australia entered into force (26.11.2026, MV-05-G4-01). So did Vanuatu's Nakamal Agreement (27.11.2026, MV-05-G4-02). Fiji is the only tile where a move of the window changed a computed tie: it enters the US security camp through Australia (aligned). The military weight involved is small. The shift is in access: once the Solomon treaty enters into force, the one Pacific tile where China holds a security pact (2022) gains an Australian tie, and the bar on foreign bases rules out a Chinese base. The baseline around it stays split. The US camp holds 70 tiles and 74.3% of world military weight on security. The China camp holds the top leverage over 62 tiles and 35.2% of world GDP on the economy. Fiji follows the same pattern: US camp on security, China camp on the economy.

## 2. Maps

![Security camps, edition 05](maps/security_05.svg)

![Economic camps, edition 05](maps/economic_05.svg)

Source: `world_board/board_latest.json`, snapshot of edition 05 (computed 04.12.2026). The column "change since previous edition" reads n/a, because this is the first snapshot. Shares are a floor for every camp: 103 tiles have no security patron, and 38 tiles have no leverage data.

**Security: share of world military weight and tiles**

| Camp | Tiles | Share of world military weight | Change since previous edition |
|---|---|---|---|
| USA | 70 | 74.3% | n/a (first snapshot) |
| CHN | 4 | 9.9% | n/a |
| RUS | 13 | 5.5% | n/a |
| IRN | 4 | 0.9% | n/a |
| RWA | 2 | 0.03% | n/a |
| NONE (no patron or no data) | 103 | 9.4% | n/a |

**Economy: leverage reach (share of world GDP whose top leverage holder is in the camp) and tiles**

| Camp | Tiles | Leverage reach | Change since previous edition |
|---|---|---|---|
| CHN | 62 | 35.2% | n/a (first snapshot) |
| USA | 22 | 31.2% | n/a |
| EU | 60 | 25.8% | n/a |
| IND | 5 | 3.4% | n/a |
| RUS | 7 | 2.9% | n/a |
| ETH | 2 | 0.1% | n/a |
| NONE (no data) | 38 | 1.3% | n/a |

Net economic power of the leading players (leverage × share of world GDP): USA +0.105, RUS +0.047, IND +0.015, EU −0.144, CHN −0.215. ASSESSMENT: as computed, this measures exposure more than power. Large importers rank last. It is not a result to quote (Annex C).

## 3. Shifts

**No tile shifted.** No earlier snapshot exists, so no tile can change patron or firmness in this edition, and no move of the window is decisive (`world_board/moves.csv`, all 14 rows `decisive = N`). The one move that already changed a computed tie (Fiji, section 1) is part of the baseline, not a shift.

**Strongest pending pressure: the Mecca Joint Defence Agreement (Saudi Arabia, Pakistan, Türkiye).** Türkiye's presidential decision ratifying the pact was published in its Official Gazette on 27.11.2026 ([Hürriyet Daily News](https://www.hurriyetdailynews.com/erdogan-signs-mecca-pact-completes-turkiyes-approval-229912), [The Defense Post, 28.11.2026](https://thedefensepost.com/2026/11/28/turkey-mecca-defense-pact/); MV-05-G2-04). Pakistan's Foreign Office announced on 23.10.2026 that Pakistan and Saudi Arabia had completed ratification ([Hürriyet Daily News](https://www.hurriyetdailynews.com/pakistan-ratifies-defense-pact-with-turkiye-saudi-arabia-228538)). The pact enters into force when the last instrument of ratification is deposited with its secretariat. No source confirmed the deposit by 04.12.2026.
- Old and new state: TUR security patron USA (NATO treaty, 40 points; no US base row recorded), aligned. On entry into force, SAU and PAK treaty ties of 40 points each would be added on the TUR tile.
- ASSESSMENT: the bloc stays US, because Saudi Arabia and Pakistan are themselves in the US camp through Saudi Arabia's ties. But Türkiye's direct patron would become contested between the US and a Gulf–South Asian pact. That would be the first case where a regional treaty bloc matches NATO on a NATO tile. It is also a plausibility issue for the rules (Annex C).

## 4. Swing board

By the definition of methodology v2.0 §2, 136 tiles qualify. 87 of them qualify only because they have no tie data. The 10 most likely to move next are listed below. ASSESSMENT: the order is a judgement, not a probability.

| # | Tile (dimension, state now) | Player gaining | Lever | Decisive move to watch |
|---|---|---|---|---|
| 1 | PRK (security, contested CHN/RUS at equal treaty points) | RUS | 2024 mutual-assistance treaty, military cooperation | Verified Russian base or deployment on DPRK soil, or a confirmed arms delivery |
| 2 | TUR, PAK (security; US camp) | SAU (Mecca pact) | Mutual-defence treaty ratified by TUR (Official Gazette) and PAK; SAU ratification per Pakistan's Foreign Office only | Deposit of the last instrument of ratification |
| 3 | DJI (security contested USA/CHN; economy contested ETH/IND) | USA or CHN | Bases of equal points | A base lease ended, extended or expanded, or a defence agreement |
| 4 | SLB (security, no patron) | AUS | Treaty signed 25.11.2026 (primary security partner, no foreign bases) | Entry into force, or end of the 2022 China–Solomon security agreement |
| 5 | ARM (security RUS, aligned; economy RUS, aligned) | USA | TRIPP transit concession, works started 23.11.2026 | Formal CSTO withdrawal or closure of the Russian base at Gyumri |
| 6 | AZE (security TUR → US camp; economy EU, leaning) | USA | Section 907 determination 01.12.2026 | First US arms contract or delivery; on the economy, a long-term gas contract with the EU or Russia |
| 7 | MDG (security no patron; economy contested OMN/IND) | USA | ACSA logistics agreement 17.11.2026 | US or Russian presence (trainers, base access), or a finance or concession deal |
| 8 | KHM (security CHN; economy contested VNM/CHN) | CHN | China–ASEAN FTA 3.0 in force 01.12.2026; curated base tie | Trade data showing the upgrade, a new concession, or a verified permanent PLA presence |
| 9 | MNG (economy contested CHN/RUS) | CHN; RUS | Mineral exports and transit (CHN); fuel supply (RUS) | Long-term fuel supply or pipeline transit contract |
| 10 | GEO (economy contested EU/RUS; security no patron) | RUS | Trade and energy | An EU trade measure against Georgia (preferences or visa-free regime) or a new Russian supply deal |

Close behind: TUR (economy contested EU/CHN), CHL and PER (economy CHN/USA), EGY (economy RUS/EU), LBY (split, no data), SGP (security leaning).

## 5. Forecasts

**New board forecasts.** These are the official forecasts, run AGG_RT, dated 04.12.2026, frozen in commit 1c23509. All are new, so no change can be shown. The persistence baseline is 0.10 for each question. Criteria are in `registry/questions.csv`.

| ID | Question | p | Deadline | One-line reason |
|---|---|---|---|---|
| Q-0187 | Will the Australia–Solomon Islands Treaty signed on 25.11.2026 enter into force? | 0.60 | 30.06.2027 | The Fiji and Vanuatu treaties each took about five months from signature to entry into force. The prime minister says parliament backs it. Honiara's no-confidence record and Chinese pressure could delay it. |
| Q-0188 | Will the Mecca Joint Defence Agreement (SAU, PAK, TUR) enter into force? | 0.78 | 30.06.2027 | The parties say all three ratifications are complete. Only the deposit remains, a step they control. The main risk is that no source confirms the deposit. |
| Q-0189 | Will Armenia formally notify its withdrawal from the CSTO? | 0.22 | 31.12.2027 | The freeze and the loss of voting rights are signals. The formal notice has been withheld for nearly three years. Armenia's EAEU membership and the Gyumri base make an exit costly. |
| Q-0190 | Will a Russian naval logistics facility in Sudan be established (agreement in force or personnel stationed)? | 0.08 | 31.12.2027 | The agreement has been unratified for six years. Sudan is at war and has no legislature. The latest talks offered an economic zone, not a base. |
| Q-0191 | Will the sale of Gazprom Neft's controlling stake in NIS be completed? | 0.35 | 30.06.2027 | All parties say they want the deal. But OFAC has licensed only preparatory steps (to 28.02.2027), and the deal is about 8 months behind plan. |
| Q-0192 | Will a formed European unit (≥100) or a force HQ deploy in Ukraine under a multinational force? | 0.12 | 31.12.2027 | Deployment depends on a ceasefire, and none was found by early December 2026. Moscow rejects NATO-country troops. |
| Q-0193 | Will Mali's direct security patron stop being Russia through moves? | 0.13 | 31.12.2027 | Africa Corps is the only tie. Russian exits from African client states have followed regime collapse, and Bamako has no other patron. |
| Q-0194 | Will the US and Azerbaijan sign a contract for, or the US deliver, major defence articles? | 0.25 | 31.12.2027 | The legal bar fell on 01.12.2026. FMS cases usually take a year or more, and Congress can slow notifications. |

**Resolutions this edition** (v1.0 questions; stage 01, 03.12.2026). No board question has been resolved yet.

| ID | Question | Outcome | Last official forecast | Scored? |
|---|---|---|---|---|
| Q-0126 | EIA Brent spot for 30.11.2026 above 90.00 USD/bbl | YES (99.13 USD/bbl, [FRED DCOILBRENTEU](https://fred.stlouisfed.org/data/DCOILBRENTEU.txt), read 03.12.2026) | 0.843 (edition 04, dated 01.12.2026) | No: the forecast is dated after the resolution date, so it is left out |
| Q-0145 | Euro-area flash HICP for November 2026 at 4.0% or higher | NO (3.7%, [Eurostat flash, 01.12.2026](https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/PRC_HICP_FPD/M.RCH_A.TOTAL.FLS.EA?format=SDMX-CSV&lastNObservations=3)) | 0.010 (edition 04) | Yes, a hit |

**Headline score** (`01_scores.md`, v1.x cohort): 88 resolved and scored questions (109 forecasts). The official forecast scores Brier 0.177 against 0.384 for the status quo, BSS 0.538 (90% interval 0.425–0.629). On the closed cohort (deadline passed), BSS is 0.480. **Misses:** the forecasts lean towards NO. The mean forecast is 0.41 against a YES rate of 0.53, and the gap is widest for horizons up to 100 days (0.43 against 0.65). The weakest clusters are Panama (Brier 0.367, N 2), the Iran war (0.316, N 5), Bab el-Mandeb (0.308, N 4) and EU energy (0.301, N 7). These figures are indicative below 30 questions. The three questions with horizons over 100 days scored 0.336. No v1.1 or v2.0 question has been resolved yet.

## 6. What does not count

Statements of the window that changed nothing on the board:

- **26.11.2026, Armenia.** The prime minister said Armenia will take over border guarding from Russia's FSB "in the coming years". He gave no timetable and named no document ([Hürriyet Daily News, 27.11.2026](https://www.hurriyetdailynews.com/armenia-plans-to-replace-russian-border-guards-says-pashinyan-229899)). ARM stays RUS on security, aligned, and the Russian base is unchanged.
- **27.11.2026, Türkiye–Russia.** Russia's deputy prime minister said Gazprom and BOTAŞ had extended their gas contract by three years at "the same volumes". Neither report gives the contracted annual volume (pipeline supply was 21 bcm in 2025), and no statement from BOTAŞ or the Turkish ministry was found ([Interfax](https://interfax.com/newsroom/top-stories/120061/), [Türkiye Today](https://www.turkiyetoday.com/business/gazprom-botas-extend-russian-gas-supply-deal-by-3-years-3233338)). It becomes a supply-deal move only when the Turkish side confirms it.
- **29.11.2026, Gaza.** Israel's security cabinet approved a "pilot" International Stabilization Force, and the Board of Peace said Israel had signed the status of forces agreement. No troops had entered Gaza by 03.12.2026 ([Al-Monitor](https://www.al-monitor.com/originals/2026/11/israel-approves-limited-international-stabilization-force-mission-enter-gaza)).
- **01.12.2026, US–Azerbaijan.** The two countries signed a Comprehensive Strategic Partnership Charter and MoUs on AI, critical minerals and civil nuclear energy. The reporting shows no defence clause ([Euronews](https://www.euronews.com/2026/12/01/trump-and-aliyev-sign-strategic-charter-as-us-ends-34-year-restrictions-on-azerbaijan)). The move that counts is the Section 907 determination of the same day, and it adds no tie until a contract or delivery follows.

---

## Annex A: full board table

Snapshot of edition 05 from `world_board/board.csv` (196 tiles × 2 dimensions). Patron = direct patron. Bloc = top-level bloc. Firmness: 3 locked, 2 aligned, 1 leaning, 0 contested or no data. Margin = top tie ÷ second tie ("—" = no second tie). NONE = no patron or no data. The table is computed and was not changed by hand. For results that look wrong, see Annex C and `BU_board.md` §5.

| Tile | Name | Security patron | Security bloc | Sec. firmness | Sec. margin | Economic patron | Economic bloc | Eco. firmness | Eco. margin |
|---|---|---|---|---|---|---|---|---|---|
| AFG | Afghanistan | NONE | NONE | 0 | — | NONE | NONE | 0 | — |
| AGO | Angola | NONE | NONE | 0 | — | EU | EU | 1 | 1.374 |
| ALB | Albania | USA | USA | 2 | — | EU | EU | 2 | 1.733 |
| AND | Andorra | NONE | NONE | 0 | — | EU | EU | 3 | 44.622 |
| ARE | United Arab Emirates | USA | USA | 2 | 7.889 | CHN | CHN | 2 | 2.929 |
| ARG | Argentina | USA | USA | 2 | — | CHN | CHN | 1 | 1.442 |
| ARM | Armenia | RUS | RUS | 2 | — | RUS | RUS | 2 | 1.533 |
| ATG | Antigua and Barbuda | NONE | NONE | 0 | — | USA | USA | 3 | 6.723 |
| AUS | Australia | USA | USA | 3 | 106.25 | CHN | CHN | 3 | 4.887 |
| AUT | Austria | NONE | NONE | 0 | — | EU | EU | 3 | — |
| AZE | Azerbaijan | TUR | USA | 2 | — | EU | EU | 1 | 1.225 |
| BDI | Burundi | NONE | NONE | 0 | — | ARE | CHN | 1 | 1.464 |
| BEL | Belgium | USA | USA | 2 | 6.688 | EU | EU | 3 | — |
| BEN | Benin | NONE | NONE | 0 | — | IND | IND | 3 | 3.904 |
| BFA | Burkina Faso | RUS | RUS | 2 | — | EU | EU | 1 | 1.296 |
| BGD | Bangladesh | NONE | NONE | 0 | — | NONE | NONE | 0 | — |
| BGR | Bulgaria | USA | USA | 2 | — | EU | EU | 3 | — |
| BHR | Bahrain | USA | USA | 2 | 465.0 | CHN | CHN | 3 | 4.987 |
| BHS | Bahamas, The | NONE | NONE | 0 | — | USA | USA | 3 | 63.033 |
| BIH | Bosnia and Herzegovina | NONE | NONE | 0 | — | EU | EU | 3 | 3.394 |
| BLR | Belarus | RUS | RUS | 3 | 3600.0 | NONE | NONE | 0 | — |
| BLZ | Belize | NONE | NONE | 0 | — | USA | USA | 3 | 3.525 |
| BOL | Bolivia | NONE | NONE | 0 | — | CHL | CHN | 0 | 1.16 |
| BRA | Brazil | USA | USA | 1 | 1.29 | CHN | CHN | 2 | 2.537 |
| BRB | Barbados | NONE | NONE | 0 | — | TTO | USA | 2 | 2.023 |
| BRN | Brunei Darussalam | NONE | NONE | 0 | — | MYS | CHN | 1 | 1.464 |
| BTN | Bhutan | NONE | NONE | 0 | — | IND | IND | 3 | 4.298 |
| BWA | Botswana | NONE | NONE | 0 | — | ZAF | CHN | 3 | 8.083 |
| CAF | Central African Republic | RUS | RUS | 2 | — | CMR | EU | 1 | 1.318 |
| CAN | Canada | USA | USA | 2 | — | USA | USA | 3 | 3.402 |
| CHE | Switzerland | NONE | NONE | 0 | — | EU | EU | 3 | 3.541 |
| CHL | Chile | NONE | NONE | 0 | — | CHN | CHN | 0 | 1.113 |
| CHN | China | CHN | CHN | 3 | — | CHN | CHN | 3 | — |
| CIV | Cote d'Ivoire | FRA | USA | 2 | — | NGA | EU | 0 | 1.165 |
| CMR | Cameroon | NONE | NONE | 0 | — | EU | EU | 2 | 1.61 |
| COD | Congo, Dem. Rep. | NONE | NONE | 0 | — | CHN | CHN | 0 | 1.03 |
| COG | Congo, Rep. | NONE | NONE | 0 | — | CHN | CHN | 2 | 2.422 |
| COL | Colombia | USA | USA | 2 | — | USA | USA | 1 | 1.474 |
| COM | Comoros | NONE | NONE | 0 | — | PAK | CHN | 2 | 1.911 |
| CPV | Cabo Verde | NONE | NONE | 0 | — | EU | EU | 3 | 3.059 |
| CRI | Costa Rica | NONE | NONE | 0 | — | USA | USA | 3 | 7.443 |
| CUB | Cuba | USA | USA | 2 | — | NONE | NONE | 0 | — |
| CYP | Cyprus | NONE | NONE | 0 | — | EU | EU | 3 | — |
| CZE | Czechia | USA | USA | 2 | — | EU | EU | 3 | — |
| DEU | Germany | USA | USA | 3 | — | EU | EU | 3 | — |
| DJI | Djibouti | USA | USA | 0 | 1.0 | ETH | ETH | 0 | 1.009 |
| DMA | Dominica | NONE | NONE | 0 | — | USA | USA | 2 | 2.223 |
| DNK | Denmark | USA | USA | 2 | 37.812 | EU | EU | 3 | — |
| DOM | Dominican Republic | NONE | NONE | 0 | — | USA | USA | 3 | 3.735 |
| DZA | Algeria | NONE | NONE | 0 | 1.444 | NONE | NONE | 0 | — |
| ECU | Ecuador | NONE | NONE | 0 | — | USA | USA | 2 | 1.976 |
| EGY | Egypt, Arab Rep. | USA | USA | 2 | 2.051 | RUS | RUS | 0 | 1.136 |
| ERI | Eritrea | NONE | NONE | 0 | — | NONE | NONE | 0 | — |
| ESP | Spain | USA | USA | 3 | 33.956 | EU | EU | 3 | — |
| EST | Estonia | USA | USA | 2 | — | EU | EU | 3 | — |
| ETH | Ethiopia | NONE | NONE | 0 | — | ETH | ETH | 3 | — |
| FIN | Finland | USA | USA | 2 | — | EU | EU | 3 | — |
| FJI | Fiji | AUS | USA | 2 | — | SGP | CHN | 2 | 1.868 |
| FRA | France | USA | USA | 2 | — | EU | EU | 3 | — |
| FSM | Micronesia, Fed. Sts. | USA | USA | 2 | — | NONE | NONE | 0 | — |
| GAB | Gabon | FRA | USA | 2 | — | EU | EU | 2 | 1.686 |
| GBR | United Kingdom | USA | USA | 3 | — | EU | EU | 1 | 1.26 |
| GEO | Georgia | NONE | NONE | 0 | — | EU | EU | 0 | 1.051 |
| GHA | Ghana | NONE | NONE | 0 | — | EU | EU | 2 | 2.393 |
| GIN | Guinea | NONE | NONE | 0 | — | NONE | NONE | 0 | — |
| GMB | Gambia, The | NONE | NONE | 0 | — | EU | EU | 0 | 1.016 |
| GNB | Guinea-Bissau | NONE | NONE | 0 | — | NONE | NONE | 0 | — |
| GNQ | Equatorial Guinea | NONE | NONE | 0 | — | NONE | NONE | 0 | — |
| GRC | Greece | USA | USA | 2 | 2.603 | EU | EU | 3 | — |
| GRD | Grenada | NONE | NONE | 0 | — | USA | USA | 3 | 4.806 |
| GTM | Guatemala | NONE | NONE | 0 | — | USA | USA | 2 | 2.872 |
| GUY | Guyana | NONE | NONE | 0 | — | USA | USA | 2 | 2.68 |
| HND | Honduras | USA | USA | 2 | — | USA | USA | 3 | 6.121 |
| HRV | Croatia | USA | USA | 2 | — | EU | EU | 3 | — |
| HTI | Haiti | NONE | NONE | 0 | — | NONE | NONE | 0 | — |
| HUN | Hungary | USA | USA | 2 | 4.093 | EU | EU | 3 | — |
| IDN | Indonesia | NONE | NONE | 0 | 1.143 | CHN | CHN | 3 | 5.651 |
| IND | India | NONE | NONE | 0 | — | IND | IND | 3 | — |
| IRL | Ireland | NONE | NONE | 0 | — | EU | EU | 3 | — |
| IRN | Iran, Islamic Rep. | IRN | IRN | 3 | — | CHN | CHN | 3 | 3.474 |
| IRQ | Iraq | IRN | IRN | 2 | — | THA | CHN | 2 | 1.909 |
| ISL | Iceland | USA | USA | 2 | — | EU | EU | 2 | 1.9 |
| ISR | Israel | USA | USA | 2 | — | CHN | CHN | 1 | 1.303 |
| ITA | Italy | USA | USA | 3 | — | EU | EU | 3 | — |
| JAM | Jamaica | NONE | NONE | 0 | — | USA | USA | 3 | 7.126 |
| JOR | Jordan | USA | USA | 2 | — | SAU | CHN | 0 | 1.056 |
| JPN | Japan | USA | USA | 3 | — | CHN | CHN | 3 | 3.634 |
| KAZ | Kazakhstan | RUS | RUS | 2 | 30.759 | RUS | RUS | 2 | 1.603 |
| KEN | Kenya | USA | USA | 2 | — | ARE | CHN | 0 | 1.193 |
| KGZ | Kyrgyz Republic | RUS | RUS | 3 | — | RUS | RUS | 2 | 1.703 |
| KHM | Cambodia | CHN | CHN | 2 | — | VNM | CHN | 0 | 1.023 |
| KIR | Kiribati | NONE | NONE | 0 | — | NONE | NONE | 0 | — |
| KNA | St. Kitts and Nevis | NONE | NONE | 0 | — | NONE | NONE | 0 | — |
| KOR | Korea, Rep. | USA | USA | 3 | — | CHN | CHN | 2 | 2.81 |
| KWT | Kuwait | USA | USA | 2 | 7.806 | CHN | CHN | 3 | 3.14 |
| LAO | Lao PDR | NONE | NONE | 0 | — | THA | CHN | 2 | 1.759 |
| LBN | Lebanon | IRN | IRN | 2 | — | EU | EU | 1 | 1.286 |
| LBR | Liberia | NONE | NONE | 0 | — | CIV | EU | 1 | 1.366 |
| LBY | Libya | NONE | NONE | 0 | — | NONE | NONE | 0 | — |
| LCA | St. Lucia | NONE | NONE | 0 | — | NONE | NONE | 0 | — |
| LIE | Liechtenstein | NONE | NONE | 0 | — | NONE | NONE | 0 | — |
| LKA | Sri Lanka | NONE | NONE | 0 | — | ARE | CHN | 1 | 1.285 |
| LSO | Lesotho | NONE | NONE | 0 | — | ZAF | CHN | 3 | 12.68 |
| LTU | Lithuania | USA | USA | 2 | — | EU | EU | 3 | — |
| LUX | Luxembourg | USA | USA | 2 | — | EU | EU | 3 | — |
| LVA | Latvia | USA | USA | 2 | — | EU | EU | 3 | — |
| MAR | Morocco | USA | USA | 2 | 5.833 | EU | EU | 3 | 4.286 |
| MCO | Monaco | NONE | NONE | 0 | — | NONE | NONE | 0 | — |
| MDA | Moldova | RUS | RUS | 2 | — | EU | EU | 2 | 2.687 |
| MDG | Madagascar | NONE | NONE | 0 | — | OMN | CHN | 0 | 1.018 |
| MDV | Maldives | NONE | NONE | 0 | — | OMN | CHN | 2 | 2.683 |
| MEX | Mexico | NONE | NONE | 0 | — | USA | USA | 2 | 2.589 |
| MHL | Marshall Islands | USA | USA | 2 | — | NONE | NONE | 0 | — |
| MKD | North Macedonia | USA | USA | 2 | — | EU | EU | 2 | 2.302 |
| MLI | Mali | RUS | RUS | 2 | — | CIV | EU | 0 | 1.043 |
| MLT | Malta | NONE | NONE | 0 | — | EU | EU | 3 | — |
| MMR | Myanmar | RUS | RUS | 2 | — | SGP | CHN | 1 | 1.488 |
| MNE | Montenegro | USA | USA | 2 | — | EU | EU | 2 | 1.99 |
| MNG | Mongolia | NONE | NONE | 0 | — | CHN | CHN | 0 | 1.027 |
| MOZ | Mozambique | RWA | RWA | 2 | — | ARE | CHN | 1 | 1.343 |
| MRT | Mauritania | NONE | NONE | 0 | — | EU | EU | 2 | 2.254 |
| MUS | Mauritius | NONE | NONE | 0 | — | ARE | CHN | 2 | 1.772 |
| MWI | Malawi | NONE | NONE | 0 | — | ARE | CHN | 2 | 2.479 |
| MYS | Malaysia | NONE | NONE | 0 | — | AUS | CHN | 1 | 1.466 |
| NAM | Namibia | NONE | NONE | 0 | — | ZAF | CHN | 1 | 1.376 |
| NER | Niger | RUS | RUS | 2 | — | IND | IND | 2 | 1.934 |
| NGA | Nigeria | NONE | NONE | 0 | — | EU | EU | 3 | 3.949 |
| NIC | Nicaragua | RUS | RUS | 2 | — | USA | USA | 3 | 7.048 |
| NLD | Netherlands | USA | USA | 2 | — | EU | EU | 3 | — |
| NOR | Norway | USA | USA | 2 | 148.824 | EU | EU | 3 | 3.354 |
| NPL | Nepal | NONE | NONE | 0 | — | NONE | NONE | 0 | — |
| NRU | Naoero | NONE | NONE | 0 | — | NONE | NONE | 0 | — |
| NZL | New Zealand | USA | USA | 2 | — | CHN | CHN | 2 | 1.801 |
| OMN | Oman | NONE | NONE | 0 | — | ARE | CHN | 0 | 1.192 |
| PAK | Pakistan | SAU | USA | 2 | 2.0 | CHN | CHN | 2 | 2.375 |
| PAN | Panama | USA | USA | 2 | — | NONE | NONE | 0 | — |
| PER | Peru | NONE | NONE | 0 | — | USA | USA | 0 | 1.116 |
| PHL | Philippines | USA | USA | 3 | 8.452 | JPN | CHN | 2 | 1.525 |
| PLW | Palau | USA | USA | 2 | — | NONE | NONE | 0 | — |
| PNG | Papua New Guinea | AUS | USA | 2 | — | CHN | CHN | 0 | 1.107 |
| POL | Poland | USA | USA | 3 | — | EU | EU | 3 | — |
| PRK | Korea, Dem. People's Rep. | CHN | CHN | 0 | 1.0 | NONE | NONE | 0 | — |
| PRT | Portugal | USA | USA | 2 | — | EU | EU | 3 | — |
| PRY | Paraguay | NONE | NONE | 0 | — | CHN | CHN | 2 | 2.467 |
| PSE | West Bank and Gaza | NONE | NONE | 0 | — | ISR | CHN | 3 | 9.921 |
| QAT | Qatar | USA | USA | 2 | 2.28 | CHN | CHN | 2 | 2.386 |
| ROU | Romania | USA | USA | 3 | 20.533 | EU | EU | 3 | — |
| RUS | Russian Federation | RUS | RUS | 3 | — | RUS | RUS | 3 | — |
| RWA | Rwanda | RWA | RWA | 3 | — | IND | IND | 0 | 1.062 |
| SAU | Saudi Arabia | USA | USA | 2 | — | CHN | CHN | 2 | 2.467 |
| SDN | Sudan | NONE | NONE | 0 | — | NONE | NONE | 0 | — |
| SEN | Senegal | NONE | NONE | 0 | — | EU | EU | 2 | 1.64 |
| SGP | Singapore | DEU | USA | 1 | 1.212 | CHN | CHN | 2 | 2.386 |
| SLB | Solomon Islands | NONE | NONE | 0 | — | NONE | NONE | 0 | — |
| SLE | Sierra Leone | NONE | NONE | 0 | — | NONE | NONE | 0 | — |
| SLV | El Salvador | NONE | NONE | 0 | — | USA | USA | 3 | 3.008 |
| SMR | San Marino | NONE | NONE | 0 | — | NONE | NONE | 0 | — |
| SOM | Somalia, Fed. Rep. | TUR | USA | 2 | — | NONE | NONE | 0 | — |
| SRB | Serbia | CHN | CHN | 2 | 5.083 | EU | EU | 2 | 2.541 |
| SSD | South Sudan | NONE | NONE | 0 | — | NONE | NONE | 0 | — |
| STP | Sao Tome and Principe | NONE | NONE | 0 | — | JPN | CHN | 1 | 1.245 |
| SUR | Suriname | NONE | NONE | 0 | — | EU | EU | 0 | 1.111 |
| SVK | Slovak Republic | USA | USA | 2 | — | EU | EU | 3 | — |
| SVN | Slovenia | USA | USA | 2 | — | EU | EU | 3 | — |
| SWE | Sweden | USA | USA | 2 | — | EU | EU | 3 | — |
| SWZ | Eswatini | NONE | NONE | 0 | — | ZAF | CHN | 3 | 12.147 |
| SYC | Seychelles | NONE | NONE | 0 | — | ARE | CHN | 3 | 6.937 |
| SYR | Syrian Arab Republic | NONE | NONE | 0 | — | NONE | NONE | 0 | — |
| TCD | Chad | NONE | NONE | 0 | — | NONE | NONE | 0 | — |
| TGO | Togo | NONE | NONE | 0 | — | ARE | CHN | 3 | 3.416 |
| THA | Thailand | USA | USA | 2 | 1.939 | CHN | CHN | 2 | 1.872 |
| TJK | Tajikistan | RUS | RUS | 3 | 2.6 | KAZ | RUS | 3 | 3.415 |
| TKM | Turkmenistan | NONE | NONE | 0 | — | NONE | NONE | 0 | — |
| TLS | Timor-Leste | NONE | NONE | 0 | — | SGP | CHN | 0 | 1.011 |
| TON | Tonga | NONE | NONE | 0 | — | SGP | CHN | 3 | 7.852 |
| TTO | Trinidad and Tobago | NONE | NONE | 0 | — | USA | USA | 3 | 3.298 |
| TUN | Tunisia | USA | USA | 2 | — | EU | EU | 2 | 2.154 |
| TUR | Turkiye | USA | USA | 2 | 5.161 | EU | EU | 0 | 1.071 |
| TUV | Tuvalu | NONE | NONE | 0 | — | NONE | NONE | 0 | — |
| TWN | Taiwan | USA | USA | 2 | 64.0 | NONE | NONE | 0 | — |
| TZA | Tanzania | NONE | NONE | 0 | — | RUS | RUS | 1 | 1.208 |
| UGA | Uganda | NONE | NONE | 0 | — | ARE | CHN | 2 | 2.072 |
| UKR | Ukraine | USA | USA | 2 | — | EU | EU | 2 | 2.436 |
| URY | Uruguay | NONE | NONE | 0 | — | CHN | CHN | 2 | 1.604 |
| USA | United States | USA | USA | 3 | — | USA | USA | 3 | — |
| UZB | Uzbekistan | NONE | NONE | 0 | — | CHN | CHN | 0 | 1.169 |
| VCT | St. Vincent and the Grenadines | NONE | NONE | 0 | — | USA | USA | 3 | 11.331 |
| VEN | Venezuela, RB | NONE | NONE | 0 | — | NONE | NONE | 0 | — |
| VNM | Viet Nam | NONE | NONE | 0 | — | CHN | CHN | 1 | 1.464 |
| VUT | Vanuatu | NONE | NONE | 0 | — | NONE | NONE | 0 | — |
| WSM | Samoa | NONE | NONE | 0 | — | SGP | CHN | 3 | 8.25 |
| XKX | Kosovo | USA | USA | 2 | — | NONE | NONE | 0 | — |
| YEM | Yemen, Rep. | IRN | IRN | 2 | — | NONE | NONE | 0 | — |
| ZAF | South Africa | NONE | NONE | 0 | — | CHN | CHN | 1 | 1.388 |
| ZMB | Zambia | NONE | NONE | 0 | — | ZAF | CHN | 0 | 1.11 |
| ZWE | Zimbabwe | NONE | NONE | 0 | — | ZAF | CHN | 3 | 3.691 |

## Annex B: moves register of the window (16.11–03.12.2026)

All 14 rows of `world_board/moves.csv` for edition 05. Decisive = N for all of them. "Counted" means the move changed a computed tie in this snapshot. Outlets in `sources/harvest/no_republish.txt` are not linked.

| ID | Date | Actor → tile | Type (dimension) | Status | What it did | Counted on the board | Sources |
|---|---|---|---|---|---|---|---|
| MV-05-G1-01 | 23.11.2026 | USA → ARM | Concession (economic) | executed | TRIPP transit route: preparatory works started in Meghri, Syunik. The operating company is 74% US-owned and 26% Armenian-owned | No: the leverage tables have no concession channel | [Euronews](https://euronews.com/2026/11/24/us-and-armenia-launch-trump-backed-regional-transit-route-as-baku-welcomes-move) · [Armenpress](https://armenpress.am/en/article/1266382) · [Trend](https://www.trend.az/azerbaijan/4253576.html) |
| MV-05-G1-02 | 01.12.2026 | USA → AZE | Arms (security) | in force | Section 907 presidential determination lifts the bar on US defence assistance. No contract yet | No: an enabling act, not a tie indicator | [Euronews](https://www.euronews.com/2026/12/01/trump-and-aliyev-sign-strategic-charter-as-us-ends-34-year-restrictions-on-azerbaijan) · [RFE/RL](https://www.rferl.org/a/trump-deepens-us-ties-with-azerbaijan-raising-regional-stakes/33908948.html) |
| MV-05-G2-01 | 16.11.2026 | Houthis → YEM | Force used (security) | executed | Bab al-Mandeb coast and two Lahj districts pass to Houthi control, and the Southern Armed Forces withdraw. Both sides acknowledge the change | No: YEM already follows the authority in the capital (IRN camp) | [Al Jazeera](https://www.aljazeera.com/news/2026/11/16/houthis-edge-closer-to-aden-as-yemeni-forces-pull-out-of-bab-al-mandeb) · [Hürriyet Daily News](https://www.hurriyetdailynews.com/yemeni-forces-pull-back-from-key-strait-as-houthis-near-aden-229435) · [Al-Monitor](https://www.al-monitor.com/originals/2026/11/yemens-saudi-backed-forces-retreat-defend-aden-houthis-advance-what-know) |
| MV-05-G2-02 | 22.11.2026 | UKR (suspected) → LBY | Force used (security) | executed | Russian corvette hit by sea drones at Benghazi and reported sunk. The actor is not confirmed | No: LBY has no tie rows | [Al Jazeera](https://www.aljazeera.com/news/2026/11/22/suspected-drone-strike-hits-russian-vessel-in-libya) · [CTV News (AP)](https://ctvnews.ca/world/article/suspected-ukrainian-sea-drones-hit-russian-warship-at-benghazi-naval-base-libyan-officials-say) |
| MV-05-G2-03 | 25.11.2026 | TUR → LBY | Treaty (both) | in force | Türkiye–Libya maritime delimitation published in the Libyan gazette. The east reverses its 2020 rejection | No: a boundary treaty, not a defence tie; no LBY trade data | [Anadolu](https://www.aa.com.tr/en/africa/libya-publishes-maritime-delimitation-agreement-with-turkiye-in-official-gazette/4137804) · [Bianet](https://bianet.org/haber/turkey-libya-maritime-border-deal-published-in-official-gazette-why-did-it-cause-a-crisis-217025) |
| MV-05-G2-04 | 27.11.2026 | TUR → SAU/PAK | Treaty (security) | signed | Türkiye completes ratification of the Mecca Joint Defence Agreement | No: entry into force not confirmed | [The Defense Post](https://thedefensepost.com/2026/11/28/turkey-mecca-defense-pact/) · [Hürriyet Daily News](https://www.hurriyetdailynews.com/erdogan-signs-mecca-pact-completes-turkiyes-approval-229912) · [Al Jazeera](https://www.aljazeera.com/news/2026/11/6/turkiyes-parliament-ratifies-mecca-defence-agreement) |
| MV-05-G2-05 | 01.12.2026 | QAT → SAU | Treaty (security) | signed | Saudi–Qatari defence cooperation agreement signed. The text is not public | No: no mutual-defence clause reported | [Saudi Gazette](https://saudigazette.com.sa/article/666675/saudi-arabia/saudi-arabia-qatar-sign-defense-cooperation-agreement) · [Qatar Tribune](https://www.qatar-tribune.com/article/267429/latest-news/qatar-and-saudi-arabia-sign-defence-cooperation-agreement-in-riyadh) · [QNA](https://qna.org.qa/en/News-Area/News/2026-12/1/deputy-prime-minister-and-minister-of-defense-meets-saudi-defense-minister) |
| MV-05-G3-01 | 17.11.2026 (inferred) | USA → MDG | Treaty (security) | signed | AFRICOM–Madagascar logistics agreement (ACSA). No basing | No: logistics, not a tie indicator | [Anadolu (anews)](https://www.anews.com.tr/americas/2026/11/18/us-africom-madagascar-sign-agreement-on-military-logistics-support/amp) · [L'Express de Madagascar](https://www.lexpress.mg/2026/11/cooperation-militaire-madagascar-et-les.html) |
| MV-05-G4-01 | 26.11.2026 | AUS → FJI | Treaty (security) | in force | Fiji–Australia Ocean of Peace Alliance (Veitacini Treaty), a mutual-defence treaty, enters into force | **Yes:** FJI security patron AUS, US camp, aligned (baseline, not a shift) | [Australian PM](https://www.pm.gov.au/media/entry-force-fiji-australia-vuvale-union-and-ocean-peace-alliance-veitacini-treaty) · [PINA](https://pina.com.fj/?p=81012) |
| MV-05-G4-02 | 27.11.2026 (announced) | AUS → VUT | Treaty (both) | in force | Vanuatu–Australia Nakamal Agreement enters into force | No: no defence clause reported | [Australian PM](https://www.pm.gov.au/media/entry-force-landmark-vanuatu-australia-nakamal-agreement) · [DFAT](https://www.dfat.gov.au/countries/vanuatu/vanuatu-australia-nakamal-agreement) |
| MV-05-G4-03 | 25.11.2026 | AUS → SLB | Treaty (security) | signed | Australia–Solomon Islands security treaty signed: Australia becomes the primary security partner, and foreign bases are barred | No: not in force | [Al Jazeera](https://aljazeera.com/news/2026/11/25/solomon-islands-signs-security-deal-with-australia) · [The Defense Post](https://thedefensepost.com/2026/11/26/australia-solomon-islands-treaty/amp/) |
| MV-05-G4-04 | 01.12.2026 | CHN → ASEAN members | Trade measure (economic) | in force | China–ASEAN FTA 3.0 upgrade protocol enters into force. The member list is indicative | No: leverage uses 2023 trade flows | [CGTN](https://news.cgtn.com/news/2026-11-16/China-ASEAN-FTA-3-0-upgrade-protocol-to-take-effect-on-Dec-1-1S7uvBqOK1q/p.html) · [Khaosod English](https://www.khaosodenglish.com/opinion/2026/12/01/the-real-story-behind-china-aseans-new-trade-pact-isnt-tariffs-its-rules/) |
| MV-05-G4-05 | 29.11.2026 (broadcast; Reuters gives Saturday 28.11) | RUS → MMR | Arms (security) | executed | T-90S tanks delivered, shown on Russian defence-ministry television. Number undisclosed | No: arms ties use SIPRI 2021–2025 shares; MMR is already in the RUS camp | [Reuters via Internazionale](https://www.internazionale.it/ultime-notizie-reuters/2026/11/30/russia-delivers-t-90-battle-tanks-to-myanmar-defence-ministry-tv-reports) · [United24](https://united24media.com/world/russia-delivers-t-90s-tanks-to-myanmars-junta-claiming-upgrades-from-war-in-ukraine-24816) |
| MV-05-G5-01 | 30.11.2026 | CAN (with 8 states) | Treaty (economic, finance) | signed | Founding articles of the Defence, Security and Resilience Bank signed: EUR 100 bn authorised capital, HQ in Canada | No: no finance channel yet | [Kyiv Independent](https://kyivindependent.com/founding-articles-for-canada-led-global-defense-bank-signed-by-9-countries-including-ukraine/) · [CGTN](https://news.cgtn.com/news/2026-12-01/9-countries-sign-agreement-to-launch-defense-bank-1SvPemLUdqg/p.html) |

## Annex C: method notes and data gaps

**Method.** Methodology v2.0, in force from this edition. The board is computed with `python3 -m tools.board build` from curated, sourced ties (`world_board/curated/`), 2023 UN Comtrade flows and the moves register. Parameters are in `world_board/weights.csv`. A computed camp is never changed by hand (CLAUDE.md rule 3.19). One forecasting session per edition gives the official forecast (run AGG_RT). The v1.x lenses and the red team are retired for v2.0. v1.x questions (98 active) keep their last official forecast until resolved and are scored as their own cohort.

**Data gaps.**
- **Security ties:** 101 of 196 tiles have no tie data, and 2 more (DZA, IDN) fall below the minimum. Arms-supplier shares cover only the 40 largest recipients (SIPRI fact sheet, March 2026). SIPRI's database export is not open to scripts.
- **Military weight:** the power-projection table has one row (USA). The whole projection weight (0.3) therefore goes to the US, which inflates the US camp's share. The nuclear list has 9 rows.
- **Economy:** 38 tiles have no leverage data, among them TWN, BLR, CUB, VEN, PRK, SYR, LBY, YEM, SDN, DZA, BGD and PAN. Leverage uses 2023 flows, so moves of 2026 (e.g. China–ASEAN FTA 3.0) show only after a rebuild. Trade and leverage were not re-run in stage BB, because the session had no UN Comtrade key.
- **Finance channel:** not yet sourced. The World Bank debt-by-creditor API refused scripted access on 03.12.2026. Finance moves (e.g. the DSRB) cannot enter the board.
- **Substitutability** (1 − r) is computed but not applied (`use_concentration = 0`, methodology §14).
- **Sweep coverage:** all five sweeps (G1–G5) were partial. Tiles without a dedicated search include BRA, PER, CHL, URY, the small Caribbean tiles, KIR, TON, NPL, MNG, LAO, MDV, OMN, KWT, BHR and JOR. The harvest corpus was not searched for G4. Several moves rest on sources from one side only (MV-05-G4-02, MV-05-G4-05).
- **Possible move held as a signal (for the next MS sweep):** on 29.11.2026 Pakistan's army announced that a contingent had left for Saudi Arabia on 28.11.2026 under "the existing framework of defence cooperation"; Al-Monitor links it to the Mecca pact. No number was given ([Al-Monitor, 29.11.2026](https://al-monitor.com/originals/2026/11/pakistan-deploys-troops-saudi-arabia-army-says)). Saudi Gazette reported the deployment the same day (page not readable, HTTP 402). MS G2 recorded it as a plan. If the deployment is confirmed, it is a presence move on the SAU tile. ASSESSMENT, arithmetic on the current rows: it would not change SAU's patron (USA, 44.25 points) or its firmness.
- **Rule decisions pending** (from BB and BU; they are inputs or rules, not hand edits): frozen CSTO membership (ARM); occupied territory (GEO, MDA/Transnistria); bases held against the host's will (CUB/Guantánamo, MDA); Russian presence in Syria; security-partnership treaties without a defence clause (VUT, SLB); the Rio Treaty; ties of exactly equal points (PRK, DJI); bloc chaining through regional treaty holders (PAK, and TUR once the Mecca pact is in force); the `split` flag, which the tool does not yet read (MMR, SOM and YEM show firmness 2 instead of 0); re-export hubs (ARE, SGP, OMN) appearing as economic patrons; and the definition of net economic power. These go to the next BB or the quarterly review (`BU_board.md` §5).
- **Trends:** momentum and trend lines need more snapshots. Hysteresis needs two consecutive editions, and a trend needs at least two more.
- **Report format:** this report follows `prompts/07_report_v2.md` (one page plus annexes). The v1.x sections A–L, the forecast annex read by `tools/brief.py` and the crowd comparison are not produced for v2.0 editions. v2.0 editions have no stage 06 (benchmarks), so no `07_annex_benchmarks.md` is written. No PDF was made.
