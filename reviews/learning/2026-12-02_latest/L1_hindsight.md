# L1 — Hindsight audit of reports (scope `latest`)

Run: 02.12.2026 · stage L1 · framework 2.0.1 · methodology in force v1.1 · model claude-opus-5-5 · commit at start 61d1c8a · unattended autopilot run (AUTO mode).

**Scope resolution.** `latest` resolves to **edition 03** (state date 16.11.2026, 16 days before this audit). It is the most recent edition whose state date is at least 14 days in the past (`prompts/learning/L1_hindsight.md`). Edition 04 (state date 30.11.2026) is only 2 days old, so it is not audited. It serves only as a **dated source of hindsight facts**: its `02_facts/G1–G4.md` records (each with date, publisher, URL and rating, cited below as `ed.04 G1-0xx`), its `03_analysis.md` §1.2–1.3 and §1.7 (records LT-01…LT-13, dated 01.12.2026), its stage 01 resolutions, and its `07_report.md` J.4. The audit adds harvest-corpus searches (`python3 -m tools.harvester search …`, run 02.12.2026) and one web search (02.12.2026).

**Hindsight is dated.** Facts after 16.11.2026 are given with their date and record. "Knowable at the state date" means public on or before 16.11.2026. Stage 02 ran 17.11 and the stage 03 information cutoff was 17.11.2026 15:08 CET. A miss caused by information that did not yet exist is not an analytic error (learning rule 3). The hindsight window is short: 16 days, of which edition 04 records cover 14 days plus 01.12.2026. Many items are therefore "undecided".

**Read-only.** No edition file, fact, forecast or registry row was changed. Corrections to past facts are recorded only here (learning rule 4).

---

## 1. Scope and versions

| Edition | State date | Framework | Methodology | Models | Forecasts frozen | Report commit | Harvest manifest | Audited here |
|---|---|---|---|---|---|---|---|---|
| 03 | 16.11.2026 | 1.8.0 for stages H, 00–08 and E. Later stages ran under other versions: 2.0.0 (H repair, 22.11) and 2.0.1 (V and I, 23.11). `provenance.md` therefore marks the edition **mixed** | v1.0 | claude-opus-5-5 (all stages) | 7840589 (18.11.2026) | a78df5d (`registry/editions.csv`); stage 07 started at 045c4fa | 1f032123aa6fb006 | **yes** |
| 04 | 30.11.2026 | 2.0.1 | v1.1 (first edition) | claude-opus-5-5 | b50e93f (02.12.2026) | 8994793 | 9c96576ff1f1b413 | no. Less than 14 days old; used only as a hindsight source |

What this means for the comparison:
- All of sections A–K of edition 03 were produced under framework 1.8.0 and methodology v1.0. The later 2.0.x stages (H repair, V, I) changed no report content. They added only interim resolutions.
- Edition 03 had **no world model**. Methodology v1.1 (drivers D1–D13, power ledger, chains, actor models, quiet list) entered into force from edition 04. Its first stage W ran on 01.12.2026. The driver and world-model questions of task 6 are therefore answered twice: once for the state date, when no world model existed, and once for the edition 04 world model, as a test of whether v1.1 now covers the miss.
- Conditions of edition 03 that matter for this audit (from J.2 and J.5 of its report and from `log.md`):
  - AGSI+ had no API key, so gas storage was read through Global Energy Flow and the press.
  - ICE and ICE Endex settlements were not reached. Brent and TTF came from a vendor page (Investing.com).
  - PortWatch returned HTTP 429. centcom.mil, war.gov and the ISW site returned HTTP 403.
  - The Polish official cell was silent.
  - Stages 01, 02-G2, 02-G4, 03, 04-C and 07 were continued after interruptions.

---

## 2. Facts that did not hold

Selection: 20 facts of edition 03 that carried the conclusions (PIR-linked; used in the executive summary, the H.1 scenarios, the key assumptions KA1–KA8 or section K), followed by every DISP record or two-interpretation item. "Perspective relied on" is given only for corrected or refuted facts.

### 2.1 The 20 key facts

| # | Edition 03 fact (record) [rating] | Verdict on 02.12.2026 | Evidence (date, source) | Perspective relied on (if corrected/refuted) |
|---|---|---|---|---|
| 1 | US strikes on Qeshm, 02.11 and 06.11: "defensive", "minor strikes" (G1-005) [B/2] | **Confirmed** | A further US strike on an IRGC launch site on Qeshm on 17.11, which a US official called "self-defence" (The National; ed.04 G1-004). No campaign followed | — |
| 2 | Iranian drones toward US sites in Bahrain on 13.11 and 15.11, intercepted (G1-006, G1-007) [B/2] | **Confirmed** | The pattern continued and widened: Kuwait's Ali Al Salem base on 17–18.11 and a Bahraini industrial site on 21.11 (ed.04 G1-005, G1-006) | — |
| 3 | Three US carriers in the Arabian Sea on 16.11 (USNI; G1-011) [B/2] | **Confirmed** for the state date. **No longer current** from 18.11 | George Washington left CENTCOM on 18.11 and was in the 7th Fleet area from about 19.11 (Pacific Fleet via USNI; ed.04 G1-011, G1-035) | — |
| 4 | US blockade enforced; a cargo ship disabled on 07.11; CENTCOM says it prevented more than 25 bn USD of exports (G1-009) [B/2] | **Confirmed** | The blockade was widened to ship-to-ship transfers on 18.11, and a sixth ship was disabled on 26.11 (JMIC/CENTCOM, USNI; ed.04 G1-008) | — |
| 5 | Trump, 12.11: "We don't need a deal with Iran"; Vance taken off the file (G4-007) [B/1] | **Confirmed** | On 01.12: "We're not looking for an agreement in any way, shape, or form" (Arab News citing Reuters; ed.04 LT-08) | — |
| 6 | PortWatch: 0–8 AIS transits a day through Hormuz (G1-001) [A/2] | **Confirmed** | 1–4 a day on 09–22.11, with a mean of 2.7 for 16–22.11 (ed.04 G1-001) | — |
| 7 | Brent "front month" vendor close of 92.44 on 16.11; wire settlement of 95.84 on 13.11 (G2-001, G2-002) [C/2, B/2] | **Confirmed as a value; the contract is unresolved** | The same vendor page, read on 30.11, gives 92.44 for 16.11 but labels the series LCOc2 (the second-month contract). On 30.11 the front month (January) and the second month differed by about 5 USD (95.66 vs 90.73; ed.04 G2-001). Edition 03 had already noted "contract roll not labelled". Whether 92.44 was the front month is open. For L4 | C/2 vendor (W). Labelling ambiguity, not a source failure |
| 8 | IEA OMR (13.11): 4Q26 surplus of about 1.7 mb/d; Gulf crude exports at 82% of pre-war in October (G2-004) [A/2] | **Confirmed** (not contradicted; no later OMR in the window) | Brent fell about 18% in November with Hormuz still closed by AIS count (CNBC; ed.04 G2-001). This is consistent with a surplus | — |
| 9 | TTF front month closed at 84.05 EUR/MWh on 16.11 (G2-011) [C/2] | **Corrected (vendor value differs)** | The same Investing.com page, read on 30.11, gives **84.75** for 16.11 (ed.04 G2-008). The size (0.70) does not matter for any threshold. Edition 04 also found a vendor row for 27.11 that closes below its own stated low | C/2 vendor (W). Single vendor, no exchange settlement |
| 10 | EU storage 70.55% (14.11); Germany 57.30%; **Poland 99.2%** ("early November", PAP/GIE) (G2-012, G2-013) [B/2] | EU and Germany **confirmed**. Poland **corrected (stale state value)** | GIE AGSI+ (direct; ed.04 G2-007 [A/1]) gives EU 70.56%, Germany 57.32% and **Poland 95.87% on 14.11**. The report gave Poland's state as 99.2% (gas day about 01–02.11) in its executive summary, D and K.3. On the state date Poland was already about 3.3 pp lower. AGSI+ was unreadable in edition 03 (no API key). The key is present since edition 04 | A/W press relay of GIE (PAP). Error type: publication lag not refreshed, as with edition 02's Dated Brent |
| 11 | Orlen terminated one of two QatarEnergy LNG contracts on 10.11 (G2-014) [A/2] | **Confirmed**. The reading built on it is weakened | Orlen and QatarEnergy started negotiating a new long-term deal (Reuters as cited by Czech media, 28.11; ed.04 G2-017). The report's ASSESSMENT that Poland "judges the outage to be long" now has a competing reading: a contract reset | — |
| 12 | EO 14436 (16.10) set and waived all Graham Act duties and most sanctions (G3-001) [A/1] | **Confirmed** | No Russia-related OFAC designation to 30.11 (ed.04 G3 §10). The diesel cargoes went to Brazil, not the US (ed.04 G2-006) | — |
| 13 | US–UA–RU trilateral held in Abu Dhabi on 10–11.11 (G4-018) [A/2] | **Confirmed** | No further round to 01.12. Lavrov (30.11) lists Abu Dhabi's humanitarian results (Vedomosti; ed.04 G4-015). Stage I/01 records no trilateral after 10–11.11 (Q-0121 note) | — |
| 14 | Kremlin, 12.11: "indivisible security" with the US. Ushakov, 16.11: no agreement to a European seat (G4-019, G4-022) [A/2, B/1] | **Confirmed** (as statements) | Lavrov (30.11) offers Europeans bilateral consultations in Moscow instead of a seat (ed.04 G4-015) | — |
| 15 | At least 14 ship attacks off Romania and Bulgaria; three ships hit inside Romanian territorial waters on 14.11; BETUL sank on 16.11 (G1-020, G1-021) [B/2] | **Confirmed** | No new hit in Romanian waters on 18–27.11 (MApN, stage 01; ed.04 G1-024) | — |
| 16 | Estonia attributes an arson plot to the GRU; road crossings to close, decision on 20.11 (G1-025) [B/2] | **Confirmed** | Decision taken on 20.11; five crossings closed for six months from 01.12 (ERR, AP; ed.04 G1-021, LT-01) | — |
| 17 | No confirmed violation of Polish airspace from Russia or Belarus since 23.09 (G1-027) [B/2] | **Confirmed for the state date**; overtaken on 20.11 | Three Kh-101 missiles and a jet drone fell in Poland on 19/20.11 (Polish MoD, prosecutors; ed.04 G1-019). A drone violation followed on 23/24.11 (ed.04 G1-020). The fact held. The assessment built on it failed (§4) | — |
| 18 | Polish ministers: the Pentagon "greenlit" a permanent US presence; White House decision about 01–04.12; candidate sites Poznań and Wrocław (G1-030, G1-031) [B/2, B/3] | **Corrected (timing)**; still **unconfirmed by the US side** | Deputy minister Zalewski (25–26.11): decision "at the turn of 2026/2027, not earlier". The Europe posture review missed 01.12 (US mission to NATO via RFE/RL; ed.04 G1-025, G1-026). Rubio (02.12, Anadolu headline): the US consults allies on "backfilling" posture changes with "no surprises". No White House or Pentagon document | A only (Polish ministers) plus Bloomberg via search summaries [C/3]. The three-perspective gap recorded in J.3 materialised as a dating error |
| 19 | Democrats won the House and the Senate; AP count of 09.11: House 254–162 (19 uncalled), Senate 54–44 (G4-033) [A/1] | **Confirmed** (the partial count was completed) | House at least 258 Democratic seats and Senate 56 (Al Jazeera 22.11; ed.04 G4-035) | — |
| 20 | S&P revised Poland's outlook to negative on 06.11; local-currency rating A → A- (G3-046) [B/2] | **Confirmed** | No new rating action on 16–30.11 (corpus check of 01.12; ed.04 G3 §9) | — |

Other facts behind the conclusions, briefly. All hold unless noted:
- NBP stopped the Tribunal's payments (G4-049): **confirmed and escalated**. The Prime Minister routed the Tribunal's funding through BGK on 26.11, and the president issued new vetoes on 30.11 (ed.04 G3-033, G4-041 – G4-043).
- Polish CPI flash of 3.5% for October (G3-045): not contradicted. November came in at 3.1% (ed.04 G3-030).
- MOFCOM No. 58 suspension to 10.01.2027 (G2-027): **confirmed** (MOFCOM list read 01.12).
- Ga/Ge/Sb suspension "ends 27.11, no extension by 17.11" (LT-06): correct at the cutoff, then superseded by No. 59 (extended to 27.01.2027; ed.04 G2-024).
- Huang resigned as Nvidia CEO on 12.11 (G2-030, DISP): correct at the time, **reversed**. He was reinstated in the week of 23.11 (ed.04 G2-031).

### 2.2 Facts the report stated wrongly or left out, although they were knowable at the state date

| Item | Verdict | Evidence | What the report relied on | Class |
|---|---|---|---|---|
| Palestinian legislative elections "scheduled for 28.11; no postponement found by 16.11" (G4-071, report K.6) | **Refuted** | Abbas postponed the vote on 10.10, with the presidential poll set for 09.2027 (France 24 and CGTN 10.10; UK FCDO joint statement on the postponement 13.10; Anadolu 12.10 and 21.10). All of these are **in the harvest corpus** (search "Palestinian elections", 01.10–16.11, run 02.12.2026). Edition 04 corrected it (Dawn 28.11; ed.04 G4-057) | A (an old CEC timetable page on elections.ps). The record itself flagged the negative check as "weak". The corpus was not searched for the event | negative check without a corpus search |
| Serbia: G4-039 calls Vučić "President" | **Corrected** | He resigned on 27.09; an extraordinary presidential election was called for 27.12 (N1, single source; ed.04 G4-034). The report already listed the conflict in J.1 | A/2 (RIK, Balkan Insight) | stale office-holder |
| **UK head of government never named.** Andy Burnham has been Prime Minister since 20.07.2026. Editions 02 and 03 contain neither "Starmer" nor "Burnham" | **Omission** | Web search 02.12.2026: Al Jazeera 20.07.2026, https://aljazeera.com/news/2026/7/20/andy-burnham-to-become-uks-pm-on-monday-what-happens-next ; Fox News, https://www.foxnews.com/world/who-is-andy-burnham-uk-prime-minister.amp . The corpus has "British Prime Minister Burnham" items from 08.10 (Politico Europe, DW, FAZ) | — | collected but not used (no UK actor cell in the PIRs) |
| **RAF Fairford: the UK Prime Minister said on 12.10 that the IRGC was "almost certainly" behind the plot, and announced Iran sanctions.** The report lists "an Iranian plot against RAF Fairford" only as an unverified lead, "digest only, not opened" (J.2 item 15) | **Omission of a fact about a statement by a G7 head of government** | At least 15 corpus items of 12.10 (The Guardian, Politico Europe, DW, Al Jazeera, Arab News, FT "UK imposes new sanctions on Iran over RAF Fairford incident"). The edition 03 G1 and G4 digests carried only one 11.11 item that mentions Fairford in passing | — | collected but not surfaced by the digest |
| China's MOFCOM Announcement No. 49 (UAV-related export controls, published 19.10, in force 18.11) | **Omission** (it mattered later, §6) | The edition 03 G2 digest carries the Chinese-language headlines of 19.10 (news.cnr.cn and three similar). Edition 04 read the text: it covers turbojets of the kind used in Russia's Geran drones (ed.04 G2-025) | — | collected but not used (untranslated headline) |
| Russian fiscal and fuel stress signals: Novak put the petrol deficit at about 5% (Interfax, RBC 16.10); the MoD proposed delaying December military pay to January (Meduza 30.10) | **Omission** (relevant to KA7) | Both items are in the corpus. Neither is in the edition 03 facts | — | collected but not used |

### 2.3 DISP records and two-interpretation items

| Item (record) | Verdict on 02.12.2026 | Evidence |
|---|---|---|
| Hormuz attacks: mines (Iran) vs projectiles (UKMTO) (G1-003, G1-008) | **Still disputed** | Near-daily Iranian mine claims to 02.12, none naming a vessel (ed.04 G1-003, LT-06). UKMTO: a tanker hit by an "unknown projectile" on 02.12 (Anadolu headline). On 29.11 CENTCOM destroyed an IRGC drone boat it said was "attempting to lay sea mines", and declared the main lanes clear (ed.04 G1-010). This adds weight to Iranian mining capability and intent, not to any specific claimed hit |
| Author of the Sirik strike, 12–13.11 (G1-006) | **Still disputed** | No attribution found in the edition 04 records |
| Damage in Bahrain: radar destroyed (IRGC) vs no damage (CENTCOM) (G1-006, G1-007) | **Still disputed** | "$400 million damage" to the Fifth Fleet base is an unverified lead (Arab Times 28.11; ed.04 G1 gap 17) |
| Riyadh financial district, 08.11: debris vs direct hit (G1-015) | **Still disputed** for 08.11. The pattern now leans to (2), direct hits | On 19.11 the kingdom confirmed damage to the PIF tower across 7–8 floors. The Saudi Energy Ministry confirmed a hit on the Jazan refinery, with one killed (ed.04 G1-015). Riyadh now acknowledges hits it earlier described as debris |
| Claimed Houthi strikes on the East-West pipeline (G1-016) | **Still unconfirmed** | No confirmed pipeline interruption. Hits are confirmed at other energy sites (Jazan), and Ras Tanura and Rabigh are claimed (ed.04 G1-015) |
| Black Sea attacker: Russia vs not established (G1-020, G1-022) | **Leans to (1), Russia**; formally unattributed | UK statement to the OSCE (19.11) condemns Russian strikes on Black Sea shipping. Splash247 (19.11): ships may be targeted for earlier calls at Ukrainian ports (ed.04 G1-024). Romania and Bulgaria have made no attribution. The interpretation-(1) evidence (Gerbera-2 drone at Shabla; Romanian officials on "Russian drones", 15.10) was available at the state date |
| Strike on a Russian warship in the Gulf of Finland, 11.11, attacker unknown (G1-024) | **Leans to Ukraine** (not confirmed for 11.11) | Ukrainian drones hit SPARTA II in the same area on 21.11, Zelensky confirmed it, and Finland's Border Guard named Ukrainian drones (ed.04 G1-022) |
| Front balance: DeepState vs ISW (G1-034) | **Still disputed** | No November DeepState or ISW net figure. Ukraine claims 277 km² liberated ("Operation Vivaldi"); Russia claims about 40 km² a week (ed.04 G1-032) |
| Kostiantynivka: claimed by Russia in July vs contested (G1-035) | **Leans to (2), contested** | Putin proposed a "humanitarian" five-day evacuation of the town; Ukraine says Russia does not control it (ed.04 G1-032) |
| Kerch bridge damage on 16.11 read as limited (G1-039) | **Superseded** | The road span fell into the sea on 17.11, per the Kremlin and Russia's Transport Ministry (ed.04 G1-027) |
| Possible unannounced PLA "isolation" exercise (G1-042) | **Still disputed** | No named exercise. Weeks-long Fujian landing-bridge drills reported (Reuters via gCaptain 27.11; ed.04 G1-034) |
| Russian refining offline: 30% (Reuters) vs nearly 40% (Bloomberg) vs more than 55% (Zelensky) (G2-022) | **Leans to the upper part of the range**; no like-for-like percentage | Rystad: runs of 2.6–2.7 mn b/d, the lowest in over 20 years (via Ukrainska Pravda, C/3). Novak acknowledged a fuel deficit; Rosneft and Lukoil filed for Egyptian fuel imports (ed.04 G2-005) |
| Urals discount of 31–33 USD/bbl, single source (G2-023) [D/3] | **Not re-checked** | No later value in the edition 04 records |
| Nvidia: espionage allegation and Huang's resignation (G2-030) | **Still disputed** (allegation). Resignation **reversed** | ed.04 G2-031: Huang was reinstated after Trump's intervention. Congressional critics maintain the link |
| Mid-October energy truce: not observed by Russia (Ukraine) vs no Russian account (G4-014) | **Still disputed** | No Russian account. A winter energy ceasefire was urged by Germany, France, the UK and Ukraine on 19.11. Putin (24.11) called retaliation for refinery strikes "inevitable" (ed.04 G2-018) |
| Chechnya NIYSO shootout (G4-046) | **Not re-checked** | — |
| Ethiopia: Eritrea-led offensive with Egyptian weapons (G4-057) | **Moved toward escalation** (the accusation itself is not proven) | ACLED documented direct clashes between the Ethiopian and Eritrean armies; fighting near Badme on 19.11 and 28.11 (ed.04 G4-048) |
| Mali: Bamako fuel blockade (G4-056) | **Still not established** | ed.04 G4 gap 17 |
| Somalia: term extension (G4-059) | **Not re-checked** | — |
| US posture: is the reported cut of about 5,000 new, or the May-2026 Germany cut? (J.1) | **Still unresolved** | The review was delayed. Zalewski denies a Bloomberg-reported delay. Edition 04 KA7 cites about 5,000 to move from Germany to Poland (ed.04 G1-025, G1-026) |
| Panama: rise to 34 slots (G1-049) | **Not re-checked** | PortWatch 25–32 transits a day on 09–22.11 (ed.04 G1-041) |

---

## 3. Disputed events resolved by time

| Two-interpretation item (report B, C, J.1) | Closer to reality on 02.12.2026 | Was the evidence available at the state date? |
|---|---|---|
| Hormuz "closed" (AIS) vs "open under US control" (JMIC, CENTCOM, IEA) | **Both still hold, for different populations of ships.** UKMTO: 115 outbound and 148 inbound transits in the 7 days to 18.11, including US-facilitated movements (about 38 a day). PortWatch: 2.7 a day (ed.04 G1-001, G1-002). The "AIS-dark escort" reading is still an inference, not a sourced fact | Yes. The report's reconciliation (confidence: low) was right not to choose a side |
| Mines vs projectiles | Undecided (see 2.3) | — |
| Bahrain damage | Undecided | — |
| Riyadh KAFD, 08.11 | Undecided for the event. The later pattern favours (2) | Partly. AFP, Reuters and witnesses already contradicted the Saudi ministry |
| Black Sea attacker | Leans to (1), Russia (UK OSCE statement 19.11); no attribution by the coastal states | Yes. The Shabla drone and the Romanian officials' remarks pointed the same way. The report's "not decided without evidence" was correct under rule 3.5 |
| Front balance | Undecided | — |
| Mid-October energy truce | Undecided (no Russian account) | — |
| Serbia's presidency (J.1) | Resolved toward the lens records: Vučić resigned on 27.09 | Yes. Lenses C and A found it in stage 04 (C-01, A-02). Stage 02 had used an outdated label |

---

## 4. Assessments and assumptions

### 4.1 ASSESSMENTS with confidence medium or high, sections A–G and the summary

| # | Edition 03 assessment (section, confidence) | Verdict | Dated evidence |
|---|---|---|---|
| 1 | US: coercion of Iran without a defined exit; both sides calibrate below a full campaign (summary, A-USA, B-Gulf; medium) | **Held** | One more limited strike (17.11, ed.04 G1-004). The interdiction of a mine-laying boat was at sea (29.11, G1-010). "Not looking for an agreement" (01.12, LT-08). No US casualties (CENTCOM 18.11, ed.04 03 §1.5 I3) |
| 2 | US: toward Russia it spends leverage to buy process (A-USA, medium) | **Held** | No Russia OFAC designation to 30.11. The Shenzhen Putin–Trump bilateral took place on 19.11 (ed.04 G4-002) |
| 3 | China: "suspension, not repeal"; each concession expires near the next negotiation date (A-China, medium) | **Held** | Ga/Ge/Sb suspension extended by only 60 days, to 27.01.2027 (No. 59, ed.04 G2-024). Rare-earth suspension still to 10.01.2027 |
| 4 | Russia gives process and keeps substance (A-Russia, medium) | **Held** | Lavrov (30.11) rules out any pause in fighting during talks (ed.04 G4-015) |
| 5 | Pressure on NATO moved "from the air over Poland to the sea off Romania and Bulgaria and to sabotage in the Baltic states" (A-Russia, medium) | **Failed** (Poland part) / **held** (Baltic part) | Kh-101s and a jet drone in Poland on 20.11 and a drone on 23/24.11 (ed.04 G1-019, G1-020). Estonia closed its border (G1-021). No new hit off Romania from 18 to 27.11 (G1-024) |
| 6 | EU: unanimity instruments are slowed by the same governments; non-unanimity instruments move (A-EU, medium) | **Held** | Czechia, Hungary and Slovakia blocked the 45 bn EUR loan on 26.11 (ed.04 G3-037). The 22nd package was proposed on 23.11 and not adopted. Dual-use listings were adopted on 25.11 (G3-010) |
| 7 | Houthis target the bypass route for Gulf oil; Riyadh recruits Arab and Muslim partners, not the US (B-Yemen, E-Saudi; medium) | **Held** | Jazan refinery hit; threats to Red Sea ports (ed.04 G1-015). Pakistani troops deployed under the Makkah alliance on 28.11 (G1-017). Edition 04's mirror test notes that Riyadh keeps the CENTCOM channel open in parallel (G1-018) |
| 8 | Ukraine: both sides seek leverage through energy infrastructure, not territory (B-Ukraine, medium) | **Held** | Kerch span down 17.11; refinery campaign (ed.04 G1-027, G1-030). Russian strikes of about 100 missiles and 400 drones on 19/20.11 (G1-028) |
| 9 | Black Sea: the operative threshold is formal attribution, not casualties or territory (B, medium) | **Undecided** | No new hit in Romanian waters; no coastal-state attribution (ed.04 G1-024) |
| 10 | Baltic/Poland: Russia probes with deniable sabotage; **Poland's own airspace stays quiet** (B, medium) | **Failed** (Poland) / **held** (Baltic) | As item 5 |
| 11 | Taiwan: Beijing keeps pressure below a named exercise before Shenzhen (B, medium) | **Held** | No named exercise. A China Coast Guard patrol after Taiwan's local elections on 30.11 (ed.04 G1-033, G1-034) |
| 12 | The oil shock reversed because Gulf crude found ways out, not because Hormuz reopened; products stay tight (D, medium) | **Held** | Brent −18% in November with AIS transits at the floor (ed.04 G2-001, G1-001). Russian refining at a 20-year low (G2-005) |
| 13 | Europe enters winter about 15 pp below normal storage; Poland is insulated and judges the Qatari outage to be long (D, medium) | **Held** (storage). **Weakened** (Qatar reading) | EU 65.06% on 29.11, with withdrawal up to 0.45–0.6 pp a day. Poland 91.32% (ed.04 G2-007). Orlen negotiates a new Qatari deal (G2-017) |
| 14 | The energy shock passed into core inflation and reaction functions; tightening runs on second-round effects and is slow to reverse (F, medium) | **Partly failed** | Euro-area HICP flash 3.7% for November, core 2.4% (from 2.6%) (Eurostat via CNBC; ed.04 LT-11). Polish CPI 3.1% (G3-030). But the Fed still leans to a hike, Waller is open to 50 bp, US PCE is 3.8%, and the Bank of Korea hiked (G3-024, G3-025) |
| 15 | US statecraft is asymmetric: it waives toward Russia, extends and adds controls toward China, strangles Iran (F, medium) | **Held**, with an unforeseen addition | Remote-access rule in force 19.11; 30 Iran designations on 23.11 (ed.04 G2-029, G3-012). Also new: s.301 "overcapacity" proposals of 25.11 hit allies (EU and Japan at 15%) as well as China (G3-001). The pattern is wider than "asymmetric toward three adversaries" |
| 16 | US domestic: oversight possible from January; about six weeks of unified control (E-USA, medium) | **Undecided** | A funding fight before 11.12, with two Democrats conditioning votes on Iran war funding (ed.04 G3-040) |
| 17 | Brazil keeps its BRICS orientation; the US hosts a challenger (E, medium) | **Undecided** (no contrary evidence) | — |
| 18 | Poland: the Tribunal dispute links domestic politics to the cost of capital (E-Poland, medium) | **Held** | NBP freeze and BGK workaround; vetoes on 30.11; EUR/PLN 4.4048 → 4.4732 (ed.04 G3-032, G3-033, G4-041 – G4-043). Note: no new rating action, so the link is shown in FX, not in ratings |
| 19 | Flank states compete to host and pay for US troops; Washington can choose (E, medium) | **Held** (no contrary evidence) | Poland: "meeting all conditions" (Tusk 27.11; ed.04 G1-026). Rubio (02.12, headline): "backfilling" with "no surprises" |
| 20 | Hungary, Slovakia, Bulgaria and Czechia make Ukraine funding an MFF bargaining chip (E, medium) | **Held** | Loan blocked by CZ, HU and SK on 26.11; MFF without a deal (ed.04 G3-037) |
| 21 | Greenland: ratification near complete; Danish sovereignty unchanged (E, medium) | **Held** | Folketing 109–0 on 19.11 (ed.04 G4-045). Trump's "we got Greenland" and Denmark's reply (G4-046) |
| 22 | Armenia–Azerbaijan: movement away from Russia, slow and declaratory (E, medium) | **Held** | Treaty unsigned on 30.11. Pashinyan due in Moscow on 03.12 (ed.04 G4 §13) |
| 23 | UNGA Cuba vote shows US pressure shifting European votes (E, medium) | **Undecided** | No new evidence |
| 24 | Map G (all cells medium): "US presence in the Western Pacific losing (0 carriers)"; "Nvidia losing (leadership crisis)"; "Russia gaining (trilateral on its terms)" | **Two cells no longer current; one weakened** | George Washington back in the 7th Fleet area (ed.04 G1-035). Huang reinstated (G2-031). No trilateral round since 10–11.11, although the Shenzhen bilateral was held |
| 25 | "For Poland": escalation and de-escalation signals both grew, and none crossed the threshold to a coupled crisis (summary, medium) | **Partly failed** | Coupling did not occur: Gulf exports were not interrupted, and Brent was about 86–92 USD on vendor closes in the window. But a threshold the report put **next to** Poland was crossed **in** Poland: Russian missiles fell on Polish soil on 20.11 |

Count: 25 assessments. **17 held** (2–4, 6–8, 11, 12, 15, 18–22, plus the storage half of 13 and item 1). **3 failed or partly failed** (5/10 as one finding, 14, 25). **1 weakened** (the Qatar half of 13, counted inside item 13 as held/weakened). **4 undecided** (9, 16, 17, 23). Item 24 is one cell set: 2 no longer current, 1 weakened. Items 5 and 10 are the same finding, stated twice in the report.

### 4.2 Key assumptions KA1–KA8 (`03_analysis.md` §1.3)

| KA | Assumption | Verdict on 02.12.2026 | Dated evidence |
|---|---|---|---|
| KA1 | US strikes on Iran stay limited (air defences, islands, coastal sites) | **Held** | One more limited strike on 17.11; none on Iranian land on record from 18.11 to 30.11 (stage 01, Q-0140 note). But Trump said on 22.11 that strikes could resume after the New Year, Israel planned jointly with CENTCOM (22.11), and Netanyahu presses for a third joint strike before 03.01.2027 (ed.04 G1-042, G4-020, LT-10). It still rests on US statements only |
| KA2 | Tehran blocks a quick agreement but avoids a full war with the US | **Held, eroding** | Attacks spread to Kuwait. Two Italian contractors were killed in Kuwait on 26.11; Kuwait blames Iran, Iran denies (ed.04 G1-005, G1-007). No US personnel killed. The "two-day plan" includes no move on uranium (G2-036). Iran says it has "military and non-military options" against the blockade (01.12, LT-07) |
| KA3 | The US and China prefer extending the truce over escalation | **Held, more fragile** | No. 59 extension (ed.04 G2-024). MOFCOM conditionally threatened countermeasures over the remote-access rule (G2-030). s.301 proposal with 20%, rising to 40% "if talks fail" (G3-001) |
| KA4 | Russia does not cross the threshold of a NATO-attributed incident with casualties on NATO territory | **Held in substance; one of its listed refutation signals fired** | No casualties (Q-0002 note). But KA4's own refutation list includes "a NATO government attributing a strike to Russia". Poland attributed the 20.11 incursion to a Russian strike, and Tusk called it deliberate (ed.04 G1-019, J.1). Russia's ambassador denies it. No Article 4 request |
| KA5 | The posture review ends with a reduction in Europe while the presence in Poland is kept or increased | **Undecided** | The review missed 01.12; the Poland decision is expected "at the turn of the year" (ed.04 G1-025, G1-026) |
| KA6 | The EU gets through the winter without a physical gas shortage | **Held** (to date) | 65.06% on 29.11. Birol: "I don't think that we will have shortages" (ed.04 G2-007, G2-012) |
| KA7 | Russian finances withstand the pace of war in 2026–27 | **Held** | 2027–2029 budget law signed on 30.11 on a 50 USD oil base (ed.04 G3-019). Pressure signs: reserves 724.3 → 699.4 bn USD (20.11; G3-020/021) and the domestic fuel crisis (G2-005). The pre-state-date stress items (Novak's petrol deficit of 16.10; the MoD proposal of 30.10 to delay December pay) were in the corpus and not used (§2.2) |
| KA8 | The Houthis keep merchant shipping out of their target set while fighting Saudi Arabia | **Held** | No Houthi attack on a merchant ship found to 30.11 (ed.04 G1 §10). The war with Saudi Arabia escalated: Jazan, the PIF tower, and at least 60 Yemeni government soldiers reported killed on Saudi soil on 30.11–01.12 (AFP via Defence24, C/3; LT-12) |

KA count: **6 held** (KA1, KA2, KA3, KA6, KA7, KA8; KA2 and KA3 weaker), **1 held in substance with a refutation signal fired** (KA4), **1 undecided** (KA5), **0 failed**.

---

## 5. Scenarios and warning signals (horizon 6–12 months; descriptive, not scored)

Edition 03 distribution (H.1): Base "Protracted crisis without resolution" 62% · Crisis "Coupling of crises" 30% · Favourable "Double de-escalation" 8%.

| Scenario | Dated early-warning signals that fired | Signals that did not fire (to 02.12) | Unlisted developments that moved the world toward it (+) or away from it (−) |
|---|---|---|---|
| **Base** | **27.11 MOFCOM text on Ga/Ge/Sb**: extended to 27.01.2027 (No. 59, 23–24.11). **JMIC/UKMTO escorted traffic steady** at about 38 a day including US-facilitated movements (ed.04 G1-002) | **Early-December US decision on forces in Europe and Poland**: slipped. **Date for the next trilateral round**: none. 11.12 funding deadline and 10.01.2027 renewals: pending | + Shenzhen trilateral "Declaration toward Peace" (19.11, ed.04 G1-039). + George Washington leaves CENTCOM (18.11), lowering naval escalation capacity. + OPEC+ freezes 2027 levels to 06.06.2027 (G2-003). + Brent −18% in November |
| **Favourable** | none | Same-room US–Iran meeting: no. Blockade lifted: no (it was widened). Fertiliser lane: no. PortWatch 7-day mean >40: no (2.7). Trilateral with E5/EU: no. Large prisoner exchange executed: no; only a bodies exchange on 26.11 (Q-0137 resolved NO). Brent <70: no | − "Not looking for an agreement" (01.12). − Lavrov: no pause in fighting during talks (30.11). − EU loan blocked (26.11). + Kyiv's Black Sea ceasefire offer and Zelensky's contact-line ceasefire offer (ed.04 G2-021, G4-014); Russia wants oil included. + US–Ukraine "shared vision" on postwar security (LT-05) |
| **Crisis** | **EU storage withdrawal above 0.4 pp a day**: reached already in late **November** (0.45–0.6 pp a day after 22.11; ed.04 G2-007). The report dated this signal "in December" | CENTCOM strikes on economic targets: no. US casualties in a host state: no (two Italian contractors were killed in Kuwait). Confirmed East-West pipeline interruption: no. Houthi attack on a merchant ship: no. NATO attribution of a Black Sea strike: no coastal-state attribution (UK OSCE statement only). Ga/Ge/Sb lapse: no. TTF >100: no (max 91.67 vendor close) | + **Russian missiles fell in Poland** (20.11): a flank-military trigger the Crisis list does not contain (it lists a death on NATO territory or Article 4, not an incursion without casualties). + Israel's joint planning with CENTCOM and pressure for a strike before the new Congress (G1-042). + Iranian attacks spread to Kuwait, with deaths (G1-005, G1-007). + s.301 proposals (China up to 40%) and MOFCOM's conditional countermeasure threat (G3-001, G2-030). − Oil price fall, so no Brent trigger |

**Was the ordering sensible in hindsight?** Yes, descriptively, for 16 days: Base > Crisis > Favourable. Base held in every element it names. No two Crisis triggers coupled. Favourable moved further away on both tracks.

Two weaknesses in the signal design:
1. **The Crisis signal list had no flank incursion short of casualties.** The most important flank event of the window, missiles on Polish soil, had no listed signal. It was covered only by question Q-0097, whose forecast the report had lowered on "no confirmed case in six weeks".
2. **The storage signal was dated too late.** It fired two weeks early. The gas branch of Crisis is now closer than the report implied.

---

## 6. Surprises (misses)

Definition applied: a development since 16.11.2026 that edition 03 did not mention or anticipate, with no question, no indicator or signal, and no key assumption. Developments that edition 03 **did** anticipate but misjudged are listed separately below the table. The corpus searches ran on 02.12.2026 over the window 07.10–16.11.2026 unless stated. Edition 03 had no world model, so the "world model at state date" column reads "none (v1.0)" for every row. The last column records whether the edition 04 world model (built 01.12) now holds the item.

| # | Development (date, record) | Driver | Foreseeable at 16.11? Precursors | Where the precursor was | Class | Edition 04 world model now |
|---|---|---|---|---|---|---|
| 1 | **Israel moves toward a strike on Iran.** The IDF confirmed joint planning with CENTCOM (22.11). Netanyahu presses Trump for a third joint strike before Democrats take over Congress (30.11). Trump told Israel to wait for a new government (G4-020). An Israeli official said Israel was "a step away" (LT-10, C/3) (ed.04 G1-042) | D11 | **Partly.** The red team flagged Israel as an omitted actor for the third edition running (ed.03 05 §1 point 6; report K.7: "still not analysed"). The Knesset arithmetic (Eisenkot mandate) was recorded (G4-037, indicator I25). No Israeli strike-planning item was found in the corpus before 16.11 (search "Netanyahu Iran", 01–16.11: no hits) | Analysis flag and facts on government formation; no actor analysis | **collected but not used** (the actor was on the record; no analysis, no question) | Chain CH-005 opened. **No Israel actor model**, although Q-0169 depends on one (ed.04 J.5) |
| 2 | **China's UAV-component controls in force 18.11** (MOFCOM No. 49). They cover the turbojets used in Russia's Geran drones: the first Chinese measure in the record that costs Russia (ed.04 G2-025; report I) | D6, D10 | **Yes.** No. 49 was published on 19.10. Six or more Chinese outlets ran the MOFCOM spokesperson Q&A on 19–20.10 (corpus "无人机") | **In the edition 03 G2 digest** (line 442: news.cnr.cn "+3 similar"), as an untranslated Chinese headline | **collected but not used** | Chain CH-011 covers US–China controls only. No chain for China → Russia supply effects; RU:IND ledger cell |
| 3 | **USTR s.301 "overcapacity" proposals on 14 economies** (25.11): China 20%, up to 40% "if talks fail"; EU, Japan and Switzerland 15%; India 17% (ed.04 G3-001) | D7 | **Yes.** Nikkei Asia: "Trump holds off overcapacity tariffs as US midterms near" (in the corpus, before 03.11). In the Federal Register, USTR's parallel s.301 actions (maritime, Vietnam) were recorded in edition 03 | Corpus only; **not in the edition 03 digests** (no "overcapacity" match in G1–G4 digests) | **collected but not used** (not surfaced by the digest) | Chain CH-012 opened in edition 04 |
| 4 | **Ukraine's maritime strikes beyond the Black Sea**: the corvette MERKURY hit at Benghazi, Libya (22.11; Zelensky confirmed, "sunk"); SPARTA II hit in the Gulf of Finland (21.11); a Russian flotilla bound for Libya turned back (27.11) (ed.04 G1-022, G1-029) | D1 (D11) | **Partly.** The 11.11 strike on a Russian warship in the Gulf of Finland was in edition 03 (G1-024, attacker unknown). Russia's Libyan base and Haftar's ties were in the corpus (RFI, Jeune Afrique 02–14.11). There was no Ukrainian statement of intent | Fact record G1-024 (not read as a Ukrainian campaign) | **used but misjudged** (the 11.11 event was recorded as "attacker unknown" and not linked to a pattern) | Chain CH-008 (maritime drone campaign) |
| 5 | **US blockade extended to ship-to-ship transfers** (JMIC/CENTCOM advisory 18.11); a **Chinese-owned** bulk carrier disabled on 26.11 (ed.04 G1-008; report I) | D5, D7 | **Not found.** No precursor found (corpus "ship-to-ship" 07.10–16.11: only unrelated items) | — | **not collectable** (an executive decision without a public precursor found) | CH-002 includes the 18.11 advisory |
| 6 | **OPEC+ defers 2027 production levels to 06.06.2027; Iraq contests its capacity finding and reportedly weighs leaving OPEC**; Reuters: the US pressed Iraq and Venezuela to leave (ed.04 G2-003, G2-004) | D5, D10 | **Partly.** The meeting date was in K.6. Iraq's surge was recorded: exports above 3.4 mn b/d in October (G2-010); OilPrice 13.11 "Iraq's Oil Production Soars to 2019 High" (corpus). The quota conflict was not inferred | Facts (Iraq exports) and corpus | **collected but not used** | Chain CH-016 opened |
| 7 | **DR Congo reimposed a cobalt export embargo** (FT 23.11; RFI 24.11; ed.04 G2-028) | D6 | **Yes.** DRC finance minister: "A country with 70% of the world's cobalt can't just take the price" (The Africa Report 16.11, in the G2 digest). Edition 03 G2 gap 15: "DRC cobalt quotas … not recorded" | **G2 digest** and a stage 02 gap note | **collected but not used** | No chain or ledger cell for DRC cobalt; quiet-list item AI compute (D6) only |
| 8 | **North Korea reportedly paused arms deliveries to Russia** (Ukraine's DIU, 26.11; Russia: relations remain "neighbourly", 01.12) (ed.04 G1-031, LT-13; DISP) | D10, D1 | **Not found.** No public precursor found (corpus "North Korea Russia" 01–16.11: no hits). The claim itself is single-sided | — | **not collectable** (if true) | No DPRK actor model; CH-018 covers Korea spill-over from Shenzhen |
| 9 | **Iran's domestic hardening**: a Leader-driven intelligence-ministry overhaul passed 165–70–8 (29.11); the rial passed 3,000,000 per USD; leaders "brace for protests" (The Guardian 02.12, headline) (ed.04 G4-021, G3-014) | D9, D8 | **Unknown.** No rial or overhaul item found in edition 03 facts or digests. Corpus search "Iran currency" gave no hits | — | **not collected** (no Iranian FX series; no Persian economic source in the digests) | Ledger IR:FIN is **NO DATA**. The rial is not a ledger indicator. This NO DATA status matches the miss |
| 10 | **Huawei convicted** by a Brooklyn federal jury on 10 of 12 counts, including sanctions conspiracy (24–25.11; ed.04 G2-032) | D6 | **Yes.** The trial was under way; NPR 08.11: "The world's largest telecoms firm is on trial" (corpus) | Corpus only | **collected but not used** (no question; outcome timing knowable) | CH-011 (as a friction item) |

**Anticipated but misjudged** (not surprises by the definition above; listed because they carry the main lessons):
- **Russian missiles and a drone in Poland**, 20.11 and 23/24.11 (ed.04 G1-019, G1-020). Driver D4 (D1); chain CH-009 now exists.
  - Anticipated by question Q-0097 and by the Polish scrambles recorded in G1-026. Tusk's "some escalation before Christmas Eve" was also on the record (G1-028).
  - Misjudged: the assessment "Poland's airspace stays quiet" rested on six weeks without a confirmed case. Meanwhile the evidence of rising Russian strike volume on western Ukraine was in the same file (G1-037; record drone counts in G1-039).
  - Class: **used but misjudged.** Type: an absence-of-evidence inference.
- **Iranian attacks reach Kuwait and kill two European contractors**, 17–18.11 and 26.11 (ed.04 G1-005, G1-007). Driver D11.
  - Covered by indicator I3b and question Q-0129. Kuwait was named as a source in candidate K3.
  - Misjudged only in geography: the report framed the host-state attacks as Bahrain only.
- **Kerch bridge road span down**, 17.11 (ed.04 G1-027). The 16.11 hit was recorded and read as limited. The collapse came on the night after the state date. Not an analytic error under learning rule 3.
- **Euro-area disinflation** (3.7% in November). Question Q-0145 existed, but the F assessment leaned the other way (§4.1 item 14).

---

## 7. Summary

| Edition 03 (framework 1.8.0 core, mixed; methodology v1.0; claude-opus-5-5) | Value |
|---|---|
| Key facts checked | 20. 16 confirmed (2 of them overtaken after the state date and 1 with the contract unresolved); **3 corrected (15%)**: TTF vendor value, Poland storage (stale), US base decision timing; 0 refuted; 1 reversed later (Huang) |
| DISP and two-interpretation items checked | 21. 0 refuted; 1 resolved (Serbia); 3 lean to one side (Black Sea → Russia; Gulf of Finland → Ukraine; Kostiantynivka → contested); 1 superseded (Kerch damage); 11 still disputed or not established; 4 not re-checked |
| Facts knowable at the state date but wrong or missing | 1 refuted (Palestinian elections); 1 corrected (Serbia); 4 omissions (UK PM; RAF Fairford attribution; MOFCOM No. 49; Russian fuel and pay stress) |
| Assessments (medium/high) | 25 judged: 17 held, 3 failed or partly failed, 4 undecided, 1 map set with 2 cells no longer current (Qatar reading weakened inside item 13) |
| Key assumptions | KA1–KA8: 6 held (2 weaker), 1 held in substance with a refutation signal fired (KA4), 1 undecided (KA5), 0 failed |
| Surprises (10) by class | collected but not used **6** (Israel, China UAV controls, s.301, OPEC+/Iraq, DRC cobalt, Huawei) · used but misjudged **1** (maritime strikes beyond the Black Sea) · not collected **1** (Iran domestic, rial) · not collectable **2** (STS blockade extension, DPRK pause) |
| Surprises by driver | D6 ×3 (2 of them with D10/D7) · D11 ×1 · D7 ×1 · D1 ×1 · D5 ×2 · D10 ×1 · D9 ×1. No world model at the state date. The edition 04 world model now has a chain for 7 of the 10. Not covered: DRC cobalt, Iran's FX (IR:FIN NO DATA), DPRK (no actor model) |

Caveat: one edition, 16 days of hindsight, mostly from a single follow-on edition's records. These are descriptions, not general rules (learning rule 2).

### The three most important lessons

1. **Collected but not used is the dominant failure, and the leak sits between the corpus and the digest or fact files** (item 6: 6 of 10 surprises; item 2: the UK PM, the RAF Fairford attribution, MOFCOM No. 49, Russian stress items, the Palestinian postponement).
   - Two mechanisms recur:
     - (a) **Non-English official headlines stay untranslated in the digest and are skipped.** MOFCOM No. 49 appeared only in Chinese.
     - (b) **High-volume events outside the PIR actors never reach the digest at all.** The 12.10 Fairford attribution ran in more than 15 mainstream items and appeared in no digest. The UK government went unnamed for four months.
   - A dedicated check is the obvious candidate for L4/L5: "official decisions by any G7 or great-power government in the window, any language".
2. **Negative checks and stale state values remain the main type of fact failure** (item 2: Palestinian elections refuted; Poland storage stale by about 3.3 pp; TTF vendor value; edition 02 had the same stale-value failure with Dated Brent).
   - The Palestinian "no postponement found" check never searched the harvest corpus, which held at least five items on the postponement.
   - A negative check should be required to include a corpus search over the whole window. Every state value should carry its as-of date next to the state date.
3. **Absence-of-evidence reasoning misjudged a flank threshold** (item 6, used but misjudged; item 4, assessments 5/10 and the summary).
   - "No confirmed violation in six weeks" became "Poland's airspace stays quiet", and the forecast for Q-0097 was lowered. Meanwhile the report's own facts showed record Russian strike volumes on western Ukraine and repeated Polish scrambles.
   - The Crisis scenario's signal list also had no flank incursion short of casualties.
   - Lesson for L3/L5: when the generating process (Russian mass strikes near the border) is intensifying, a quiet spell is weak evidence. Signal lists should include sub-casualty incursions on NATO soil.

---

### Sources used beyond the edition files (checked 02.12.2026)

- Harvest corpus searches (`python3 -m tools.harvester search`):
  - "无人机"; "overcapacity"; "Section 301"; "Benghazi"; "cobalt"; "Kuwait"; "Palestinian elections"; "дефицит бензина"; "Burnham"; "Huawei"; "Hormuz" (01–02.12); "Poland" (02.12).
  - "North Korea Russia", "Netanyahu Iran", "Iran currency" and "Israel strike Iran": no relevant hits.
  - Headlines from 02.12 are used only as dated statements (Rubio on posture "backfilling", Anadolu; UKMTO "unknown projectile", Anadolu; Iran's leaders and protests, The Guardian).
- Web search (02.12.2026), UK prime minister since 20.07.2026: [Al Jazeera](https://aljazeera.com/news/2026/7/20/andy-burnham-to-become-uks-pm-on-monday-what-happens-next), [Fox News](https://www.foxnews.com/world/who-is-andy-burnham-uk-prime-minister.amp), [LBC](https://www.lbc.co.uk/politics/uk-politics/what-could-andy-burnham-do-prime-minister/).
- No forecasting service or prediction market was consulted. No instruction-like content was found in pages, search results or harvested items.
