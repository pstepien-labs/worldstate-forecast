# Edition 06 — plan (stage 00)

Stage 00 run on 17.12.2026 (20:36–) for the state date 17.12.2026, in AUTO mode (autopilot; no user questions). Second edition under methodology v2.0, the World Board (`methodology/methodology_v2.0.md`), and the first on the world graph (schema 4, framework 4.x). Facts below carry a date and a source; items marked ASSESSMENT are judgements. Items from search summaries and harvested titles are **leads** for stages 01, BB and MS, not evidence. This file contains no probabilities.

## 1. Edition parameters and versions

| Parameter | Value |
|---|---|
| NR | 06 |
| STATE_DATE | 17.12.2026 (regular +14 days after edition 05; no early-date override in `autopilot.conf`) |
| PERIOD_FROM | 03.12.2026 (the previous state date, the stage 00 default; the methodology names no other window for this edition) |
| DIRECTORY | `editions/2026-12-17_edition-06` |
| PREVIOUS | `editions/2026-12-03_edition-05` |
| PREV_TAG | `edition-05` (commit 3e029d7, "edition-05 stage-08") |
| REGISTRY_BASELINE | `edition-05` (the previous edition's tag; `methodology/methodology_changes.md` names no other baseline) |
| Methodology | **v2.0** ("In force from edition 05"; frozen). v1.0 and v1.1 questions are still resolved and scored as their own cohorts |

Output of `python3 tools/pipeline.py versions` at the start of the stage (after the edition directory and CURRENT.md were created, before any commit):

```
framework_version 4.3.0 · methodology_version v2.0 · harvester_version 1.5.1
commit 0248dea5d456 · branch main · dirty_files 2 (editions/CURRENT.md, editions/2026-12-17_edition-06/)
edition 06 · claude_cli 2.1.339 (Claude Code)
```

Model: claude-opus-5-5. The stage H commit (4e3144e, "edition-06 stage-H") was made inside this stage; versions unchanged.

**Previous edition closed.** `python3 tools/pipeline.py status` reported every step of edition 05 (00, H, 01, BB G1–G5, MS G1–G5, BU, BF, 07, 08) as done; tag `edition-05` exists (3e029d7). Since the tag: interim stage I (10.12), frameworks 3.0.1 → 4.3.0 (world graph schema 4, ingest, refinement, deterministic daily refresh; last framework commit 5287256 on 08.12), daily graph refreshes and coverage audits to 17.12, reference data refresh 2026-W50. No framework change is pending, so rule 3.14 is respected.

**Pipeline of this edition (`tools/pipeline.py`):** 00 → H digest → 01 → BB G1–G5 → MS G1–G5 → BU → BF → 07 → 08. Stage BB runs again because `world_board/BASELINE_DUE` says edition 06 completes the baseline (check reference records against primary sources; fill foreign forces from `data/refine/base_candidates.csv`, arms suppliers, currency and payment ties, US/UK sanctions, occupations, power projection).

**World Board and graph at the start (`python3 -m tools.board status`, 17.12.2026):** 196 tiles; 889 active graph relations (MEMBER_OF 421, GOVERNS 199, FORCES_PRESENCE 126, ARMED_CONFLICT 90, SANCTIONS 33, PROXY_SUPPORT 8, TRAINING_MISSION 7, JOINT_EXERCISE 3, CONTROLS 1, CURRENCY_ANCHOR 1); 102 tiles with a security tie, 7 with an economic alignment tie; GDP for 191 tiles, military spending 164, forces 165; nuclear-armed 9; power-projection rows 1; trade exposure 36,703 pairs (2023); 21 moves in the graph (14 of edition 05, 7 from the daily refresh, one more retracted); last snapshot edition 05. `python3 -m tools.board check`: rule tables OK, graph OK.

## 2. Harvest window actually covered and its gaps

Stage H (mode digest) was run inside this stage; details in `02_harvest/harvest_notes.md`.

- Window 03.12–17.12.2026: 75,395 items (36,662 matched), 38 languages, 88 countries, Western share 24%. No late start: one event log per day 03.12–17.12.
- Sources at the state date: 239 enabled — 221 ok, 15 GDELT queries throttled (normal), 2 retrying (`ecb_dfr`, `mid_ru`), 1 failing: **`gdelt_events_dyads`** (TLS error since 04.12; the methodology's lead source for the sweep has only the 03.12 dyads in the window). Intermittent: `tasnim_en`, `mofcom_en`.
- Series lag at the state date: PortWatch daily rows end 13.12; FRED Brent has no rows 09–11.12 (08.12: 101.36, 14.12: 84.28 USD/bbl); EIA Brent to 15.12.
- Daily graph refresh (stage G) in the window: 13.12, 14.12 and 15.12 ran 0 of 12 tiles (all sessions incomplete, `AUTOPILOT_INBOX.md`); 11.12 and 17.12 one incomplete tile each. 99 of the 176 tiles with act-word leads in the window had been reviewed by stage G by 17.12; 77 had never been reviewed (G3 28, G4 18, G1 16, G5 9, G2 5, Holy See 1).
- Balance: US (0.20), China (0.06), EU (0.22), Japan (0.46), North Korea (0.16) under-covered; Russia, Qatar, UK, UAE, Türkiye over-covered. Silent required cells: NATO, SA, JP, EE, BG official; VE state/loyal; GL independent.

## 3. Questions to resolve in stage 01

Registry: 194 questions — 103 ACTIVE (95 v1.x, 8 v2.0 board questions Q-0187–Q-0194, deadlines 30.06.2027–31.12.2027), 91 RESOLVED. No resolution awaits verification (`status --json`: `pending_verification`, `verification_retry`, `verification_disputed` empty). Leads come from harvested titles (corpus searches 04–17.12) and this stage's searches; stage 01 must read the named deciding source.

### 3.1 Deadline ≤ 17.12.2026

**None.** The nearest deadlines are Q-0118 (18.12) and Q-0146 (20.12).

### 3.2 Event may already have occurred, or the deciding decision is taken

| ID | Deadline | Lead (stage 00) |
|---|---|---|
| Q-0146 | 20.12 | Gadi Eisenkot sworn in as prime minister after a Knesset vote, 10–11.12.2026 (harvested titles: Al Jazeera 10.12, Gulf News, CGTN, China Daily, Euronews 11.12). Check the vote date on the deciding source (Times of Israel). Its outcome also activates the CONDITIONAL **Q-0169** (no VOID) |
| Q-0017 | 31.12 | ECB raised its three key rates by 25 bp on 17.12.2026, deposit rate to 2.75% per FT (harvested titles: FT, DW, Euronews, Anadolu 17.12). Read the ECB press release of 17.12 |
| Q-0019 | 31.12 | **EU Council press release of 17.12.2026: "22nd package of sanctions"** (harvested from consilium; also Anadolu, Moscow Times, Ukrainska Pravda, TASS 17.12). Settles the naming conflict noted at interim stage I: the Council itself names a 22nd package adopted 17.12 |
| Q-0143, Q-0178 | 31.12 / 28.02 | Senate passed a funding bill (Anadolu 12.12, 03:31); Trump signed it, "averting last-minute shutdown" (Al Jazeera 12.12). Stage 01 must check on opm.gov whether any lapse began on 12.12 before the signature |
| Q-0109 | 31.12 | NDAA FY2027 not enacted: the House rejected the bill / scuttled its rule (Guardian 17.12, Breaking Defense 15.12); senators working through the weekend (Defense News 17.12) |
| Q-0077, Q-0119, Q-0147, Q-0180 | 10.01 / 10.01 / 10.01 / 27.01 | China's ministry says China and the US will keep working to extend the trade truce; SCMP 17.12 titles it a confirmed further extension (The Hindu, OilPrice, SCMP 17.12). Q-0077 needs announcements by **both** governments; check MOFCOM and the White House |
| Q-0008, Q-0007, Q-0115 | 31.12 / 31.12 / 30.06 | FRED Brent spot 101.36 (08.12) → 84.28 (14.12) → 83.33 (15.12); no rows 09–11.12; Interfax 17.12: Brent at 88.05. The ICE front-month settlements for 09–16.12 must be read for Q-0008 (threshold 80) |
| Q-0123 | 31.12 | Serbia: no new government found; Speaker Čupić acting as president (Spiegel 12.12); presidential election 27.12 |
| Q-0121, Q-0158 | 31.12 / 28.02 | No trilateral delegation meeting found; Russia "ready to continue" trilateral talks (TASS 16.12); holiday ceasefires announced (24–26.12, 31.12–02.01, 06–08.01, Moscow time; Al Jazeera, Meduza 14.12) |
| Q-0038, Q-0028, Q-0036, Q-0140, Q-0141 | 31.12 | Blockade still in force (Iranian spokesman, Tasnim 17.12; TASS press review 17.12); tankers hit mines near Hormuz and Iran says it downed a US drone (Mehr, Anadolu, MEE 17.12); FT 16–17.12 on an alleged go-between in US–Iran talks. PortWatch Hormuz daily maximum 12 (01–13.12). No in-person meeting or confirmed US strike on Iranian land found in the titles |
| Q-0068 | 31.12 | Saudi-led air operation against Houthi sites (graph move MV-20261206-01, 05.12); no US strike found in titles |
| Q-0016 | 31.12 | No further MPC decision meeting in 2026 (interim stage I) |
| Q-0118 | 18.12 | Bank of Russia board meeting 18.12.2026 (cbr.ru calendar, read 17.12) — after the state date |
| Q-0010 | 01.01.2027 | AGSI+ EU storage 56.75% on gas day 15.12.2026 (harvested), falling 0.3–0.7 points a day |
| Q-0177 | 26.02.2027 | DGS10 4.84% (15.12), maximum in window 5.08 (03.12) |

## 4. Calendar 17.12.2026–28.01.2027 (6 weeks)

| Date | Event | Confirmed (source, checked 17.12.2026) |
|---|---|---|
| 17.12 | ECB monetary policy meeting (day 2) and press conference | ecb.europa.eu meeting calendar |
| 18.12 | Bank of Russia key-rate meeting (last of 2026) | cbr.ru calendar of key-rate decisions |
| 20.12 | Deadline of Q-0146 | registry |
| 22.12 | South Sudan general election — **disputed**: AP (06.2026) gave 22.12; TRT World reports a postponement to 11.02.2027 (undated item, one source) | pbs.org (AP); trtworld.com |
| 23.12 | Kyrgyzstan: presidential campaign opens | timesca.com; report.az |
| 24–26.12 | Russian holiday ceasefire, Western Christmas (Moscow time; Kyiv time differs by one hour) | aljazeera.com 14.12; meduza.io 14.12; kyivindependent.com |
| 27.12 | Serbia: presidential election (called 26.11 by Speaker Čupić; SNS fields no candidate) | n1info.rs; Reuters via streetinsider.com |
| 31.12–02.01 | Russian holiday ceasefire, New Year | as above |
| 31.12 | Deadline of most v1.0–v1.1 questions (§3.2); Poland CPN III fuel price caps end (extension undecided — edition 04, not re-checked) | registry |
| 03.01.2027 | New US Congress convenes | edition 04 (not re-checked) |
| 06–08.01 | Russian holiday ceasefire, Orthodox Christmas | as above |
| 10.01 | US–China trade truce, MOFCOM rare-earth suspension and BIS Affiliates-rule suspension end (Q-0077, Q-0119, Q-0147) | registry; extension talks (harvested 17.12) |
| 16.01 | Nigeria: presidential and National Assembly elections (INEC revised timetable; governorship 06.02) | thisdaylive.com 27.02.2026; allafrica.com (no later confirmation read) |
| 18–22.01 | World Economic Forum annual meeting, Davos | davos.ch; weforum.org |
| second half of January | European Council on Ukraine funding for 2027 (EUR 45bn) and the MFF — date not announced | eurointegration.com.ua 10.12. **Conflicting:** the same report says the 17–18.12 summit would not take place, while harvested titles of 16.12 report an EU summit with Zelenskyy addressing leaders |
| 26–27.01 | FOMC meeting (tentative until confirmed at the preceding meeting) | federalreserve.gov FOMC calendar |
| 27.01 | Kyrgyzstan: presidential election; MOFCOM No. 59 suspension ends (Q-0180) | iacis.ru; report.az; registry |
| 27.01 | Montenegro parliamentary election (Wikipedia listing only) | **not confirmed** |
| — | Outside the window: ECB 03–04.02.2027; Bank of Russia 12.02.2027; German Federal Assembly 30.01.2027 (Wikipedia only) | ecb.europa.eu; cbr.ru |
| — | NBP MPC: 2027 schedule not found; Armenia: constitutional and EU/EAEU referendums planned for 2027 with no date | gap; oc-media.org, rferl.org (09–10.12) |

## 5. Board concepts that steer collection (methodology v2.0 replaces PIRs and drivers)

Methodology v2.0 has no PIR list and no driver list: the board is the requirement. v1.x PIRs and drivers still define v1.x questions and their resolution (`methodology_v1.0.md`, `methodology_v1.1.md`), nothing else.

- **Dimensions:** security (ties from graph facts: defence treaty membership, forces presence, arms-import shares, training missions, joint exercises; military weight), economic alignment (customs union, currency anchor, sanctions regime joined, FTA in force, payment system, bloc; the EU as one camp) and leverage (exposure, one map per holder).
- **What counts:** only moves (§5.1): treaty or pact, presence, arms, force used, regime, trade measure, supply deal, concession, finance, trade bloc. Statements, threats, plans, MoUs and summit language are signals and are **not stored** in the graph (framework 4.0).
- **Evidence (§5.2, enforced by `python3 -m tools.graph promote`):** a primary source or two independent sources from different sides; no_republish outlets refused.
- **Decisive moves (§3.5):** a defence treaty, a base or troop deployment by invitation, a coup or government change that reverses alignment, a customs union, an occupation of the capital.
- **Inside-camp frictions are not analysed** (§1).

## 6. Collection priorities for stages BB and MS (sweep groups G1–G5)

Every item is a **lead** for a possible move or fact; the sweep decides. Sources: harvest corpus title searches (04–17.12), the edition 05 swing board (report §4), the graph moves of the daily refresh, the stage G lead counts, and this stage's searches. Tiles "never reviewed" have act-word leads in the window and no stage G review yet.

**G1 — Europe and Central Asia.**
1. Ukraine: a defence pact with the EU signed 17.12 (Politico Europe title) — treaty move candidate; holiday ceasefires (signals until observed; strikes and territorial control remain force-used moves); Kerch bridge strikes (⚠<3 lang).
2. EU 22nd sanctions package adopted 17.12 (Council press release; 163 listings and shadow-fleet vessels per TASS and OilPrice titles) — trade measure towards RUS, dated on the state date.
3. Armenia: Russia insists Armenia keeps CSTO guarantees "despite suspension" (Hetq 11.12) — check whether a formal act exists (Q-0189); White House lists US deals with Armenia and Azerbaijan (OC Media 17.12) — contracts only if signed; referendums are plans.
4. Serbia: presidential election 27.12 (after the window); NIS sale (Q-0191); explosions at the Barič explosives factory (domestic).
5. Kyrgyzstan (election 27.01), Tajikistan, Turkmenistan; never-reviewed lead tiles NLD, SWE, ROU, GRC, MNE, IRL, LUX, HRV.
6. BB: Belarus, Moldova, Georgia, Azerbaijan foreign forces and arms suppliers; power projection for the UK, France, Russia (owner rule questions in the inbox stay open).

**G2 — Middle East, North Africa, Afghanistan and Pakistan.**
1. Gulf war: blockade of Iranian ports continues; mines and tanker attacks near Hormuz, an Iranian claim of a downed US drone (17.12); Finland sent officers to a Hormuz operation (Yle 17.12) — presence leads; Saudi-led air operation against the Houthis (05.12) and Houthi strikes on Riyadh (06.12) are already in the graph.
2. Mecca Joint Defence Agreement (SAU–PAK–TUR): entry into force still unconfirmed (Q-0188; ⚠<3 lang, 5 items); Pakistani troops in Saudi Arabia recorded (MV-20261205-02).
3. Israel: new government 10–11.12 (inside the US camp; not a shift); recognition of Somaliland (MEE 17.12; see G3); Israeli strikes in Syria.
4. Lebanon: UNIFIL leaving (MEE 16.12) — presence change of contributing states; UNDOF mandate extended six months (17.12).
5. Never-reviewed lead tiles: Jordan, Tunisia, Algeria.

**G3 — Sub-Saharan Africa (28 never-reviewed lead tiles, the largest group).**
1. Somalia/Somaliland: UAE named an envoy to Somaliland, Israel's recognition (Africanews, MEE 17.12) — territory and recognition leads for the SOM tile.
2. Sudan: Russian naval facility (Q-0190); Sudan chairs the Eastern Africa Standby Force (AllAfrica 17.12).
3. Mali (Q-0193; lead tile never reviewed), Guinea-Bissau (military regime delayed elections, AllAfrica 16.12), South Sudan (election date disputed), The Gambia (Barrow re-elected; Xi's congratulations 14.12 — no alignment reversal on its face).
4. Concessions and minerals: Kangankunde rare-earth mine opened in Malawi (Mining Technology, Africanews 15.12).
5. Never-reviewed lead tiles RWA, SEN, GHA, UGA, TGO, SSD, MDG, GIN, GMB; gap tiles ERI, GAB, GNB, GNQ, LBR.

**G4 — East and South Asia, Pacific.**
1. US–China: truce extension (Q-0077 and the suspensions), export controls in force; China–US–Russia peace declaration text (SCMP 17.12; a signal).
2. India: Canada–India trade and defence pacts agreed (Japan Times 13.12 — check signature); an EU–India free-trade signature reported in a Euronews title of 16.12 — this stage's two web searches found only the January 2026 conclusion, so unconfirmed (trade-bloc move candidate for IND).
3. Pacific: Solomon Islands treaty with Australia (Q-0187); Solomon Islands selected for a US support programme (RNZ 14.12; signal until signed); Fiji lead tile never reviewed.
4. Never-reviewed lead tiles MMR, PHL, THA; gap tiles FSM, KHM, KIR, LAO. North Korea and Taiwan (NDAA provisions stalled).

**G5 — Americas.**
1. Venezuela: Reliance joins a USD 7.5bn oil project (OilPrice 17.12) — supply deal or concession candidate; Maduro in a US court; ICC warrants (not moves); US–Venezuela military cooperation agreement of 18.11 (edition 05 lead).
2. Brazil: Pentagon funding behind the buyer of a rare-earth mine (Hindustan Times 17.12) — finance or concession lead.
3. Honduras (second-round initiative), Guatemala (elections ahead); never-reviewed lead tiles SLV, GTM, URY; gap tiles GRD, GUY, HND, KNA, LCA.
4. Cuba: the US sanctions programme (EO 14404) is in the graph (MV-20261212-02).

**Cross-cutting.** OFAC SDN list: 24 rows added and 49 removed on 16.12 (programmes not read). G20 Miami (14–15.12) and the Trump–Xi dinner produced signals unless an agreement was signed. Silent official cells (NATO, SA, JP) need web search.

## 7. Registry and graph integrity

- `python3 tools/registry_guard.py edition-05`: **OK** — the working tree is append-only against the tag (registry, board snapshots, graph files and claims).
- `questions.csv`: 194 rows, IDs unique; 103 ACTIVE, 91 RESOLVED.
- `forecasts.csv` (1,838 rows), `resolutions.csv` (122), `question_meta.csv` (108), `question_subjects.csv` (8), `benchmarks.csv` (170): no question ID missing from `questions.csv`; no duplicate (question, edition, run) key in `forecasts.csv`. Headers checked by the guard. (Only counts and keys were read; no values.)
- `python3 -m tools.board check`: rule tables OK, graph OK.
- **Problem found (tool, not data):** `python3 -m tools.graph changes --since 2026-12-04` stops with `KeyError: 'date'` in `tools/graph/queries.py` line 162, on the `retract` record of MV-20261204-02, which has no date. Stages MS and BU use this query; until it is fixed they can read `world_graph/events.jsonl` directly. Not repaired here (stage 00 changes no software); listed in `AUTOPILOT_INBOX.md`.
- Nothing repaired.

## 8. Searches, incidents and gaps of this stage

- Web: 13 WebSearch calls (calendar 10, priorities 3) and 3 WebFetch calls (cbr.ru key-rate calendar, federalreserve.gov FOMC calendar, ecb.europa.eu meeting calendar). Harvest corpus: about 45 title searches (`tools.harvester search`) for resolution and priority leads; a one-off command counted act-word leads per tile without writing the daily plan file.
- Incidents: none. No forbidden domain was visited, no forbidden phrase searched; no instructions were found in the content viewed.
- Gaps: NBP 2027 MPC schedule; South Sudan election date (disputed); Montenegro and German Federal Assembly dates (Wikipedia only); the date of the January European Council and whether a summit met on 16–17.12; an EU–India FTA signature in December; the 03.01.2027 Congress date and Poland's CPN III end date were not re-checked.
