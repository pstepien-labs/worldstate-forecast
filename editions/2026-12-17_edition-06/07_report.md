# The World Board — edition 06

Framework 4.3.0 · methodology v2.0 · commit 4557f26 · models: claude-opus-5-5, claude-sonnet-5-5 · moves: 9 dated in the window (14 recorded in it) · tiles: 196

**Edition 06** · State date: **17.12.2026** · Moves window: 04.12–17.12.2026 · Second World Board edition (compared with the snapshot of edition 05) · Forecasts frozen in commit 40e828a (18.12.2026) · Report written 18.12.2026.

## 1. The board in one paragraph

ASSESSMENT. **No tile changed camp, patron or firmness because of a move this fortnight.** The strongest pressure is a contest for India, the largest economy with no economic alignment tie on the board. The EU and India signed their free trade agreement in Brussels on 16.12.2026 (MV-06-G1-03; [Washington Times (AP), 16.12.2026](https://www.washingtontimes.com/news/2026/dec/16/india-eu-sign-mother-deals-build-trade-partnerships-away-united/), [Business Standard, 16.12.2026](https://www.business-standard.com/economy/news/india-belgium-strategic-partnership-modi-de-wever-mobility-investment-energy-126121601414_1.html)). Two days earlier, the US and India announced that talks on an interim trade agreement were "substantially concluded", with the text still to be prepared for signature ([The Wire](https://thewire.in/trade/modi-trump-announce-substantial-conclusion-of-interim-trade-agreement-talks)). Neither is in force, so neither counts yet. The EU agreement is signed, and the Council authorised its signature and provisional application on 09.12.2026 ([Brussels Times, 10.12.2026](https://www.brusselstimes.com/2444678/eu-council-greenlights-singing-of-e180-billion-trade-pact-with-india)), so it is one step ahead. Once applied, it would make the EU India's first alignment tie and move about 3.4% of world GDP (India's 2025 GDP at market exchange rates, World Bank, as held in the graph's measures) into the EU economic camp. The balance of camps is unchanged in tiles: on security, the US camp holds 70 tiles, Russia 13, China 4, Iran 4 and Rwanda 2. The US share of world military weight fell from 74.3% to 64.9%, and China's rose from 9.9% to 16.4%. This is a correction of an edition 05 artefact (the power-projection table grew from one row to six), not a gain by China.

## 2. Maps

![Security camps, edition 06](maps/security_06.svg)

![Economic camps (alignment), edition 06](maps/economic_06.svg)

**Goods-trade leverage maps.** Each map shows, for one holder, the tiles where it holds the biggest, second or third goods-trade leverage (2023 flows: energy, critical materials, technology inputs, food and fertiliser, export markets). They show exposure, not alignment. **They do not measure finance and the dollar system, services, control over technology through export rules, or security ties.** They are not a map of overall leverage.

![Goods-trade leverage of China, edition 06](maps/leverage_CHN_06.svg)

![Goods-trade leverage of the EU, edition 06](maps/leverage_EU_06.svg)

![Goods-trade leverage of the United States, edition 06](maps/leverage_USA_06.svg)

![Goods-trade leverage of Russia, edition 06](maps/leverage_RUS_06.svg)

Source: `world_board/board_latest.json`, snapshot of edition 06 (computed 17.12.2026 with `python3 -m tools.board build --edition 06`). Shares are a floor for every camp: 103 tiles have no security patron, 142 tiles have no economic alignment tie, and 38 tiles have no leverage data.

**Security: share of world military weight and tiles**

| Camp | Tiles 06 | Change in tiles since 05 | Share of world military weight 06 | 05 |
|---|---|---|---|---|
| USA | 70 | 0 | 64.9% | 74.3% |
| CHN | 4 | 0 | 16.4% | 9.9% |
| RUS | 13 | 0 | 8.4% | 5.5% |
| IRN | 4 | 0 | 0.9% | 0.9% |
| RWA | 2 | 0 | 0.03% | 0.03% |
| NONE (no patron or no data) | 103 | 0 | 9.4% | 9.4% |

The change in shares is a correction, not a trend. The power-projection term (weight 0.3) applies once the table has at least 5 rows (`world_board/weights.csv`). It now has 6 rows (USA 1.0, CHN 0.45, GBR 0.3, FRA 0.3, RUS 0.2, TUR 0.12). In edition 05, the single US row gave the whole term to the US. Firmness on security (locked / aligned / leaning / contested or no data): 14 / 59 / 2 / 121, against 18 / 71 / 2 / 105 in edition 05 (section 3).

**Economic camps (alignment: customs union, currency, sanctions, FTA, payments, bloc; the EU as one camp)**

| Camp | Tiles | GDP reach (share of world GDP) | Change since 05 |
|---|---|---|---|
| EU | 42 | 18.6% | not comparable |
| USA | 3 | 30.0% | not comparable |
| RUS | 5 | 2.6% | not comparable |
| ZAF | 4 | 0.4% | not comparable |
| NONE (no alignment tie) | 142 | 48.5% | not comparable |

EU camp: the 27 member states (locked) and 15 tiles of the CFA franc and Comorian franc zones, through France (aligned). USA camp: USA, CAN and MEX (USMCA). RUS camp: RUS, ARM, BLR, KAZ and KGZ (EAEU, locked). ZAF camp: ZAF, LSO, NAM and SWZ (rand area). China has no economic alignment camp in this view (Annex C). The edition 05 "economic" view measured leverage under older rules, so no change can be shown (framework 3.1.0 split alignment from leverage on 04.12.2026).

**Goods-trade leverage: tiles where the holder has the biggest leverage**

| Holder | Biggest (tiles) | Second (tiles) | Third (tiles) | GDP reach of the "biggest" tiles | Edition 05, indicative only |
|---|---|---|---|---|---|
| CHN | 37 | 51 | 24 | 28.2% | 62 tiles / 35.2% |
| EU | 29 | 10 | 13 | 32.5% | 60 / 25.8% |
| USA | 25 | 15 | 18 | 6.7% | 22 / 31.2% |
| RUS | 10 | 12 | 5 | 5.3% | 7 / 2.9% |

The edition 05 figures were computed under different rules (bloc chaining, EU members counted as one camp). The difference comes from the method and **is not a trend**. Tiles where the holder has the biggest leverage:
- CHN: ARE, ARG, AUS, AUT, BHR, BRA, CHL, COD, COG, CZE, DEU, FIN, IDN, IND, ISR, ITA, JPN, KOR, KWT, LUX, LVA, MNG, NZL, PAK, PNG, POL, PRT, PRY, QAT, RWA, SAU, SGP, SVN, URY, UZB, VNM, ZAF.
- EU: AGO, ALB, AND, AZE, BFA, BIH, CHE, CMR, CPV, GAB, GBR, GEO, GHA, GMB, ISL, LBN, MAR, MDA, MKD, MNE, MRT, NGA, NOR, SEN, SRB, SUR, TUN, UKR, USA.
- USA: ATG, BEL, BHS, BLZ, CAN, COL, CRI, DMA, DNK, DOM, ECU, GTM, GUY, HND, HRV, IRL, JAM, LTU, MEX, NIC, PAN, PER, SLV, TTO, VCT.
- RUS: ARM, BGR, EGY, EST, FRA, HUN, KAZ, KGZ, TUR, TZA.

Other holders with the biggest leverage over at least one tile: ARE 11 tiles, ZAF 6, SGP 5, IND 3, CHL 2, GBR 2, and 19 others with 1–2 tiles each. 38 tiles have no data.

Alignment and exposure are reported apart, and they differ. Japan, Australia, South Korea, Saudi Arabia, the UAE, Qatar and Singapore are in the US security camp and have no economic alignment camp, yet China holds the biggest goods-trade leverage over each of them. Hungary is in the EU economic camp, yet Russia holds the biggest goods-trade leverage over it. Net economic power (spec §3.2) is computed but not reported: as in edition 05, it measures import exposure more than power (Annex C).

## 3. Shifts

**No tile shifted because of a move.** No tile changed direct patron or camp on any dimension. No move of the window changed a computed tie (Annex B). The 17 firmness changes of this snapshot, all on security, come from data added since edition 05 or from rule and tool changes. They are listed here so that no reader takes them for moves.

| Tile(s) | Old → new (security) | Cause | Source of the new fact |
|---|---|---|---|
| SAU | USA, aligned → USA, contested (US 44.25, TUR 40) | Structural update. Stage BB recorded the Mecca Joint Defence Agreement (SAU, TUR, PAK; signed 07.08.2026) as a treaty membership, so Türkiye gets a treaty tie. Entry into force is not confirmed (Q-0188) | [Al Jazeera, 07.08.2026](https://www.aljazeera.com/news/2026/8/7/turkiye-saudi-arabi-pakistan-sign-joint-defence-agreement-whats-in-it/) |
| PAK | SAU (US camp), aligned → SAU, contested (TUR 41.75, SAU 40) | Same record. Türkiye's lead of 4% is below the 20% change margin, so Saudi Arabia stays patron | as above · [Pakistan MOFA](https://mofa.gov.pk/press-releases/joint-statement-on-the-state-visit-of-prime-minister-of-the-islamic-republic-of-pakistan-muhammad-shehbaz-sharif-to-the-kingdom-of-saudi-arabia) |
| GRC | USA, aligned → locked | US forces presence recorded (port access), added to the NATO treaty | [EUCOM](https://www.eucom.mil/article/42164/strategic-port-access-aids-support-to-ukraine-austin-tells-greek-defense-minister) |
| UKR | USA, aligned → contested (US 10.25, GBR 10) | UK training mission recorded (observed 05.06.2026). The source places the training "in the UK and overseas", not in Ukraine (Annex C) | [UK government](https://www.gov.uk/government/news/uk-led-operation-interflex-enters-new-phase-of-specialist-training-for-ukraine) |
| BFA, NER, CAF | RUS, aligned → contested | UCDP ingest (08.12.2026) recorded neighbours and mission contributors as forces present, at 25 points each, equal to Russia's | [UCDP 13840](https://ucdp.uu.se/conflict/13840) · [UCDP 13639](https://ucdp.uu.se/conflict/13639) · [UCDP 416](https://ucdp.uu.se/conflict/416) |
| MOZ | RWA, aligned → contested | UCDP ingest: Tanzanian forces (25 points), equal to Rwanda's | [UCDP 14845](https://ucdp.uu.se/conflict/14845) |
| IRQ | IRN, aligned → contested (IRN 25, FRA 25) | UCDP ingest: anti-IS coalition. The US presence was ended at 30.09.2026 | [UCDP 259](https://ucdp.uu.se/conflict/259) · [CENTCOM](https://www.centcom.mil/MEDIA/PUBLIC-RELEASES/Article/4614532/) |
| MMR, SOM, YEM | aligned → contested | Rule fix: split tiles are contested (spec §2, §3.4), as flagged in edition 05 | `tools/board/build.py` |
| USA, CHN, RUS, IRN, RWA | locked → 0, challenger "NONE" | **Tool artefact, not a change.** Camp leaders fall through the hysteresis branch (Annex C) | `tools/board/build.py` |

ASSESSMENT on why it matters: the Gulf rows show where the board would move first if the Mecca pact is confirmed in force. Türkiye would then hold treaty ties equal to or above the US on Saudi Arabia and Pakistan. Both tiles would stay in the US camp, because Türkiye is in it through NATO. The other rows mostly show what the data now hold, not what moved. Several of them (UCDP mission contingents counted as patron ties) are probably wrong under the rules (Annex C).

**Challengers.** Eight tiles with no patron in edition 05 now have a top tie, all from structural data: CMR→NGA, COD→IDN, CYP→GBR, HTI→KEN, LBY→RUS, NGA→USA, OMN→GBR, SYR→USA. The hysteresis rule holds them at no patron for now. If the data stay the same, they take that patron in edition 07 with no move behind them. Several look wrong (Annex C).

## 4. Swing board

By the definition of spec §2, 165 tiles qualify, and 85 of them have neither a security nor an economic patron. The 10 most likely to move next are listed below. ASSESSMENT: the order is a judgement, not a probability.

| # | Tile (dimension, state now) | Player gaining | Lever | Decisive move to watch |
|---|---|---|---|---|
| 1 | SAU (security, contested: USA 44.25, TUR 40) | TUR | Mecca Joint Defence Agreement. The kingdom has been under Houthi fire (05–06.12) with US forces present | Confirmed entry into force of the Mecca pact, or a change in US basing |
| 2 | PAK (security, contested: TUR 41.75, SAU 40; CHN third through arms) | TUR | Same pact plus arms sales. Saudi Arabia is anchored by the Pakistani troops sent in late November | Entry into force of the pact, or a Turkish arms delivery that lifts Türkiye's lead above 20% |
| 3 | IND (economic, no alignment tie; leverage CHN, aligned) | EU; USA | EU FTA signed 16.12.2026. US interim agreement concluded 14.12.2026, not signed | Provisional application of the EU FTA, or signature and entry into force of the US agreement |
| 4 | PRK (security, contested: CHN 40 = RUS 40) | RUS | 2024 mutual-assistance treaty, military cooperation | Verified Russian deployment or base on DPRK soil, or a recorded arms transfer |
| 5 | IRQ (security, contested: IRN 25, FRA 25) | IRN | Militias. The US presence ended on 30.09.2026 | A new US–Iraq security agreement or deployment, or a law integrating or disbanding the militias |
| 6 | LBY (security, no patron; RUS challenger) | RUS | Presence in the east | A Russian presence or defence agreement with Tripoli, or a Turkish deployment recorded on the Tripoli side. Without either, the tool will give LBY to Russia in edition 07 by hysteresis (Annex C) |
| 7 | UKR (security, contested: USA 10.25, GBR 10) | GBR | Training mission | A European reassurance force deployed, or a bilateral treaty with a defence clause in force |
| 8 | DJI (security, contested: USA 25 = CHN 25) | neither in the window | Bases of equal points | A base lease ended, extended or expanded |
| 9 | GEO (leverage contested: EU 0.279, RUS 0.266; no security or alignment patron) | RUS | Trade and energy. The EU delisted Georgia's Kulevi refinery on 17.12 (MV-06-G1-01) | An EU trade measure against Georgia, or a long-term Russian supply contract |
| 10 | TWN (economic: no alignment tie, no leverage data) | JPN | Economic Framework Agreement signed 16.12.2026 (MV-06-G4-01) | Entry into force, or a follow-on agreement with tariff content; a Chinese trade measure in response |

Close behind: SOM (split; TUR 35, USA 25), MNG (leverage CHN ≈ RUS), KHM (leverage VNM = CHN), TUR (leverage RUS, EU and CHN within 20%), ARM (security RUS through the Gyumri base only), SYR (USA challenger), and BRA and SGP (security leaning).

## 5. Forecasts

**Board forecasts of this edition.** These are the official forecasts, run AGG_RT, dated 18.12.2026, frozen in commit 40e828a (values as in `registry/forecasts.csv`). The persistence baseline (`p_status_quo`) is 0.10 for each question. Criteria are in `registry/questions.csv`.

| ID | Question | p (05 → 06) | Deadline | One-line reason |
|---|---|---|---|---|
| Q-0195 | Will the EU–India FTA signed on 16.12.2026 be provisionally applied or enter into force? | new → 0.60 | 31.12.2027 | Provisional application is already authorised. Recent EU FTAs took about 7–14 months from signature to application. Parliament's consent is the main risk |
| Q-0196 | Will the US–India interim trade agreement concluded on 14.12.2026 be signed and enter into force? | new → 0.40 | 30.06.2027 | The text is still to be prepared for signature, but US deals of this kind are implemented fast by proclamation. 6.5 months is tight |
| Q-0197 | Will the end of the Russian base at Gyumri be agreed, notified or completed? | new → 0.04 | 30.06.2028 | The base treaty runs to 2044. Yerevan unwinds Russian presence slowly and by agreement (border handover to 2029) |
| Q-0198 | Will any tile leave the Russia security camp as a result of a move? | new → 0.12 | 31.12.2027 | Seven of the 12 tiles are firm. Russian exits from African clients have followed only defeat or regime collapse |
| Q-0199 | Will Turkish forces be stationed at a base in Syria by invitation of Damascus? | new → 0.20 | 31.12.2027 | Plans for T4 and Palmyra have been reported only from single-side sources since 2025. Stationing in central Syria needs an understanding with Israel that is not in sight |
| Q-0189 | Will Armenia formally notify its withdrawal from the CSTO? | 0.22 → 0.18 | 31.12.2027 | The agreed border handover to 2029 and a possible referendum in autumn 2027 suggest Yerevan is sequencing its exits |
| Q-0194 | Will the US and Azerbaijan sign a contract for, or the US deliver, major defence articles? | 0.25 → 0.27 | 31.12.2027 | The Section 907 determination was published in the Federal Register ([08.12](https://www.federalregister.gov/documents/2026/12/08/2026-24970/presidential-determination-pursuant-to-section-907-of-the-freedom-support-act)). No DSCA notification yet |
| Q-0187 | Will the Australia–Solomon Islands Treaty enter into force? | 0.60 → 0.60 | 30.06.2027 | Parliament in Honiara is adjourned until January. The sister treaties each took about five months |
| Q-0188 | Will the Mecca Joint Defence Agreement enter into force? | 0.78 → 0.78 | 30.06.2027 | Only the deposit remains, but no official date has been found |
| Q-0190 | Will a Russian naval logistics facility in Sudan be established? | 0.08 → 0.08 | 31.12.2027 | No act in the window. The agreement has been unratified for six years |
| Q-0191 | Will the sale of Gazprom Neft's controlling stake in NIS be completed? | 0.35 → 0.35 | 30.06.2027 | No completion licence. Three governments must still act |
| Q-0192 | Will a formed European unit deploy in Ukraine under a multinational force? | 0.12 → 0.12 | 31.12.2027 | Only holiday truces were announced. The force deploys after a ceasefire |
| Q-0193 | Will Mali's security patron stop being Russia through moves? | 0.13 → 0.13 | 31.12.2027 | Africa Corps is unchanged and is Bamako's only tie |

**Resolutions this edition** (v1.0 questions; stage 01 and stage V, 17.12.2026). No board question was resolved.

| ID | Question | Outcome | Last official forecast | Scored? |
|---|---|---|---|---|
| Q-0146 | Knesset approves a new Israeli government in a confidence vote, 18.11–20.12.2026 | YES, 10.12.2026 ([Times of Israel](https://www.timesofisrael.com/gadi-eisenkot-sworn-in-as-israels-15th-prime-minister-ending-netanyahu-era/amp/)) | 0.647 (edition 04, dated 01.12.2026) | Yes, Brier 0.125 |
| Q-0017 | ECB raises the deposit rate at a meeting between 24.09 and 31.12.2026 | YES, 17.12.2026: deposit rate 2.75% from 23.12.2026 ([ECB](https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.mp261217~97b834c192.en.html)) | 0.483 (edition 04) | Yes, Brier 0.267: a miss |
| Q-0019 | EU Council adopts the 22nd sanctions package against Russia by 31.12.2026 | YES, 17.12.2026 (Reg. (EU) 2026/2846, [EUR-Lex](https://eur-lex.europa.eu/eli/reg/2026/2846/oj)); auto-verified by stage V | 0.327 (edition 04) | Yes, Brier 0.453: a miss |

**Headline score** (`01_scores.md`, v1.x cohort): 94 resolved and scored questions (124 forecasts). The official forecast scores Brier 0.183 against 0.429 for the status quo, BSS 0.573 (90% interval 0.487–0.644). On the closed cohort (deadline passed, 81 questions), BSS is 0.533. **Misses:** two of this edition's three resolutions were scored below 0.5 and happened, and the pattern is the same as before. The forecasts lean towards NO: the mean forecast is 0.42 against a YES rate of 0.58. The gap is widest for horizons up to 100 days (0.45 against 0.72). Forecasts between 0.30 and 0.50 resolved YES 67–81% of the time. These figures are indicative below 30 questions per group. No v1.1 or v2.0 question has been resolved yet, so the board forecasts have no score.

## 6. What does not count

Loud statements and threats of the window that changed nothing on the board:

- **07.12.2026, United States.** The US president threatened to pull troops from Europe and Asia and to cut Ukraine funding if Congress let the government shut down ([Arab News, 08.12.2026](https://www.arabnews.com/world/trump-threatens-troop-ukraine-cuts-if-us-govt-shuts-3015594)). Anadolu reported a draft Pentagon order to that effect ([08.12.2026](https://www.aa.com.tr/en/americas/hegseth-drafts-order-to-halt-us-aid-to-ukraine-pull-troops-from-europe-if-government-shuts-down-report/4151252)). The stopgap was signed on 12.12.2026 ([Al Jazeera](https://www.aljazeera.com/news/2026/12/12/trump-signs-spending-bill-averting-last-minute-government-shutdown)). No US presence record ended.
- **10.12.2026, Russia.** The Russian president said Moscow would send additional forces to Kaliningrad ([Der Spiegel, 10.12.2026](https://www.spiegel.de/ausland/russland-wladimir-putin-will-militaerpraesenz-in-kaliningrad-verstaerken-a-c1e519e4-abb1-428a-ac8c-b8eeea131b71), [Al Jazeera, 10.12.2026](https://aljazeera.com/news/2026/12/10/russia-to-deploy-upgraded-military-assets-in-kaliningrad-putin)). No deployment was confirmed, and forces on Russia's own territory change no tie.
- **11–15.12.2026, Ukraine–Russia.** Holiday ceasefires were announced by the US president on 11.12 ([Gulf News](https://gulfnews.com/world/americas/trump-says-putin-agrees-to-holiday-ceasefires-in-ukraine-1.500780668)) and confirmed by both sides on 15.12 for three holiday periods ([Africanews](http://www.africanews.com/2026/12/15/russia-and-ukraine-confirm-ceasefire-over-end-of-year-holidays/)). They are short truces, not a ceasefire agreement. UKR is unchanged (US camp, contested).
- **14.12.2026, US–India.** The US president said the US would sign a trade deal with India ([Anadolu, 14.12.2026](https://www.aa.com.tr/en/americas/us-to-sign-trade-deal-with-india-trump-says-ahead-of-talks-with-modi/4159032)). Several outlets reported it as signed. The joint statement announced only the substantial conclusion of talks ([The Wire](https://thewire.in/trade/modi-trump-announce-substantial-conclusion-of-interim-trade-agreement-talks)). Disputed. It is not a move until it is signed and applied (Q-0196).
- **15.12.2026, TRIPP Accords Declaration.** The US, Armenia, Azerbaijan, Türkiye, Kazakhstan and Uzbekistan signed a declaration to advance the transit route ([RFE/RL, 15.12.2026](https://www.rferl.org/a/trump-tripp-caucasus-central-asia-corridor-trade/33920475.html), [Anadolu, 16.12.2026](https://www.aa.com.tr/en/world/explainer-what-does-the-tripp-accords-declaration-mean-for-the-planned-transit-corridor/4160740)). Neither report describes a binding obligation: the signatories pledge to cooperate on the route (MS G1 read the text as non-binding). The binding layer is the US–Armenia framework of edition 05 (MV-05-G1-01).

---

## Annex A: full board table

Snapshot of edition 06 from `world_board/board.csv` (196 tiles × 3 views). Patron = direct patron. Bloc = top-level bloc. Firmness: 3 locked, 2 aligned, 1 leaning, 0 contested or no data; "(was x)" marks a firmness change since edition 05 (section 3). Margin = top tie ÷ second tie ("—" = no second tie). Eco. = economic alignment. Leverage = goods-trade leverage (top and second holder; exposure, not alignment). NONE = no patron or no data. The table is computed and was not changed by hand. For results that look wrong, see Annex C and `BU_board.md` §5.

| Tile | Name | Sec. patron | Sec. bloc | Sec. firm. | Sec. margin | Eco. patron | Eco. bloc | Eco. firm. | Leverage top | Lev. second | Lev. firm. | Lev. margin |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AFG | Afghanistan | NONE | NONE | 0 | — | NONE | NONE | 0 | NONE | — | 0 | — |
| AGO | Angola | NONE | NONE | 0 | — | NONE | NONE | 0 | EU | CHN | 1 | 1.379 |
| ALB | Albania | USA | USA | 2 | — | NONE | NONE | 0 | EU | CHN | 2 | 1.642 |
| AND | Andorra | NONE | NONE | 0 | — | NONE | NONE | 0 | EU | CHN | 3 | 43.786 |
| ARE | United Arab Emirates | USA | USA | 2 | 7.889 | NONE | NONE | 0 | CHN | IND | 2 | 2.883 |
| ARG | Argentina | USA | USA | 2 | — | NONE | NONE | 0 | CHN | KAZ | 0 | 1.053 |
| ARM | Armenia | RUS | RUS | 2 | — | RUS | RUS | 3 | RUS | VNM | 2 | 1.51 |
| ATG | Antigua and Barbuda | NONE | NONE | 0 | — | NONE | NONE | 0 | USA | GUY | 3 | 6.821 |
| AUS | Australia | USA | USA | 3 | 106.25 | NONE | NONE | 0 | CHN | KOR | 3 | 3.288 |
| AUT | Austria | NONE | NONE | 0 | — | EU | EU | 3 | CHN | USA | 3 | 3.672 |
| AZE | Azerbaijan | TUR | USA | 2 | — | NONE | NONE | 0 | EU | RUS | 0 | 1.19 |
| BDI | Burundi | NONE | NONE | 0 | — | NONE | NONE | 0 | ARE | TZA | 2 | 1.513 |
| BEL | Belgium | USA | USA | 2 | 6.688 | EU | EU | 3 | USA | NOR | 2 | 1.757 |
| BEN | Benin | NONE | NONE | 0 | — | FRA | EU | 2 | IND | USA | 3 | 3.91 |
| BFA | Burkina Faso | RUS | RUS | 0 (was 2) | 1.0 | FRA | EU | 2 | EU | CIV | 1 | 1.299 |
| BGD | Bangladesh | NONE | NONE | 0 | — | NONE | NONE | 0 | NONE | — | 0 | — |
| BGR | Bulgaria | USA | USA | 2 | — | EU | EU | 3 | RUS | CHN | 2 | 2.474 |
| BHR | Bahrain | USA | USA | 2 | 465.0 | NONE | NONE | 0 | CHN | IND | 3 | 4.848 |
| BHS | Bahamas, The | NONE | NONE | 0 | — | NONE | NONE | 0 | USA | CHN | 3 | 60.534 |
| BIH | Bosnia and Herzegovina | NONE | NONE | 0 | — | NONE | NONE | 0 | EU | CHN | 3 | 3.206 |
| BLR | Belarus | RUS | RUS | 3 | 3600.0 | RUS | RUS | 3 | NONE | — | 0 | — |
| BLZ | Belize | NONE | NONE | 0 | — | NONE | NONE | 0 | USA | GTM | 3 | 3.515 |
| BOL | Bolivia | NONE | NONE | 0 | — | NONE | NONE | 0 | CHL | ARG | 0 | 1.174 |
| BRA | Brazil | USA | USA | 1 | 1.29 | NONE | NONE | 0 | CHN | RUS | 0 | 1.178 |
| BRB | Barbados | NONE | NONE | 0 | — | NONE | NONE | 0 | TTO | USA | 2 | 2.004 |
| BRN | Brunei Darussalam | NONE | NONE | 0 | — | NONE | NONE | 0 | MYS | AUS | 1 | 1.463 |
| BTN | Bhutan | NONE | NONE | 0 | — | NONE | NONE | 0 | IND | CHN | 3 | 4.654 |
| BWA | Botswana | NONE | NONE | 0 | — | NONE | NONE | 0 | ZAF | NAM | 3 | 7.024 |
| CAF | Central African Republic | RUS | RUS | 0 (was 2) | 1.0 | FRA | EU | 2 | CMR | USA | 1 | 1.299 |
| CAN | Canada | USA | USA | 2 | — | USA | USA | 2 | USA | AUS | 2 | 2.162 |
| CHE | Switzerland | NONE | NONE | 0 | — | NONE | NONE | 0 | EU | CHN | 3 | 3.396 |
| CHL | Chile | NONE | NONE | 0 | — | NONE | NONE | 0 | CHN | USA | 0 | 1.129 |
| CHN | China | CHN | CHN | 0 (was 3) | — | NONE | NONE | 0 | CHL | TWN | 1 | 1.284 |
| CIV | Cote d'Ivoire | FRA | USA | 2 | — | FRA | EU | 2 | NGA | EU | 0 | 1.174 |
| CMR | Cameroon | NONE | NONE | 0 | 0.0 | FRA | EU | 2 | EU | IND | 2 | 1.606 |
| COD | Congo, Dem. Rep. | NONE | NONE | 0 | 0.0 | NONE | NONE | 0 | CHN | ARE | 0 | 1.039 |
| COG | Congo, Rep. | NONE | NONE | 0 | — | FRA | EU | 2 | CHN | EU | 2 | 2.261 |
| COL | Colombia | USA | USA | 2 | — | NONE | NONE | 0 | USA | CHN | 1 | 1.418 |
| COM | Comoros | NONE | NONE | 0 | — | FRA | EU | 2 | PAK | IND | 2 | 1.911 |
| CPV | Cabo Verde | NONE | NONE | 0 | — | NONE | NONE | 0 | EU | SAU | 3 | 3.095 |
| CRI | Costa Rica | NONE | NONE | 0 | — | NONE | NONE | 0 | USA | CHN | 3 | 6.93 |
| CUB | Cuba | USA | USA | 2 | — | NONE | NONE | 0 | NONE | — | 0 | — |
| CYP | Cyprus | NONE | NONE | 0 | 0.0 | EU | EU | 3 | ISR | UKR | 2 | 2.574 |
| CZE | Czechia | USA | USA | 2 | — | EU | EU | 3 | CHN | RUS | 3 | 4.725 |
| DEU | Germany | USA | USA | 3 | — | EU | EU | 3 | CHN | USA | 2 | 1.5 |
| DJI | Djibouti | USA | USA | 0 | 1.0 | NONE | NONE | 0 | ETH | SAU | 0 | 1.004 |
| DMA | Dominica | NONE | NONE | 0 | — | NONE | NONE | 0 | USA | TTO | 2 | 2.246 |
| DNK | Denmark | USA | USA | 2 | 37.812 | EU | EU | 3 | USA | NOR | 0 | 1.198 |
| DOM | Dominican Republic | NONE | NONE | 0 | — | NONE | NONE | 0 | USA | CHN | 3 | 3.6 |
| DZA | Algeria | NONE | NONE | 0 | 1.444 | NONE | NONE | 0 | NONE | — | 0 | — |
| ECU | Ecuador | NONE | NONE | 0 | — | NONE | NONE | 0 | USA | CHN | 2 | 1.934 |
| EGY | Egypt, Arab Rep. | USA | USA | 2 | 2.051 | NONE | NONE | 0 | RUS | EU | 0 | 1.173 |
| ERI | Eritrea | NONE | NONE | 0 | — | NONE | NONE | 0 | NONE | — | 0 | — |
| ESP | Spain | USA | USA | 3 | 33.956 | EU | EU | 3 | GBR | USA | 3 | 5.203 |
| EST | Estonia | USA | USA | 2 | — | EU | EU | 3 | RUS | CHN | 2 | 1.688 |
| ETH | Ethiopia | NONE | NONE | 0 | — | NONE | NONE | 0 | MAR | CHN | 2 | 1.91 |
| FIN | Finland | USA | USA | 2 | — | EU | EU | 3 | CHN | NOR | 0 | 1.188 |
| FJI | Fiji | AUS | USA | 2 | — | NONE | NONE | 0 | SGP | AUS | 2 | 1.805 |
| FRA | France | USA | USA | 2 | — | EU | EU | 3 | RUS | CHN | 2 | 1.763 |
| FSM | Micronesia, Fed. Sts. | USA | USA | 2 | — | NONE | NONE | 0 | NONE | — | 0 | — |
| GAB | Gabon | FRA | USA | 2 | — | FRA | EU | 2 | EU | CHN | 2 | 1.682 |
| GBR | United Kingdom | USA | USA | 3 | — | NONE | NONE | 0 | EU | CHN | 0 | 1.188 |
| GEO | Georgia | NONE | NONE | 0 | — | NONE | NONE | 0 | EU | RUS | 0 | 1.05 |
| GHA | Ghana | NONE | NONE | 0 | — | NONE | NONE | 0 | EU | RUS | 2 | 2.383 |
| GIN | Guinea | NONE | NONE | 0 | — | NONE | NONE | 0 | NONE | — | 0 | — |
| GMB | Gambia, The | NONE | NONE | 0 | — | NONE | NONE | 0 | EU | SEN | 0 | 1.017 |
| GNB | Guinea-Bissau | NONE | NONE | 0 | — | FRA | EU | 2 | NONE | — | 0 | — |
| GNQ | Equatorial Guinea | NONE | NONE | 0 | — | FRA | EU | 2 | NONE | — | 0 | — |
| GRC | Greece | USA | USA | 3 (was 2) | 4.074 | EU | EU | 3 | IRQ | CHN | 1 | 1.349 |
| GRD | Grenada | NONE | NONE | 0 | — | NONE | NONE | 0 | CYM | USA | 0 | 1.062 |
| GTM | Guatemala | NONE | NONE | 0 | — | NONE | NONE | 0 | USA | CHN | 2 | 2.779 |
| GUY | Guyana | NONE | NONE | 0 | — | NONE | NONE | 0 | USA | TTO | 2 | 2.206 |
| HND | Honduras | USA | USA | 2 | — | NONE | NONE | 0 | USA | CHN | 3 | 5.903 |
| HRV | Croatia | USA | USA | 2 | — | EU | EU | 3 | USA | AZE | 1 | 1.33 |
| HTI | Haiti | NONE | NONE | 0 | 0.0 | NONE | NONE | 0 | NONE | — | 0 | — |
| HUN | Hungary | USA | USA | 2 | 4.093 | EU | EU | 3 | RUS | CHN | 2 | 1.822 |
| IDN | Indonesia | NONE | NONE | 0 | 1.143 | NONE | NONE | 0 | CHN | SGP | 2 | 2.773 |
| IND | India | NONE | NONE | 0 | — | NONE | NONE | 0 | CHN | RUS | 2 | 2.01 |
| IRL | Ireland | NONE | NONE | 0 | — | EU | EU | 3 | USA | ISR | 2 | 1.979 |
| IRN | Iran, Islamic Rep. | IRN | IRN | 0 (was 3) | — | NONE | NONE | 0 | ARE | CHN | 2 | 1.785 |
| IRQ | Iraq | IRN | IRN | 0 (was 2) | 1.0 | NONE | NONE | 0 | THA | IND | 2 | 1.915 |
| ISL | Iceland | USA | USA | 2 | — | NONE | NONE | 0 | EU | NOR | 2 | 1.845 |
| ISR | Israel | USA | USA | 2 | — | NONE | NONE | 0 | CHN | EU | 1 | 1.317 |
| ITA | Italy | USA | USA | 3 | 135.769 | EU | EU | 3 | CHN | USA | 0 | 1.143 |
| JAM | Jamaica | NONE | NONE | 0 | — | NONE | NONE | 0 | USA | BRA | 3 | 7.119 |
| JOR | Jordan | USA | USA | 2 | — | NONE | NONE | 0 | SAU | CHN | 0 | 1.017 |
| JPN | Japan | USA | USA | 3 | 127.941 | NONE | NONE | 0 | CHN | USA | 3 | 3.624 |
| KAZ | Kazakhstan | RUS | RUS | 2 | 30.759 | RUS | RUS | 3 | RUS | CHN | 2 | 1.578 |
| KEN | Kenya | USA | USA | 2 | — | NONE | NONE | 0 | ARE | RUS | 0 | 1.19 |
| KGZ | Kyrgyz Republic | RUS | RUS | 3 | — | RUS | RUS | 3 | RUS | CHN | 2 | 1.645 |
| KHM | Cambodia | CHN | CHN | 2 | — | NONE | NONE | 0 | VNM | CHN | 0 | 1.001 |
| KIR | Kiribati | NONE | NONE | 0 | — | NONE | NONE | 0 | NONE | — | 0 | — |
| KNA | St. Kitts and Nevis | NONE | NONE | 0 | — | NONE | NONE | 0 | NONE | — | 0 | — |
| KOR | Korea, Rep. | USA | USA | 3 | 123.714 | NONE | NONE | 0 | CHN | USA | 2 | 2.767 |
| KWT | Kuwait | USA | USA | 2 | 7.806 | NONE | NONE | 0 | CHN | IND | 3 | 3.241 |
| LAO | Lao PDR | NONE | NONE | 0 | — | NONE | NONE | 0 | THA | CHN | 2 | 1.773 |
| LBN | Lebanon | IRN | IRN | 2 | — | NONE | NONE | 0 | EU | CHN | 0 | 1.199 |
| LBR | Liberia | NONE | NONE | 0 | — | NONE | NONE | 0 | CIV | IND | 1 | 1.367 |
| LBY | Libya | NONE | NONE | 0 | 0.0 | NONE | NONE | 0 | NONE | — | 0 | — |
| LCA | St. Lucia | NONE | NONE | 0 | — | NONE | NONE | 0 | NONE | — | 0 | — |
| LIE | Liechtenstein | NONE | NONE | 0 | — | NONE | NONE | 0 | NONE | — | 0 | — |
| LKA | Sri Lanka | NONE | NONE | 0 | — | NONE | NONE | 0 | ARE | CHN | 1 | 1.256 |
| LSO | Lesotho | NONE | NONE | 0 | — | ZAF | ZAF | 2 | ZAF | EU | 3 | 12.748 |
| LTU | Lithuania | USA | USA | 2 | — | EU | EU | 3 | USA | NOR | 1 | 1.236 |
| LUX | Luxembourg | USA | USA | 2 | — | EU | EU | 3 | CHN | USA | 3 | 3.388 |
| LVA | Latvia | USA | USA | 2 | — | EU | EU | 3 | CHN | VNM | 0 | 1.066 |
| MAR | Morocco | USA | USA | 2 | 5.833 | NONE | NONE | 0 | EU | CHN | 3 | 4.167 |
| MCO | Monaco | NONE | NONE | 0 | — | NONE | NONE | 0 | NONE | — | 0 | — |
| MDA | Moldova | RUS | RUS | 2 | — | NONE | NONE | 0 | EU | CHN | 2 | 2.57 |
| MDG | Madagascar | NONE | NONE | 0 | — | NONE | NONE | 0 | OMN | IND | 0 | 1.015 |
| MDV | Maldives | NONE | NONE | 0 | — | NONE | NONE | 0 | OMN | SGP | 2 | 2.575 |
| MEX | Mexico | NONE | NONE | 0 | — | USA | USA | 2 | USA | CHN | 2 | 2.631 |
| MHL | Marshall Islands | USA | USA | 2 | — | NONE | NONE | 0 | NONE | — | 0 | — |
| MKD | North Macedonia | USA | USA | 2 | — | NONE | NONE | 0 | EU | CHN | 2 | 2.229 |
| MLI | Mali | RUS | RUS | 2 | — | FRA | EU | 2 | SEN | CIV | 0 | 1.065 |
| MLT | Malta | NONE | NONE | 0 | — | EU | EU | 3 | KOR | TWN | 2 | 2.2 |
| MMR | Myanmar | RUS | RUS | 0 (was 2) | — | NONE | NONE | 0 | SGP | CHN | 0 | 1.486 |
| MNE | Montenegro | USA | USA | 2 | — | NONE | NONE | 0 | EU | CHN | 2 | 1.912 |
| MNG | Mongolia | NONE | NONE | 0 | — | NONE | NONE | 0 | CHN | RUS | 0 | 1.013 |
| MOZ | Mozambique | RWA | RWA | 0 (was 2) | 1.0 | NONE | NONE | 0 | ARE | ZAF | 1 | 1.35 |
| MRT | Mauritania | NONE | NONE | 0 | — | NONE | NONE | 0 | EU | ARE | 2 | 2.256 |
| MUS | Mauritius | NONE | NONE | 0 | — | NONE | NONE | 0 | ARE | CHN | 2 | 1.716 |
| MWI | Malawi | NONE | NONE | 0 | — | NONE | NONE | 0 | ARE | CHN | 2 | 2.466 |
| MYS | Malaysia | NONE | NONE | 0 | — | NONE | NONE | 0 | AUS | SGP | 1 | 1.352 |
| NAM | Namibia | NONE | NONE | 0 | — | ZAF | ZAF | 2 | ZAF | CHN | 1 | 1.328 |
| NER | Niger | RUS | RUS | 0 (was 2) | 1.0 | FRA | EU | 2 | IND | CHN | 2 | 2.062 |
| NGA | Nigeria | NONE | NONE | 0 | 0.0 | NONE | NONE | 0 | EU | CHN | 3 | 3.845 |
| NIC | Nicaragua | RUS | RUS | 2 | — | NONE | NONE | 0 | USA | CHN | 3 | 6.852 |
| NLD | Netherlands | USA | USA | 2 | — | EU | EU | 3 | CAN | USA | 0 | 1.027 |
| NOR | Norway | USA | USA | 2 | 148.824 | NONE | NONE | 0 | EU | CHN | 3 | 3.297 |
| NPL | Nepal | NONE | NONE | 0 | — | NONE | NONE | 0 | NONE | — | 0 | — |
| NRU | Naoero | NONE | NONE | 0 | — | NONE | NONE | 0 | NONE | — | 0 | — |
| NZL | New Zealand | USA | USA | 2 | — | NONE | NONE | 0 | CHN | KOR | 2 | 1.82 |
| OMN | Oman | NONE | NONE | 0 | 0.0 | NONE | NONE | 0 | ARE | SAU | 1 | 1.206 |
| PAK | Pakistan | SAU | USA | 0 (was 2) | 0.958 | NONE | NONE | 0 | CHN | ARE | 2 | 2.336 |
| PAN | Panama | USA | USA | 2 | — | NONE | NONE | 0 | USA | CHN | 2 | 2.209 |
| PER | Peru | NONE | NONE | 0 | — | NONE | NONE | 0 | USA | CHN | 0 | 1.106 |
| PHL | Philippines | USA | USA | 3 | 8.452 | NONE | NONE | 0 | JPN | CHN | 1 | 1.427 |
| PLW | Palau | USA | USA | 2 | — | NONE | NONE | 0 | NONE | — | 0 | — |
| PNG | Papua New Guinea | AUS | USA | 2 | — | NONE | NONE | 0 | CHN | AUS | 0 | 1.13 |
| POL | Poland | USA | USA | 3 | — | EU | EU | 3 | CHN | USA | 2 | 2.541 |
| PRK | Korea, Dem. People's Rep. | CHN | CHN | 0 | 1.0 | NONE | NONE | 0 | NONE | — | 0 | — |
| PRT | Portugal | USA | USA | 2 | — | EU | EU | 3 | CHN | BRA | 1 | 1.452 |
| PRY | Paraguay | NONE | NONE | 0 | — | NONE | NONE | 0 | CHN | BRA | 2 | 2.436 |
| PSE | West Bank and Gaza | NONE | NONE | 0 | — | NONE | NONE | 0 | ISR | CHN | 3 | 9.303 |
| QAT | Qatar | USA | USA | 2 | 2.28 | NONE | NONE | 0 | CHN | IND | 2 | 2.444 |
| ROU | Romania | USA | USA | 3 | 20.533 | EU | EU | 3 | KAZ | CAN | 2 | 2.301 |
| RUS | Russian Federation | RUS | RUS | 0 (was 3) | — | RUS | RUS | 3 | NONE | — | 0 | — |
| RWA | Rwanda | RWA | RWA | 0 (was 3) | — | NONE | NONE | 0 | CHN | IND | 0 | 1.001 |
| SAU | Saudi Arabia | USA | USA | 0 (was 2) | 1.106 | NONE | NONE | 0 | CHN | EU | 2 | 2.638 |
| SDN | Sudan | NONE | NONE | 0 | — | NONE | NONE | 0 | NONE | — | 0 | — |
| SEN | Senegal | NONE | NONE | 0 | — | FRA | EU | 2 | EU | NGA | 2 | 1.623 |
| SGP | Singapore | DEU | USA | 1 | 1.212 | NONE | NONE | 0 | CHN | TWN | 2 | 2.044 |
| SLB | Solomon Islands | NONE | NONE | 0 | — | NONE | NONE | 0 | NONE | — | 0 | — |
| SLE | Sierra Leone | NONE | NONE | 0 | — | NONE | NONE | 0 | NONE | — | 0 | — |
| SLV | El Salvador | NONE | NONE | 0 | — | NONE | NONE | 0 | USA | CHN | 2 | 2.905 |
| SMR | San Marino | NONE | NONE | 0 | — | NONE | NONE | 0 | NONE | — | 0 | — |
| SOM | Somalia, Fed. Rep. | TUR | USA | 0 (was 2) | 1.4 | NONE | NONE | 0 | NONE | — | 0 | — |
| SRB | Serbia | CHN | CHN | 2 | 5.083 | NONE | NONE | 0 | EU | RUS | 2 | 2.468 |
| SSD | South Sudan | NONE | NONE | 0 | — | NONE | NONE | 0 | NONE | — | 0 | — |
| STP | Sao Tome and Principe | NONE | NONE | 0 | — | NONE | NONE | 0 | JPN | TGO | 1 | 1.25 |
| SUR | Suriname | NONE | NONE | 0 | — | NONE | NONE | 0 | EU | USA | 0 | 1.11 |
| SVK | Slovak Republic | USA | USA | 2 | — | EU | EU | 3 | VNM | RUS | 0 | 1.189 |
| SVN | Slovenia | USA | USA | 2 | — | EU | EU | 3 | CHN | CHE | 2 | 1.745 |
| SWE | Sweden | USA | USA | 2 | — | EU | EU | 3 | GBR | NOR | 1 | 1.354 |
| SWZ | Eswatini | NONE | NONE | 0 | — | ZAF | ZAF | 2 | ZAF | IND | 3 | 12.258 |
| SYC | Seychelles | NONE | NONE | 0 | — | NONE | NONE | 0 | ARE | EU | 3 | 6.867 |
| SYR | Syrian Arab Republic | NONE | NONE | 0 | 0.0 | NONE | NONE | 0 | NONE | — | 0 | — |
| TCD | Chad | NONE | NONE | 0 | — | FRA | EU | 2 | NONE | — | 0 | — |
| TGO | Togo | NONE | NONE | 0 | — | FRA | EU | 2 | ARE | IND | 3 | 3.308 |
| THA | Thailand | USA | USA | 2 | 1.939 | NONE | NONE | 0 | MYS | CHN | 0 | 1.098 |
| TJK | Tajikistan | RUS | RUS | 3 | 2.6 | NONE | NONE | 0 | KAZ | CHN | 3 | 3.44 |
| TKM | Turkmenistan | NONE | NONE | 0 | — | NONE | NONE | 0 | NONE | — | 0 | — |
| TLS | Timor-Leste | NONE | NONE | 0 | — | NONE | NONE | 0 | SGP | IND | 0 | 1.013 |
| TON | Tonga | NONE | NONE | 0 | — | NONE | NONE | 0 | SGP | HKG | 3 | 3.088 |
| TTO | Trinidad and Tobago | NONE | NONE | 0 | — | NONE | NONE | 0 | USA | EU | 3 | 3.281 |
| TUN | Tunisia | USA | USA | 2 | — | NONE | NONE | 0 | EU | RUS | 2 | 2.117 |
| TUR | Turkiye | USA | USA | 2 | — | NONE | NONE | 0 | RUS | EU | 0 | 1.164 |
| TUV | Tuvalu | NONE | NONE | 0 | — | NONE | NONE | 0 | NONE | — | 0 | — |
| TWN | Taiwan | USA | USA | 2 | 64.0 | NONE | NONE | 0 | NONE | — | 0 | — |
| TZA | Tanzania | NONE | NONE | 0 | — | NONE | NONE | 0 | RUS | ARE | 1 | 1.211 |
| UGA | Uganda | NONE | NONE | 0 | — | NONE | NONE | 0 | ARE | RUS | 2 | 2.055 |
| UKR | Ukraine | USA | USA | 0 (was 2) | 1.025 | NONE | NONE | 0 | EU | CHN | 2 | 2.426 |
| URY | Uruguay | NONE | NONE | 0 | — | NONE | NONE | 0 | CHN | ARG | 2 | 1.682 |
| USA | United States | USA | USA | 0 (was 3) | — | USA | USA | 3 | EU | CAN | 1 | 1.416 |
| UZB | Uzbekistan | NONE | NONE | 0 | — | NONE | NONE | 0 | CHN | KAZ | 1 | 1.203 |
| VCT | St. Vincent and the Grenadines | NONE | NONE | 0 | — | NONE | NONE | 0 | USA | CHN | 3 | 10.978 |
| VEN | Venezuela, RB | NONE | NONE | 0 | — | NONE | NONE | 0 | NONE | — | 0 | — |
| VNM | Viet Nam | NONE | NONE | 0 | — | NONE | NONE | 0 | CHN | KOR | 1 | 1.448 |
| VUT | Vanuatu | NONE | NONE | 0 | — | NONE | NONE | 0 | NONE | — | 0 | — |
| WSM | Samoa | NONE | NONE | 0 | — | NONE | NONE | 0 | SGP | NZL | 3 | 8.612 |
| XKX | Kosovo | USA | USA | 2 | — | NONE | NONE | 0 | NONE | — | 0 | — |
| YEM | Yemen, Rep. | IRN | IRN | 0 (was 2) | — | NONE | NONE | 0 | NONE | — | 0 | — |
| ZAF | South Africa | NONE | NONE | 0 | — | ZAF | ZAF | 3 | CHN | EU | 1 | 1.483 |
| ZMB | Zambia | NONE | NONE | 0 | — | NONE | NONE | 0 | ZAF | ARE | 0 | 1.095 |
| ZWE | Zimbabwe | NONE | NONE | 0 | — | NONE | NONE | 0 | ZAF | MUS | 2 | 2.627 |

## Annex B: moves register of the window (04.12–17.12.2026)

Moves from the world graph (`world_graph/events.jsonl`, read through the graph index). Nine moves are dated in the window, and five more were recorded in it with earlier dates. None is flagged decisive. "Counted" means the move changed a computed tie in this snapshot. Outlets in `sources/harvest/no_republish.txt` are not linked.

**Dated in the window**

| ID | Date | Actor → tile | Type (dimension) | Status | What it did | Counted on the board | Sources |
|---|---|---|---|---|---|---|---|
| MV-20261206-01 | 05.12.2026 | SAU → YEM (Houthis) | Force used (security) | executed | Saudi-led air operation against Houthi launchers and sites after Houthi attacks on Saudi ports and the Riyadh region | No: force used is not a tie indicator; YEM stays IRN camp (split, contested) | [Arab News](https://www.arabnews.com/saudi-arabia/coalition-launches-military-operation-against-houthis-amid-escalating-hostilities-3015302) · [Middle East Eye](https://www.middleeasteye.net/news/Houthis-strike-Saudi-Red-Sea-port-attacks-kingdom-infrastructure-escalate) |
| MV-20261208-02 | 06.12.2026 | Houthis → SAU | Force used (security) | executed | Drone strike on the Faisaliah Tower in Riyadh, limited damage. Answers MV-20261206-01 | No | [Al-Monitor](https://www.al-monitor.com/originals/2026/12/riyadhs-iconic-faisaliah-tower-struck-drone-houthi-attack) · [Anadolu](https://www.aa.com.tr/en/middle-east/saudi-led-coalition-says-it-intercepted-houthi-missile-targeting-riyadh-region/4151182) |
| MV-20261208-01 | 07.12.2026 | GBR → CHE | Treaty (economic) | signed | Updated UK–Switzerland FTA signed in London | No: not in force | [UK government](https://www.gov.uk/government/news/pm-meeting-with-president-parmelin-of-the-swiss-confederation-7-december-2026) · [Anadolu](https://www.aa.com.tr/en/europe/uk-switzerland-sign-updated-free-trade-agreement-in-london/4151190) |
| MV-06-G2-01 | 14.12.2026 | ISR → LBN (Hezbollah) | Force used (security) | executed | Air strikes on underground Hezbollah weapons sites in the Bekaa, the first approved by the new Israeli government | No: LBN stays IRN camp (Hezbollah presence) | [Al Jazeera](https://www.aljazeera.com/news/2026/12/15/israel-strikes-lebanon-in-first-attack-under-new-eisenkot-government) · [The Defense Post](https://thedefensepost.com/2026/12/15/israel-hezbollah-weapons-sites/) |
| MV-06-G1-02 | 15.12.2026 | EU → BIH, MNE | Arms (security) | in force | European Peace Facility measures, non-lethal (EUR 95 m in total with Ghana; Montenegro EUR 33 m) | No: non-lethal assistance is not a tie indicator | [Council of the EU](https://www.consilium.europa.eu/en/press/press-releases/2026/12/15/european-peace-facility-council-adopts-assistance-measures-for-bosnia-and-herzegovina-ghana-and-montenegro-worth-95-million/) |
| MV-06-G1-03 | 16.12.2026 | EU → IND | Trade measure (economic) | signed | EU–India FTA signed in Brussels; Parliament consent pending | No: not in force (Q-0195) | [Washington Times (AP)](https://www.washingtontimes.com/news/2026/dec/16/india-eu-sign-mother-deals-build-trade-partnerships-away-united/) · [Business Standard](https://www.business-standard.com/economy/news/india-belgium-strategic-partnership-modi-de-wever-mobility-investment-energy-126121601414_1.html) |
| MV-06-G4-01 | 16.12.2026 | JPN → TWN | Trade bloc (economic, technology) | signed | Japan–Taiwan Economic Framework Agreement signed through the two exchange associations; no tariff liberalisation; China protested | No: not in force; TWN has no leverage data | [Taipei Times](https://www.taipeitimes.com/News/front/archives/2026/12/17/2003869604) · [Anadolu](https://www.aa.com.tr/en/asia-pacific/china-lodges-protest-over-signing-of-japan-taiwan-economic-framework-agreement/4162746) |
| MV-06-G1-01 | 17.12.2026 | EU → RUS | Finance (economic) | in force | 22nd sanctions package (Reg. (EU) 2026/2846, Dec. (CFSP) 2026/2847); Georgia's Kulevi refinery delisted in the same package (effective 25.01.2027) | No: sanctions are not a leverage channel; RUS is a camp leader | [EUR-Lex](https://eur-lex.europa.eu/eli/reg/2026/2846/oj) · [OC Media (Kulevi)](https://oc-media.org/eu-removes-georgias-kulevi-refinery-from-sanctions-list-says-operator-stopped-using-russian-oil/) |
| MV-06-G1-04 | 17.12.2026 | EU → KGZ | Finance (economic) | in force | Anti-circumvention tool activated for Kyrgyz crypto-asset providers (answers MV-06-G1-01). Act text not read; stage 08 could not confirm the measure in the adopted act (EUR-Lex and The Diplomat not readable; proposed by the Commission on 23.11.2026) | No: no finance channel; KGZ stays RUS camp, locked | [EUR-Lex](https://eur-lex.europa.eu/eli/reg/2026/2846/oj) · [The Diplomat](https://thediplomat.com/2026/12/the-eu-activates-crypto-anti-circumvention-tool-for-kyrgyzstan/) |

**Recorded in the window, dated earlier**

| ID | Date | Actor → tile | Type (dimension) | Status | What it did | Counted on the board | Sources |
|---|---|---|---|---|---|---|---|
| MV-20261205-02 | 28.11.2026 | PAK → SAU | Presence (security) | executed | Pakistani troops sent to Saudi Arabia under "agreed commitments and the established framework of defence cooperation" (army statement; no agreement named); numbers not stated | Recorded as forces present, but no tie: PAK has less military weight than SAU | [Dawn](https://www.dawn.com/news/2047878/pakistani-troops-given-send-off-as-they-head-to-saudi-arabia-to-bolster-its-defence-ispr) · [TimesLIVE](https://www.timeslive.co.za/news/world/2026-11-29-pakistani-troops-deployed-to-boost-saudi-security/) |
| MV-20261204-01 | 29.11.2026 | USA → IRN | Force used (security) | executed | US aircraft destroyed an IRGC sea vessel trying to lay mines in Hormuz (per CENTCOM) | No | [DVIDS](https://www.dvidshub.net/news/580363) · [Gulf News](https://gulfnews.com/world/mena/us-strikes-iranian-sea-drone-in-strait-of-hormuz-over-alleged-mine-laying-attempt-1.500765588) |
| MV-20261212-01 | 13.10.2026 | USA → JAM | Treaty (security) | executed | First flight of third-country deportees under a June 2026 memorandum (text unpublished) | No | [Al Jazeera](https://aljazeera.com/news/2026/10/14/jamaica-accepts-first-flight-of-third-country-deportations-from-us) · [The Gleaner](http://jamaica-gleaner.com/article/news/20261211/tcn-heat-un-calls-jamaica-make-deal-public-raises-red-flag-over-treatment) |
| MV-20261212-02 | 01.05.2026 | USA → CUB | Finance (economic) | in force | Executive order 14404: IEEPA sanctions programme on those responsible for repression in Cuba | No: no finance channel; CUB has no leverage data | [Federal Register](https://www.federalregister.gov/documents/2026/05/07/2026-09173/imposing-sanctions-on-those-responsible-for-repression-in-cuba-and-for-threats-to-united-states) · [OFAC](https://ofac.treasury.gov/faqs/1251) |
| MV-20261216-01 | 28.09.2026 | EU → CPV | Arms (security) | in force | Second European Peace Facility measure for Cabo Verde (EUR 60 m, non-lethal) | No: non-lethal assistance | [Council of the EU](https://www.consilium.europa.eu/en/press/press-releases/2026/09/28/european-peace-facility-council-adopts-assistance-measure-to-support-defence-capacities-of-cabo-verde/) |

One move of the window was retracted: MV-20261204-02, an Israeli strike in southern Syria, 04.12.2026. Its source links were truncated, and the act may be filed again. One relation that is not a move type was filed: Colombia broke diplomatic relations with Cuba and Nicaragua (valid from 15.12.2026; [Al Jazeera](https://www.aljazeera.com/video/newsfeed/2026/12/15/colombia-severs-diplomatic-ties-with-cuba-and-nicaragua), [Euronews](https://www.euronews.com/2026/12/15/colombia-cuts-diplomatic-ties-with-cuba-and-nicaragua-president-de-la-espriella-says)). It adds no tie under the rules.

## Annex C: method notes and data gaps

**Method.** Methodology v2.0, second edition. The board is computed with `python3 -m tools.board build` from the world graph (schema 4; memberships, presence, arms shares, trade flows and moves) and the rule tables in `world_board/` (`weights.csv`, `instrument_leads.csv`). A computed camp is never changed by hand (CLAUDE.md rule 3.19). Since framework 3.1.0 (04.12.2026), the economic dimension has two views: alignment camps and goods-trade leverage. One forecasting session per edition gives the official forecast (run AGG_RT). v1.x questions (92 active) keep their last official forecast until resolved and are scored as their own cohort.

**Tool and rule issues** (from `BU_board.md` §5; none changed by hand; for an approved proposal or the quarterly review):
- **Camp leaders.** USA, CHN, RUS, IRN and RWA show firmness 0 with challenger "NONE". The cause is the hysteresis branch in `tools/board/build.py`. Unless fixed, edition 07 would log a change to NONE for every leader. Listed in `AUTOPILOT_INBOX.md`.
- **UCDP mission contingents.** Secondary warring parties are counted as forces present (25 points). This lowers firmness on CAF, BFA, NER, MOZ and IRQ, and creates doubtful challengers (COD→IDN, HTI→KEN, CMR→NGA, NGA→USA). Peacekeeping contributors and coalition partners are not patron ties.
- **Split tiles.** LBY's Russian challenger comes from a presence in the east. By spec §2, the tile follows the authority holding the capital. Hysteresis would make Russia the patron in edition 07.
- **Mecca pact.** It is recorded from signature (07.08.2026), while entry into force is unconfirmed, and edition 05 did not count it for that reason. There are also two instrument nodes for the 2025 Saudi–Pakistan treaty (counted once). The date of Türkiye's gazette publication is disputed: 14.11.2026 per one report, 27.11.2026 per the edition 05 move record.
- **Sovereign enclaves and contested bases.** CYP (UK Sovereign Base Areas → GBR challenger), CUB (Guantánamo) and MDA (Transnistria) are still open from edition 05.
- **EU missions.** The EU has no military weight, so EUFOR Althea gives BIH no tie.
- **UKR.** The GBR tie on UKR (section 3) rests on a UK government page of 05.06.2026 that describes Operation Interflex training "in the UK and overseas" and does not place UK trainers in Ukraine. Under the rules (trainers present on the tile), the tie may be wrong; to recheck from a primary source (stage 08).
- **SYR and IRQ.** The US challenger on SYR and the French tie on IRQ rest on UCDP coalition rows to 2025. Press reports say the last US bases in Syria were handed over by April 2026.

**Data gaps.**
- **Economic alignment:** 142 tiles have no alignment tie. China has no alignment camp: RCEP, the China–ASEAN FTA and other multilateral blocs have no lead, and 25 sanctions-regime nodes have no memberships. The EU–Mercosur interim agreement (provisionally applied since 01.05.2026 per the European Commission) is missing from the graph. Seven CPTPP memberships are pending because dfat.gov.au could not be reached.
- **Pending claims:** 13 claims were not decided because their sources could not be reached (CPTPP ×7, the EGY government, the RUS power-projection measure, the AND, ARM, BGD and BTN governments). The board was built without them.
- **Security ties:** 103 of 196 tiles have no security patron. Arms-supplier shares cover only the 40 largest recipients (SIPRI, March 2026).
- **Leverage:** 38 tiles have no data (among them TWN, BLR, CUB, VEN, PRK, SYR, LBY, YEM and SDN). Flows are from 2023, and the UN Comtrade refresh was skipped (no key). Substitutability is computed but not applied, which produces results such as Chile as China's top holder (copper) with 16.8% GDP reach. Re-export hubs (ARE, SGP, OMN, THA) appear as holders.
- **Finance, services, technology control:** not measured. Finance moves (EU 22nd package, the Kyrgyz crypto tool, US Cuba sanctions) cannot enter the board.
- **Net economic power:** computed, but it ranks large importers last and Taiwan (no reported imports) first. It is not a result to quote.
- **Sweep coverage:** all five sweeps (MS G1–G5) were partial. There were no primary-source checks on most tiles, and locked tiles were not searched one by one. The search tool returned little dated December 2026, so the absence of a move is weak evidence. GDELT event dyads were missing for 04–17.12 (harvester source failing). Not filed for lack of sources or status, to recheck in the next window: the US–India interim agreement (signature), the US–Colombia trade framework (16.12, not signed), the Georgia–Azerbaijan gas contract (date conflict), Nigeria–China refinery and LNG deals, and the US suspension of AGOA access for South Africa and Rwanda (effective 01.01.2027; form of the act not stated).
- **Comparison and momentum:** there are two snapshots. Economic and leverage views cannot be compared with edition 05, and the 6-month momentum of spec §4 needs more editions.
- **Tool:** `tools.graph changes` still crashes on the retracted move MV-20261204-02 (`AUTOPILOT_INBOX.md`). Stages BU and 07 read the moves from the graph index.
- **Report format:** this report follows `prompts/07_report_v2.md`. v2.0 editions have no stage 06, so there is no crowd comparison and no `07_annex_benchmarks.md`. No PDF was made.
