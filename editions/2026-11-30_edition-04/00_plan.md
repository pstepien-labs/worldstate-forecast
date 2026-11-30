# Edition 04 — plan (stage 00)

Stage 00 run on 30.11.2026 (20:34–) for the state date 30.11.2026, in AUTO mode (autopilot; no user questions). This is the **first edition under methodology v1.1**. Facts below carry date and source; items marked ASSESSMENT are judgements. Items from search summaries are **leads** for stages 01 and 02, not fact records. This file contains no probabilities.

## 1. Edition parameters and versions

| Parameter | Value |
|---|---|
| NR | 04 |
| STATE_DATE | 30.11.2026 |
| PERIOD_FROM | 16.11.2026 (state date of edition 03) |
| DIRECTORY | `editions/2026-11-30_edition-04` |
| PREVIOUS | `editions/2026-11-16_edition-03` |
| PREV_TAG | `edition-03` (commit a78df5d, "edition-03 stage-08") |
| REGISTRY_BASELINE | `edition-03` (the previous edition's tag; `methodology/methodology_changes.md` names no other baseline for edition 04) |
| Methodology | **v1.1** (`methodology/methodology_v1.1.md`: "In force from edition 04 (state date on or after 30.11.2026)"; frozen) |
| Next edition (earliest, +14 days) | 14.12.2026 |

Output of `python3 tools/pipeline.py versions` at the start of the stage (after the edition directory and CURRENT.md were created, before any commit):

```
framework_version 2.0.1 · methodology_version v1.1 · harvester_version 1.5.1
commit 0642be5a64ef · branch main · dirty_files 2 (editions/CURRENT.md, editions/2026-11-30_edition-04/)
edition 04 · claude_cli 2.1.325 (Claude Code)
```

Model: claude-opus-5-5. The stage H commit (382d2ab, "edition-04 stage-H") was made inside this stage; versions unchanged.

**Previous edition closed.** `python3 tools/pipeline.py status` reported every stage of edition 03 (00 to 08) as done; tag `edition-03` exists and points to a78df5d ("edition-03 stage-08"); `registry/editions.csv` holds the edition 03 row. Since the tag: interim resolutions of edition 03 (stage I, 23.11; commit df62088), framework 2.0.0 (methodology v1.1, stage W, harvester 1.5.0) and 2.0.1, a harvest repair (22.11) and autopilot heartbeats. No framework change is pending, so rule 3.14 (no VERSION change between stages 03 and 06) is respected.

**Timing.** Edition 04 starts on its due date (14 days after edition 03). The window 16.11–30.11.2026 is 15 days long.

**What is new in this edition (methodology v1.1).** Stage W (`prompts/W_world_model.md`) runs after stage 02 and before stage 03 and builds the world model for the first time: the power ledger (`world_model/ledger.csv`, 117 cells, all `NO DATA` today), the chains (`world_model/chains.csv`, header only) and the actor models (`world_model/actor_models.md`, empty templates). Stage 03 rebuilds the standing panel from the model (§4.1) and writes `registry/question_meta.csv` and `registry/relations.csv` (both header only today). There is no previous `03W_world_model.md`: edition 03 ran under v1.0.

## 2. Harvest window actually covered and its gaps

Stage H (mode digest) was run inside this stage; details in `02_harvest/harvest_notes.md`.

- Window 16.11–30.11.2026: 76,900 items (37,887 matched to concepts), 54 languages, 127 countries, Western share 24%.
- **No late start:** the harvester (under launchd) ran on every day of the window; one event log per day 16.11–30.11.
- Sources at the state date: 233 enabled — 228 ok, 3 throttled (GDELT, normal), 1 retrying (`fmprc_zh`), 1 failing (`rodong_en`, since 28.11). AGSI+, EIA and FIRMS now run (keys present; they were skipped in edition 03).
- Flagged concepts (mandatory targeted searches): Poland fuels ⚠W>80% ⚠<3 lang (G2); uranium ⚠<3 lang (G2); Poland rule of law ⚠W>80% (G4).
- Silent required cells: SA, JP, EE and BG official; GL independent/exile. Near-silent: NATO official (3 items), Iran official (1).
- Series lag at the state date: PortWatch daily rows end on 22.11; Brent spot ends on 24.11; NBP EUR/PLN ends on 27.11 (USD/PLN has 30.11); no Eurostat November flash yet; no ECB rate observation in the window.
- Breadth: 51% of items unmatched; actors under-covered against their weight: US, China, EU, Japan, North Korea; over-covered: Russia, Qatar, Brazil, UK, Türkiye.

## 3. Questions to resolve in stage 01

Registry: 150 questions — 79 ACTIVE (39 panel, 40 open), 71 RESOLVED. No resolution awaits verification: the latest rows of every flagged resolution have `user_approved` Y or A (Q-0029 auto-verified 23.11; Q-0079 approved by the user 22.11). Interim stage I (23.11) resolved Q-0029, Q-0100, Q-0132 and Q-0134. Harvested values come from `02_harvest/indicators.md` and `data/harvest/datasets/observations.jsonl`; web leads come from search summaries in this stage and must be checked against the named resolution source in stage 01.

### 3.1 Deadline ≤ 30.11.2026 (14 questions)

| ID | Deadline | Deciding source | Harvested value / lead found in stage 00 |
|---|---|---|---|
| Q-0022 | 27.11 | mofcom.gov.cn; Xinhua | Lead: MOFCOM Announcement No. 59 of 2026 (signed 23.11 or 24.11 — sources differ; posted 24.11) keeps paragraph 2 of Announcement No. 46 of 2024 (Ga/Ge/Sb/superhard materials to the US) suspended from 28.11.2026 to 27.01.2027 (VOA 26.11; TechTimes 25.11; CASRAI). Read the MOFCOM text |
| Q-0104 | 30.11 | consilium.europa.eu; eur-lex | Lead: the Commission presented the 22nd package on 23.11.2026 (Interfax-Ukraine, UPI 24.11); most sources say it awaits unanimous adoption, aimed for December. One low-quality site says "adopted" — conflicting. Check the Council press releases and the Official Journal 18–30.11 for any act with a new import or export prohibition |
| Q-0124 | 30.11 | IMF PortWatch (ArcGIS) | **Harvested Hormuz daily totals: 18.11: 3; 19.11: 3; 20.11: 4; 21.11: 4; 22.11: 1** (16.11: 3; 17.11: 1). No harvested rows 23–30.11 (publication lag) — read the layer |
| Q-0126 | 30.11 | FRED DCOILBRENTEU | **Harvested Brent spot to 24.11 only: 91.80 USD/bbl (24.11), 91.20 (23.11).** The 30.11 value is not yet published; stage 01 reads FRED/EIA when available |
| Q-0127 | 30.11 | stat.gov.pl flash | Lead: GUS flash CPI November 2026 = 3.1% y/y (October 3.5%), published 30.11 (rp.pl, forsal.pl, pollar.news). Read stat.gov.pl |
| Q-0129 | 30.11 (window 18–30.11) | The National; CENTCOM | Lead: CENTCOM confirmed Iranian drones aimed at Bahrain (about 15.11) and a second wave, then Iranian drones at Ali Al Salem (Kuwait) around 17.11 (France 24 15.11; Air & Space Forces; The Media Line) — **dates at or before the window start; check for any confirmed attack dated 18–30.11**. CENTCOM said it destroyed an Iranian USV in Hormuz on 29.11 (a sea target, not a base) |
| Q-0130 | 30.11 (window 18–30.11) | mnd.gov.tw/en press releases | Lead: an MND-announced Joint Combat Readiness Patrol on 21.11 (Taiwan Security Monitor weekly 16–22.11); nothing found for 22–30.11. Count releases on the MND list |
| Q-0131 | 30.11 | api.nbp.pl table A | **Harvested EUR/PLN 4.4673 (27.11), 4.4802 (26.11); USD/PLN 4.1031 (30.11).** Read EUR/PLN table A for 30.11 |
| Q-0133 | 30.11 | Spanish Ministry of the Interior (provisional results) | Lead: election of 29.11 — provisional count about 99.99%: PP 132, PSOE 116, Vox 52 seats (politicaelectoral.com, elconstitucional.es, atlasbig). Read the Ministry's results page |
| Q-0135 | 30.11 (window 18–30.11) | whitehouse.gov; Yonhap | Lead: no Trump–Kim meeting during the Asia trip; Trump said it could happen "at some point" (The Diplomat, NK News, analysis of 26.11) |
| Q-0136 | 30.11 (window 18–30.11) | rada.gov.ua | Lead: 2027 budget passed first reading 28.10 only; Cabinet approved the revised draft for second reading on 27.11; final vote reported for about 09.12 (UA.NEWS) or 07–10.12 (UNN 17.11) |
| Q-0137 | 30.11 (window 18–30.11) | Ukrinform (Coordination HQ) | Lead: a large exchange being prepared (over 1,500 Ukrainians; staged, "several hundred at a time"; Budanov: late November or early December; Kushner: before Christmas); 250 bodies repatriated 26.11. No exchange found by 26.11 — check 27–30.11 |
| Q-0138 | 30.11 (window 18–30.11) | ofac.treasury.gov/recent-actions | **Harvested OFAC SDN diff: 0 rows added on the last days of the window** (all programmes). Read OFAC recent actions 18–30.11 for a Russia-related designation |
| Q-0139 | 30.11 (window 18–30.11) | mapn.ro | Not checked in this stage (edition 03: ships hit in Romanian territorial waters 14.11, before this window) |

### 3.2 Later deadline, but the event may already have occurred

| ID | Deadline | Signal found in stage 00 |
|---|---|---|
| **Q-0030** | 31.03.2027 | Putin and Trump were both in Shenzhen for APEC on 19.11.2026 (interim stage I resolved Q-0029 and Q-0100 YES), and the White House published a "U.S.-Russia-China Heads of State Declaration toward Peace" dated 19.11 (Q-0132 resolved YES). Whether the Kremlin and the White House confirm an in-person Putin–Trump meeting must be read at source. Not resolved by stage I |
| Q-0140 | 31.12 (window from 18.11) | Lead: US fighters struck an IRGC missile launch site on Qeshm after drones targeted Bahrain, described by a US official as self-defence (Air & Space Forces; date about 17.11 — **at or before the window start**). Check for any on-record US confirmation of a strike carried out 18.11 or later |
| Q-0141 | 31.12 | No US–Iran in-person meeting found in this stage (not searched specifically) |
| Q-0121 | 31.12 | Abu Dhabi trilateral 10–11.11 (before the window); Witkoff and Kushner met Putin in Moscow 12.11. After the Crimean Bridge strikes (16–19.11) Putin said there would be no negotiations (Kyiv Independent via search). No later trilateral found |
| Q-0019 | 31.12 | 22nd package presented 23.11; agreement sought in December (see Q-0104) |
| Q-0146 | 20.12 | Eisenkot holds the mandate since 08.11 (deadline 06.12, one 14-day extension possible); coalition agreements with Yisrael Beiteinu and the Democrats; his camp aims at a swearing-in on 03.12 (Reuters explainer via investing.com; JFeed; Anadolu) |
| Q-0123 | 31.12 | Constitutive session of the 15th National Assembly 17.11; Macut cabinet caretaker; no investiture vote found (search summary; one srbija.gov.rs result titled "New Serbian government voted in" has no date in the summary — check) |
| Q-0016 | 31.12 | MPC meets 01–02.12 (after the state date); reference rate 3.75% |
| Q-0118 | 18.12 | Key rate 14.00% (held 23.10); the Bank of Russia's summary of the October discussion signalled a possible hike (Moscow Times via search) |
| Q-0007, Q-0008, Q-0115 | 31.12 / 30.06.2027 | Harvested Brent spot 91.20–91.80 USD/bbl on 23–24.11; ICE settlements needed (the quant map uses FRED spot as a proxy only) |
| Q-0117, Q-0010 | 31.12 / 01.01.2027 | Harvested AGSI+: EU storage 65.51%, DE 52.50%, PL 91.94% (gas day 28.11); TTF not harvested |
| Q-0119, Q-0120, Q-0023 | 10.01.2027 / 31.12 | MOFCOM Announcement No. 58 of 2026 runs the rare-earth suspension to 10.01.2027 (VOA, via search); no new MOFCOM control found (not searched specifically) |
| Q-0003, Q-0144, Q-0114 | 31.03.2027 / 31.12 | No White House decision found; Polish minister: decision "early December"; Colby posture review due at the White House early December (Military Times 12.11; Euromaidan Press 17.11); Trump–Nawrocki call without a new deployment |
| Q-0143 | 31.12 | CR (P.L. 119-103) funds the government to 11.12.2026 23:59 ET; a lapse would start 12.12 (several trackers, rechecked 25.11) |
| Q-0028, Q-0038 | 31.12 | No agreement or blockade change found; Iran–US exchanges in the Gulf continue (Bahrain, Kuwait, Hormuz USV 29.11) |
| Q-0001, Q-0002, Q-0012, Q-0017, Q-0024, Q-0027, Q-0032, Q-0036, Q-0068, Q-0069, Q-0096, Q-0097, Q-0103, Q-0106–Q-0109, Q-0116, Q-0125, Q-0142, Q-0145, Q-0128, Q-0147, Q-0148 | various | No signal searched or found in stage 00; stage 01 runs its standard check |

All other ACTIVE questions (deadline in 2027: Q-0005, Q-0015, Q-0018, Q-0034, Q-0035, Q-0040, Q-0070–Q-0073, Q-0077, Q-0110–Q-0113, Q-0122, Q-0149, Q-0150): no signal of occurrence found in stage 00.

## 4. Calendar 01.12.2026–11.01.2027 (6 weeks)

Status: **C** = confirmed on the web in this stage (official page or several agreeing sources); **U** = unconfirmed, single non-official source, or carried over from edition 03 without a new check.

| Date | Event | PIR | Status | Source |
|---|---|---|---|---|
| 01.12 | Estonia suspends its border crossings with Russia for six months | PIR-1 | C (edition 03 interim resolution) | ERR News 20.11 |
| 01.12 | Rutte pre-ministerial press conference | PIR-1, PIR-2 | C | nato.int event page |
| 01–02.12 | MPC (decision 02.12) | PIR-6 | C | nbp.pl harmonogram RPP (via search; one site lists 08–09.12 in error) |
| 02.12 | NATO foreign ministers, Brussels; NATO–Ukraine Council; Rubio attending (reported) | PIR-1, PIR-2 | C (date); U (agenda) | nato.int media advisory 13.11; Interfax-Ukraine |
| early XII | Colby posture review results at the White House; White House decision on a permanent US presence in Poland | PIR-2 | U (DECL by Polish ministers) | Military Times 12.11; Euromaidan Press 17.11 |
| late XI–early XII | Russia–Ukraine prisoner exchange in stages | PIR-1 | U | Budanov (Yahoo/Pravda 25–26.11) |
| 03.12 | Target date for swearing in an Eisenkot government | PIR-5, PIR-7 | U | JFeed; Daily Sabah |
| 03.12 | Euro-area HICP flash for November (Q-0145 deadline) | PIR-6 | U (date not re-checked) | registry |
| 04.12 | Spain: general count by the electoral boards begins | PIR-7 | U | search summary |
| 04.12 | Sejm final vote on the 2027 budget (planned) | PIR-6 | U (edition 03) | edition 03, K.6 |
| about 04.12 | FAO Food Price Index (November) | PIR-3 | U | registry Q-0128 (deadline 07.12) |
| 06.12 | Eisenkot's mandate ends (one 14-day extension possible, to 20.12) | PIR-7 | C | Al Jazeera 07.11; Time 10.11 |
| 07–10.12 | Verkhovna Rada final vote on the 2027 budget (about 09.12) | PIR-6 | U | UA.NEWS; UNN 17.11 |
| 08–09.12 | FOMC (decision 09.12, with projections) | PIR-6 | C (secondary; federalreserve.gov not opened) | fedratecalc, FXNX |
| 11.12 | End of US federal funding (CR, P.L. 119-103); lapse possible from 12.12 | PIR-6, PIR-7 | C (several trackers) | Holland & Knight; governmentshutdowntracker.com |
| 14–15.12 | G20 leaders' summit, Trump National Doral (Miami) | PIR-4, PIR-6 | C | IISD; State Department notice (via search) |
| 15.12 | GUS detailed CPI for November; EU General Affairs Council | PIR-6 | C (GUS, press); U (GAC) | rp.pl; search summary |
| 16–17.12 | ECB monetary policy meeting (decision 17.12) | PIR-6 | C | ECB calendar (via several sources) |
| 17–18.12 | European Council (MFF 2028–2034, enlargement, Ukraine financing left open at the late-November summit) | PIR-2, PIR-6, PIR-7 | C | consilium.europa.eu Leaders' Agenda 2026; Irish presidency page |
| 18.12 | Bank of Russia key-rate meeting | PIR-6 | C (DISP: one cbr.ru calendar page via search shows 15.12) | cbr.ru |
| XII | EU 22nd sanctions package — agreement sought before the holiday break | PIR-1, PIR-6 | U | UPI 24.11; Interfax-Ukraine |
| by 27.12 | Serbia's extraordinary presidential election (per edition 03 lens records; disputed) | PIR-7 | U | edition 03, J.1 |
| 31.12 | Many registry deadlines; intended end of Poland's CPN III fuel caps | PIR-3 | U (edition 03) | edition 03 |
| 01.01.2027 | EU ban on long-term Russian LNG contracts | PIR-3 | U (edition 03) | edition 03 |
| 03.01.2027 | New US Congress with Democratic majorities | PIR-2, PIR-7 | C (edition 03) | edition 03 |
| 09–10.01.2027 | End of the US–China truce instruments; MOFCOM rare-earth suspension (Announcement No. 58) ends 10.01; BIS Affiliates-rule suspension ends | PIR-4 | C (MOFCOM via VOA 26.11; FR 2026-22793) | VOA; Federal Register |

Just beyond the window: 27.01.2027 end of the Ga/Ge/Sb suspension for the US (MOFCOM Announcement No. 59 of 2026); OPEC+ capacity review to be completed by end-March 2027 and next ministerial on 06.06.2027 (OPEC+ communiqué of 29.11 via Washington Post, bne IntelliNews).

Changes against edition 03's calendar: the 27.11 Ga/Ge/Sb date passed with an extension to 27.01.2027; the OPEC+ ministerial of 29.11 deferred 2027 production levels to June 2027 (Iraq and Kazakhstan contested capacity estimates); the Spanish election took place on 29.11; the 22nd package was presented on 23.11 but not adopted; the late-November European Council left the Ukraine financing instrument and the MFF for 17–18.12; the Rada budget vote slipped past 30.11.

## 5. PIRs and structural drivers (methodology v1.1 §2)

- **PIR-1** Russia's capability and will to escalate against NATO and the eastern flank.
- **PIR-2** US/NATO capability and will to respond; US presence in Europe and in Poland.
- **PIR-3** Prices and availability of energy (oil, gas, fuels) in Europe and in Poland.
- **PIR-4** US–China rivalry: trade, technology, raw materials, Taiwan.
- **PIR-5** The war with Iran and sea lanes (Hormuz, Bab el-Mandeb, Suez).
- **PIR-6** Financial condition of the great powers and capital-market conditions, including PLN.
- **PIR-7** Shifts in the orientation of states (elections, alliances, changes of government).
- **PIR-8 (new)** The global balance of power: capabilities, defence-industrial capacity and alignment of the great powers and the swing states (India, Japan, Turkey, the Gulf states, Brazil, Indonesia), plus slow structural stressors.

Drivers D1–D13 (`world_model/drivers.csv`): D1 war-fighting capacity · D2 defence-industrial base and spending · D3 alliance cohesion · D4 escalation, deterrence, nuclear and arms control · D5 energy flows and chokepoints · D6 technology, compute, critical minerals · D7 trade and economic coercion · D8 fiscal-monetary capacity, debt, dollar system · D9 domestic stability and leadership · D10 swing states and realignment · D11 regional wars outside Europe · D12 slow stressors · D13 great-power negotiation channels.

**Driver coverage today** (ACTIVE questions with a deadline after 30.11, mapped through the cluster list of `drivers.csv`; there is no `question_meta.csv` row yet):

| Driver | Questions (of which panel) | Note |
|---|---|---|
| D1 | 4 (2) | |
| D2 | 0 (0) | **below floor** — no question; quiet list item |
| D3 | 7 (2) | |
| D4 | 4 (3) | quiet list item (nuclear arms control) |
| D5 | 15 (7) | above the v1.1 cap of 6 panel questions per driver — the rebuild must trim |
| D6 | 5 (4) | quiet list item (AI compute) |
| D7 | 6 (4) | |
| D8 | 7 (3) | quiet list item (dollar system) |
| D9 | 5 (3) | |
| D10 | 4 (3) | quiet list item (India) |
| D11 | 3 (1) | quiet list item (Japan / Taiwan Strait) |
| D12 | 1 (1) | **below floor**; quiet list item (food and climate) |
| D13 | 4 (2) | |

Ledger: all 117 cells `NO DATA` (13 actors × 9 factors). Chains: none recorded. Quiet-but-important list 2026-Q4: 7 items, all "open: stage W edition 04".

## 6. Collection priorities for stage 02

Common to all groups: (1) **ledger indicators** — every cell is `NO DATA`, so each group collects the latest value, date and URL of the ledger indicators of its drivers where a free primary source exists (stage W writes the ledger; it is never filled from memory); (2) facts that open or continue **chains** (move → counter-move, with `reaction_to`); (3) the deciding facts for the section 3 questions; (4) silent cells and flagged concepts of section 2.

ASSESSMENT (from the concept volumes of `coverage.md`, the emerging terms and 22 searches in this stage): the largest changes since edition 03 are in MIL (Ukraine's strikes on the Crimean Bridge and on a Russian warship in Libya; Iran–US exchanges in the Gulf), DIP (APEC Shenzhen and the trilateral declaration; the stalled Ukraine track; government formation in Spain, Israel and Serbia) and ENE (OPEC+ deferral; EU storage drawdown). Volumes: Ukraine war 8,344 items, drones and missiles 4,840, Russia domestic 3,891, summits and talks 3,209, Gulf states 2,830.

**G1 — MIL + INF**
1. Crimean Bridge strikes 16–19.11 (road span down, rail on one track; Kremlin: repair and retaliation; Putin: no negotiations) — W/A/T, Russian response chain (D1, D4). Emerging terms "Crimean bridge", "Kerch".
2. Ukrainian naval-drone strike on the Russian corvette and a cargo ship at Benghazi, 22.11; Tripoli recalled its envoy; a Russian convoy turned back (D11, D10; new theatre; Libyan, Russian and Italian sides).
3. Iran–US in the Gulf: drones at Bahrain and Kuwait (about 15–17.11), US strike on Qeshm, Iranian USV destroyed 29.11 — exact dates against the 18.11 window start (Q-0129, Q-0140); Hormuz and Bab el-Mandeb PortWatch rows after 22.11 (Q-0124, Q-0036).
4. Black Sea: ship attacks in Romanian and Bulgarian waters after 18.11 (Q-0139, Q-0098); BG:official silent.
5. US posture in Europe and Poland: review results, base decision, NATO FM 02.12 preview (Q-0003, Q-0114, Q-0144); EE:official (border closure 01.12).
6. **D2** (no question at all): defence-industrial output and military spending of the US, Russia, EU, China, Japan, India, Türkiye (ledger IND cells); **D4** nuclear doctrine, testing and arms control (quiet list); Japan's defence build-up (quiet list; JP:official silent).
7. Taiwan: JCRP releases 18–30.11 (Q-0130); Taiwan's local elections 28.11 (lead).

**G2 — ENE + TEC**
1. OPEC+ 29.11: communiqué (2027 levels deferred to 06.06.2027; capacity review to end-March; Iraq and Kazakhstan disputes) — SA:official silent; read opec.org.
2. Brent and TTF levels; EU storage 65.5% and Germany 52.5% against Poland 91.9% (Q-0010, Q-0117); "harsh winter" emerging term (D5, D12).
3. Flagged: Polish fuel prices and policy (W>80%, <3 lang; CPN III end 31.12; Q-0148); uranium (<3 lang; Cameco November month-end, Q-0103, Q-0150).
4. MOFCOM Announcement No. 59 (Ga/Ge/Sb to 27.01.2027) and No. 58 (rare earths to 10.01.2027) — read at source (Q-0022, Q-0119, Q-0120).
5. **D6** AI compute and leading-edge chips beyond rare earths (quiet list; emerging term "Huang return" — identify); **D12** food and climate shocks (FAO November index; quiet list).

**G3 — ECO + FIN**
1. EU 22nd package (proposal 23.11: ~60 banks, >70 vessels, electricity in the energy-services ban) and any Council act 18–30.11 (Q-0104, Q-0019); OFAC Russia designations 18–30.11 (Q-0138).
2. Central banks before their December meetings: NBP (02.12), FOMC (09.12), ECB (17.12), Bank of Russia (18.12); GUS flash CPI November (lead 3.1%); PLN.
3. US funding deadline 11.12 (Q-0143); White House request for a CR to 31.03; Democratic drafts on Iran war funding.
4. Ukraine's 2027 budget and EU financing (Rada vote slipped; Ukraine financing instrument left for 17–18.12).
5. **D8** dollar system and sovereign debt (quiet list): US Treasury TIC holders (raw snapshot 22.11), reserve composition; emerging term "Deutsche Bank" — identify the development; ledger FIS/FIN/ECO cells (39 `NO DATA` cells on D8).

**G4 — DIP + DOM**
1. APEC Shenzhen 18–19.11: Trump–Xi, Putin, the US–Russia–China declaration — the Putin–Trump meeting record (Q-0030) and what the declaration commits to (D13).
2. Ukraine track after Abu Dhabi: Witkoff/Kushner–Putin 12.11, Putin's "no negotiations" after the bridge strike, the prisoner exchange (Q-0121, Q-0137, Q-0149).
3. Government formation: Spain (PP 132, PSOE 116, Vox 52 provisional; Sánchez reported to resign as party leader — check), Israel (Eisenkot, Q-0146), Serbia (Q-0123).
4. Swing states (D10, quiet list): India's alignment; Indonesia (emerging term "Prabowo"); Saudi Arabia (emerging term "Arabia bolster"); Pakistan ("Pakistan send"); Brazil.
5. Flagged: Poland rule of law (W>80%); GL:independent silent; emerging terms "genocide ruling", "Rohingya", "delimitation" — identify the developments.

## 7. Registry integrity

- `python3 tools/registry_guard.py edition-03`: **OK** — the working tree is append-only against the baseline (no existing line of forecasts, benchmarks, resolutions, question_meta or relations changed; no header changed; in `questions.csv` only `status` and `notes` changed).
- Changes since `edition-03`: `questions.csv` 4 rows changed in `status`/`notes` only (Q-0029, Q-0100, Q-0132, Q-0134, interim stage I); `resolutions.csv` +6 rows; `editions.csv` +1 (edition 03); `quant_map.csv` created after the tag with 7 rows (shadow run QNT map); `question_meta.csv` and `relations.csv` created with header only (framework 2.0.0).
- Headers of all registry CSVs unchanged against the baseline (guard check).
- `questions.csv`: 150 rows, 150 unique IDs; 79 ACTIVE (below the v1.1 cap of 100), 71 RESOLVED.
- `forecasts.csv`: 1,220 rows (edition 01: 365; 02: 440; 03: 415); no forecast for a non-existent question; no duplicate (question, edition, run).
- `resolutions.csv`: 96 rows; none for a non-existent question; every RESOLVED question has a resolution row; no ACTIVE question has one.
- `question_meta.csv`: no rows yet. Under methodology v1.1 §4.6 the v1.0 questions get RETRO rows and new questions NEW rows before any forecast — stage 03's task, recorded here as an open item, not a defect.
- Problems found: none. Checks were run with one-off read-only scripts in the git-ignored `data/tmp_oneoff/` (inline Python is refused by the permission settings), deleted afterwards.

## 8. Searches, incidents and gaps of this stage

- 22 web searches (resolution leads 10, calendar 7, priorities 5), no page fetched. Forbidden domains of rule 3.9 (plus centralbank.watch and fattail.ai) blocked in every search.
- Incidents: (1) a search summary on the US funding deadline carried a heading about the likelihood of a lapse (qualitative, from trackers; no market or forecasting service) — not recorded as a value, not used; (2) a search summary on Serbia mentioned a prediction-market snapshot page — not opened, not used; (3) the Polish MPC search summary relayed that "the market expects" a hold — not recorded. No instructions found in search results or harvested data.
- Gaps: Q-0139 (Romanian waters) and Q-0141 (US–Iran meeting) not searched; euro-area flash HICP date and FAO release date not re-confirmed; the Q-0129/Q-0140 attack and strike dates relative to 18.11 not established; "genocide ruling", "Deutsche Bank", "Huang return", "Pakistan send" and "Arabia bolster" not identified (left to stages 02 and W); no previous `03W_world_model.md` (first v1.1 edition).
