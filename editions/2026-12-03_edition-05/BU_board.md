# Stage BU — Board update, edition 05 (state date 03.12.2026)

Methodology v2.0 §3.4–§4. Computed with `python3 -m tools.board build --edition 05` and `python3 -m tools.board maps --edition 05` on 04.12.2026. `board check`: "curated tables OK". Snapshot: 392 rows (196 tiles × 2 dimensions) appended to `world_board/board.csv`; `world_board/board_latest.json` written. Maps: `world_board/maps/security_05.svg`, `world_board/maps/economic_05.svg`. No probabilities in this file.

This is the **first snapshot** of the World Board. There is no previous edition to compare with, so there are no shifts and no challengers; the scoreboard has no "change" column yet.

## 1. The board in one paragraph

ASSESSMENT. The baseline is a **two-dimension split**. On security the US camp is dominant: 70 of 196 tiles and about three quarters of world military weight, against 13 tiles for the Russia camp (the Sahel juntas, the CSTO core, Belarus, Myanmar, Nicaragua), 4 for the China camp (China, Cambodia, Serbia, North Korea) and 4 for Iran (Iraq, Lebanon and Yemen through the forces it backs). On the economy the picture reverses: the China camp holds the top leverage over 62 tiles and the largest share of world GDP by leverage reach (about 35%), ahead of the US camp (22 tiles, about 31%, mostly the Americas) and the EU (60 tiles, about 26%, Europe, North and West Africa). Japan, South Korea, Australia, New Zealand, five Gulf monarchies (SAU, ARE, QAT, KWT, BHR; Oman has no security data) and most of Southeast Asia sit in the US camp on security and in the China camp on the economy; this cross-camp layer is where the balance is decided. The one move of the window that already changed a tie in the baseline is the entry into force of the Fiji–Australia Ocean of Peace Alliance (26.11.2026, MV-05-G4-01), which puts Fiji in the US security camp through Australia. More than half the tiles (101 on security, 38 on the economy) have no tie data yet, so the shares below are a floor for every camp, not a final count.

## 2. Scoreboard (edition 05; first snapshot, no comparison)

### 2.1 Security: share of world military weight and tiles

| Camp | Tiles | Share of world military weight |
|---|---|---|
| USA | 70 | 74.3% |
| CHN | 4 | 9.9% |
| RUS | 13 | 5.5% |
| IRN | 4 | 0.9% |
| RWA | 2 | 0.03% |
| NONE (no patron or no data) | 103 | 9.4% |

Members outside the leading camps: CHN camp = CHN, KHM, PRK, SRB. RUS camp = RUS, ARM, BLR, BFA, CAF, KAZ, KGZ, MDA, MLI, MMR, NER, NIC, TJK. IRN camp = IRN, IRQ, LBN, YEM. RWA camp = RWA, MOZ.

Firmness distribution (security): 18 locked (3), 71 aligned (2), 2 leaning (1), 105 contested or no data (0).

Largest single military weights (tool output, top 5): USA 0.529, CHN 0.085, RUS 0.049, IND 0.043, GBR 0.018. **Caveat:** the power-projection table has one row (USA), so the whole projection weight (0.3) goes to the US; see §6 and §7.

### 2.2 Economy: leverage reach (share of world GDP) and tiles

| Camp | Tiles | Leverage reach (share of world GDP) |
|---|---|---|
| CHN | 62 | 35.2% |
| USA | 22 | 31.2% |
| EU | 60 | 25.8% |
| IND | 5 | 3.4% |
| RUS | 7 | 2.9% |
| ETH | 2 | 0.1% |
| NONE (no data) | 38 | 1.3% |

RUS camp = RUS, ARM, EGY, KAZ, KGZ, TJK, TZA. IND camp = IND, BEN, BTN, NER, RWA. ETH camp = ETH, DJI. EU camp = the 27 members (owner rule) plus 33 tiles with the EU as top leverage holder (e.g. GBR, NOR, CHE, TUR, UKR, SRB, MDA, GEO, AZE, MAR, TUN, NGA, SEN) and 4 through a regional patron (CIV via NGA; MLI and LBR via CIV; CAF via CMR).

Firmness distribution (economy): 70 locked, 44 aligned, 21 leaning, 61 contested or no data.

### 2.3 Net economic power (spec §3.2; units: leverage × share of world GDP)

Highest: USA +0.105, CHL +0.078, TWN +0.073, RUS +0.047, KAZ +0.026, COD +0.025, MYS +0.019, MMR +0.016, IND +0.015, VNM +0.014.
Lowest: CHN −0.215, EU −0.144, JPN −0.051, MEX −0.023, IDN −0.009.
(CHN and EU values computed in this stage with a one-off shell command that mirrors `scoreboard()`; the tool stores only the top 20, which it reproduced exactly.)

ASSESSMENT: as computed, NEP measures exposure more than power. A large importer suffers leverage weighted by its own GDP, so China and the EU rank last and commodity exporters to China (Chile, DR Congo, Kazakhstan) rank near the top. Taiwan ranks high partly because, with no reported Comtrade data as an importer, it suffers no leverage (see §6). Input for the quarterly review, not a result to quote.

## 3. Shifts this edition

**None.** No previous snapshot exists, so no tile can change patron or firmness, and every `change` field is empty. No move in `world_board/moves.csv` is flagged decisive.

Moves of this edition (14 in `moves.csv`, 16.11–01.12.2026) and their effect on the baseline:

| Move | Tile | Effect on the computed board | Sources |
|---|---|---|---|
| MV-05-G4-01 Fiji–Australia Ocean of Peace Alliance (Veitacini Treaty) in force, 26.11.2026 | FJI | **Counted.** Treaty tie row added by MS G4; FJI security = AUS (direct patron), US camp, aligned. Without it FJI would have no security patron. Structural, not a shift (first snapshot). | https://www.pm.gov.au/media/entry-force-fiji-australia-vuvale-union-and-ocean-peace-alliance-veitacini-treaty · https://pina.com.fj/?p=81012 |
| MV-05-G2-04 Türkiye completes ratification of the Mecca Joint Defence Agreement (SAU, PAK, TUR), 27.11.2026 | SAU, PAK | Not counted: entry into force not confirmed, no tie row. | https://thedefensepost.com/2026/11/28/turkey-mecca-defense-pact/ · https://www.hurriyetdailynews.com/erdogan-signs-mecca-pact-completes-turkiyes-approval-229912 |
| MV-05-G4-03 Australia–Solomon Islands security treaty signed, 25.11.2026 | SLB | Not counted: signed, not in force. | https://aljazeera.com/news/2026/11/25/solomon-islands-signs-security-deal-with-australia · https://thedefensepost.com/2026/11/26/australia-solomon-islands-treaty/amp/ |
| MV-05-G4-02 Vanuatu–Australia Nakamal Agreement in force, 27.11.2026 | VUT | Not counted: no defence clause reported, no tie indicator. | https://www.pm.gov.au/media/entry-force-landmark-vanuatu-australia-nakamal-agreement · https://www.dfat.gov.au/countries/vanuatu/vanuatu-australia-nakamal-agreement |
| MV-05-G1-02 US Section 907 determination for Azerbaijan, 01.12.2026 | AZE | Not counted: enabling act, no contract. AZE stays TUR → US camp (security). | https://www.euronews.com/2026/12/01/trump-and-aliyev-sign-strategic-charter-as-us-ends-34-year-restrictions-on-azerbaijan · https://www.rferl.org/a/trump-deepens-us-ties-with-azerbaijan-raising-regional-stakes/33908948.html |
| MV-05-G1-01 TRIPP works start in Syunik, 23.11.2026 | ARM | Not counted: no infrastructure/concession channel in the leverage tables yet. | https://euronews.com/2026/11/24/us-and-armenia-launch-trump-backed-regional-transit-route-as-baku-welcomes-move · https://armenpress.am/en/article/1266382 |
| MV-05-G4-05 Russian T-90S delivered to Myanmar, 29.11.2026 | MMR | Not counted: arms ties use SIPRI 2021–2025 shares; MMR is already RUS camp. | https://www.internazionale.it/ultime-notizie-reuters/2026/11/30/russia-delivers-t-90-battle-tanks-to-myanmar-defence-ministry-tv-reports · https://united24media.com/world/russia-delivers-t-90s-tanks-to-myanmars-junta-claiming-upgrades-from-war-in-ukraine-24816 |
| MV-05-G4-04 China–ASEAN FTA 3.0 in force, 01.12.2026 | ASEAN members | Not counted: leverage uses 2023 trade flows; no trade-bloc indicator. | https://news.cgtn.com/news/2026-11-16/China-ASEAN-FTA-3-0-upgrade-protocol-to-take-effect-on-Dec-1-1S7uvBqOK1q/p.html · https://www.khaosodenglish.com/opinion/2026/12/01/the-real-story-behind-china-aseans-new-trade-pact-isnt-tariffs-its-rules/ |
| MV-05-G2-01 Houthi advance on the Bab al-Mandeb coast, 16.11.2026 | YEM | No change: YEM already follows the authority in the capital (IRN camp). | https://www.aljazeera.com/news/2026/11/16/houthis-edge-closer-to-aden-as-yemeni-forces-pull-out-of-bab-al-mandeb |
| MV-05-G2-02 Sea-drone strike on a Russian corvette at Benghazi, 22.11.2026 | LBY | No change: LBY has no tie rows. | https://www.aljazeera.com/news/2026/11/22/suspected-drone-strike-hits-russian-vessel-in-libya |
| MV-05-G2-03 Türkiye–Libya maritime agreement published (east), 25.11.2026 | LBY | No change: boundary treaty, not a defence tie; no LBY trade data. | https://www.aa.com.tr/en/africa/libya-publishes-maritime-delimitation-agreement-with-turkiye-in-official-gazette/4137804 |
| MV-05-G2-05 Saudi–Qatari defence cooperation agreement signed, 01.12.2026 | SAU/QAT | Not counted: content unknown, no mutual-defence clause reported. | https://saudigazette.com.sa/article/666675/saudi-arabia/saudi-arabia-qatar-sign-defense-cooperation-agreement · https://qna.org.qa/en/News-Area/News/2026-12/1/deputy-prime-minister-and-minister-of-defense-meets-saudi-defense-minister |
| MV-05-G3-01 US–Madagascar ACSA signed, 17.11.2026 | MDG | Not counted: logistics agreement, not a tie indicator. | https://www.anews.com.tr/americas/2026/11/18/us-africom-madagascar-sign-agreement-on-military-logistics-support/amp |
| MV-05-G5-01 DSRB founding articles signed, 30.11.2026 | CAN | Not counted: no finance channel yet. | https://kyivindependent.com/founding-articles-for-canada-led-global-defense-bank-signed-by-9-countries-including-ukraine/ |

## 4. Swing board

By the definition of spec §2 (firmness ≤ 1 on either dimension, or a move in the last three editions), 136 tiles qualify; 87 of them only because they have no tie data at all. 49 tiles have data and firmness ≤ 1: on security DJI, PRK, DZA, IDN (0) and BRA, SGP (1); on the economy CHL, PER, BOL, COD, DJI, EGY, GEO, GMB, JOR, KEN, KHM, MDG, MLI, MNG, OMN, PNG, RWA, SUR, TLS, TUR, UZB, ZMB, CIV (0) and AGO, ARG, AZE, BDI, BFA, BRN, CAF, COL, GBR, ISR, LBN, LBR, LKA, MMR, MOZ, MYS, NAM, STP, TZA, VNM, ZAF (1). Tiles with moves this edition: ARM, AZE, CAN, FJI, LBY, MDG, MMR, QAT, SAU, SLB, VUT, YEM and the ASEAN members.

The 10 most likely to move next (ASSESSMENT; order is a judgement, not a probability):

1. **PRK (security, contested).** China and Russia each hold a treaty tie of equal points; Russia is gaining through the 2024 mutual-assistance treaty and military cooperation. Deciding move: a verified Russian deployment or base on DPRK soil, or a confirmed arms delivery that the SIPRI-based rows can record.
2. **TUR and PAK (security; Mecca Joint Defence Agreement).** Saudi Arabia is gaining through the pact, which Türkiye has ratified. Deciding move: deposit of the last instrument of ratification (entry into force). Under the patron-strength rule (spec §14) Türkiye, with less military weight than Saudi Arabia and Pakistan, cannot become their patron; but a SAU treaty tie on the TUR tile would equal the NATO tie (40 points each; no US base row is recorded for TUR), making TUR contested between USA and SAU on direct patron while its bloc stays US. ASSESSMENT: that result would itself be a plausibility issue (see §5).
3. **DJI (security contested; economy contested).** US and Chinese bases score equally; France's base counts only for France as direct patron. Deciding move: a base lease ended, extended or expanded, or a defence agreement by either player.
4. **SLB (security, no patron).** Australia is gaining through the security treaty signed 25.11.2026 (primary security partner, no foreign bases). Deciding move: entry into force (Solomon legislation expected January–February 2027) or termination of the 2022 China–Solomon security agreement.
5. **ARM (security RUS, aligned; economy RUS, aligned).** The US is gaining through the TRIPP transit concession; Russia keeps its base and the CSTO treaty tie. Deciding move: a formal CSTO exit or closure of the Russian base at Gyumri.
6. **AZE (economy EU, leaning; security TUR → US camp).** The US is gaining through the Section 907 determination and the Strategic Partnership Charter. Deciding move: a US arms contract or delivery; on the economy, a long-term gas supply contract with the EU or Russia.
7. **MDG (economy contested between OMN and IND; security no patron).** The US is gaining through the ACSA; Russian ties are flagged as a concern by AFRICOM. Deciding move: a US or Russian presence (trainers, base access) or a finance or concession deal.
8. **KHM (economy contested between VNM and CHN; security CHN).** China is gaining through the China–ASEAN FTA 3.0 in force (MV-05-G4-04) and its curated base tie (BB G4). Deciding move: trade data showing the upgrade, or a new concession; on security, a verified permanent PLA presence.
9. **MNG (economy contested between CHN and RUS).** China is gaining through mineral exports and transit; Russia through fuel supply. Deciding move: a long-term fuel supply or pipeline transit contract.
10. **GEO (economy contested between EU and RUS).** Russia is gaining on trade and energy (EU–Georgia relations not re-verified in this stage). Deciding move: an EU trade measure against Georgia (suspension of preferences or visa-free regime) or a new Russian supply deal.

Close behind: TUR (economy contested EU/CHN), CHL and PER (CHN/USA), EGY (RUS/EU), LBY (split, no data; Russian naval access in the east and Türkiye's maritime deal), SGP (security leaning, see §6).

## 5. Plausibility check (never changed by hand; input for the next BB or the quarterly review)

| Tile | Computed | Why it looks wrong | Likely fix (inputs or rules) |
|---|---|---|---|
| CUB | security USA (bases) | Guantánamo is a contested lease, not alignment; Cuba is a long-standing Russia/China partner. | Rule: bases held against the host's will do not create a patron tie (or a separate "contested presence" indicator). |
| MDA | security RUS (bases) | Russian troops in Transnistria are there without Moldova's consent; the government in the capital seeks EU membership. | Same rule as CUB; split-tile handling for Transnistria. |
| All split tiles (MMR, SOM, YEM; MMR economy) | firmness 2 (security), 1 (MMR economy) | Spec §3.4 sets split tiles to firmness 0; the tool does not read the `split` flag. | Tool fix in `tools/board/build.py` (quarterly review or approved proposal). |
| PRK, DJI | patron CHN (PRK), USA (DJI) at exactly equal points | The tie between the top two is broken by input order, not by a rule. | Rule for equal ties (e.g. firmness 0 and patron NONE, or the earlier patron). |
| DJI | contested USA/CHN | France, Italy and Japan also have bases; the camp view would put DJI clearly in the US camp. Camps are computed from direct patrons only. | Quarterly review: aggregate ties by top-level bloc when choosing the patron, or keep as designed. |
| SGP | security DEU (arms) → US camp | Germany as Singapore's patron comes from arms share only; US access to Singapore facilities (not verified in this stage) is not recorded. | Curated tie: US facilities access in SGP. |
| PAK | security SAU → US camp | Pakistan's main arms supplier is China (SIPRI share 0.8 in the curated rows); the Mecca pact makes SAU the patron, and the bloc chain puts PAK in the US camp. | Quarterly review of bloc chaining through regional patrons that hold treaties with both camps. |
| IRQ, LBN | security IRN (backed forces) | ASSESSMENT, to verify: the state forces of both receive US equipment and training; no US or Western rows are recorded for them. | Curated ties: US trainers and arms for IRQ and LBN (SIPRI covers only the 40 largest recipients). |
| BRA | security USA (MNNA), leaning | Brazil is non-aligned in practice; the MNNA designation is the only US tie. | Weight of MNNA vs arms; check after more data. |
| TUR | security USA, aligned (NATO treaty only, 40) | No US base or presence row is recorded for Türkiye (ASSESSMENT, to verify: US forces use Turkish bases). Once the Mecca pact is in force, a SAU treaty row would tie the NATO row. | Curated row for US presence in TUR, if verified. |
| RWA | own security camp (MOZ) | Rwanda as a top-level bloc is an artefact of thin data. | Expected to disappear as other ties are curated. |
| ARM | security RUS, aligned | Armenia froze its CSTO participation; the treaty tie is counted in full. | Rule decision on frozen membership (already raised in BB G1). |
| GEO | security no patron | Russian forces occupy Abkhazia and South Ossetia; the rule for occupied territory is undecided (BB G1). | Rule decision. |
| SYR | security no patron | Russian presence in Syria not recorded pending a rule decision (BB G2); its current status was not verified in this stage. | Rule decision and curated rows. |
| JPN, KOR, AUS, NZL | economy CHN, locked (JPN, AUS) or aligned | Consistent with trade dependence, but "locked" for allies of the US overstates the hold; buyer leverage (market channel) and the absence of the finance channel push this way. | Quarterly review of the market channel weight and the finance channel. |
| ISR, PSE | economy CHN (ISR leaning; PSE via ISR) | ASSESSMENT: the EU and the US are usually Israel's largest partners; the result hangs on 2023 goods shares. | Check the inputs (EU summing, services excluded). |
| ARE, SGP, OMN as patrons (BDI, KEN, LKA, MOZ, MUS, MWI, SYC, TGO, UGA; FJI, MMR, TLS, TON, WSM; MDG, MDV) | economy patron = re-export hub | Re-export hubs (refined fuel, transshipment) appear as suppliers; the real supplier is upstream. | Supplier-of-origin correction for energy and goods trans-shipped via hubs. |
| ETH | own economic camp (DJI) | Ethiopia as a camp leader comes from DJI's port-transit exports. | Expected; check the market channel for transit economies. |
| TZA, EGY | economy RUS | Plausible for wheat and fuel dependence; margin thin (TZA 1.21, EGY 1.14). | None; watch. |
| Net economic power | CHN and EU lowest | The formula measures exposure; see §2.3. | Quarterly review of the NEP definition. |

## 6. Data gaps

- **Security ties:** 101 of 196 tiles have no tie data (patron NONE by default, firmness 0); 2 more (DZA, IDN) are below the minimum. Arms shares cover only the 40 largest recipients (SIPRI fact sheet, March 2026).
- **Power projection:** `world_board/curated/power_projection.csv` has one row (USA). The 0.3 projection weight is therefore given entirely to the US, which inflates the US share of military weight. The nuclear list has 9 rows.
- **Economic dimension:** 38 tiles have no leverage data (no reported Comtrade data for 2023 or not in the pull), including TWN, BLR, CUB, VEN, PRK, SYR, LBY, YEM, SDN, DZA, BGD, PAN and most Pacific microstates. Leverage uses 2023 flows, so moves of 2026 (e.g. China–ASEAN FTA 3.0) are not reflected until a rebuild.
- **Finance channel:** no source (World Bank debt-by-creditor refused scripted access on 03.12.2026). The DSRB and similar finance moves cannot enter the board.
- **Substitutability:** stored but not applied (`use_concentration = 0`, spec §14).
- **Religion and civilisation attribute:** missing for many tiles (see BB_baseline_G1–G5).
- **Moves coverage:** the MS sweeps were partial (see MS_moves_G1–G5): several swing tiles were not searched in this window.
- **No comparison:** first snapshot; momentum and trends start from edition 07 at the earliest (two snapshots needed for the hysteresis rule, two more for a trend).
