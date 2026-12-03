# Edition 05 — plan (stage 00)

Stage 00 run on 03.12.2026 (17:10–) for the state date 03.12.2026, in AUTO mode (autopilot; no user questions). This is the **first edition under methodology v2.0, the World Board** (`methodology/methodology_v2.0.md`). Facts below carry a date and a source; items marked ASSESSMENT are judgements. Items from search summaries and harvested titles are **leads** for stages 01, BB and MS, not evidence. This file contains no probabilities.

## 1. Edition parameters and versions

| Parameter | Value |
|---|---|
| NR | 05 |
| STATE_DATE | 03.12.2026 (owner-approved early edition: `AUTOPILOT_NEXT_STATE_DATE=2026-12-03` in `autopilot.conf`; the regular +14-day date would be 14.12.2026) |
| PERIOD_FROM | **16.11.2026** — methodology v2.0 §12 item 2: the first sweep covers "moves since 16.11.2026". The stage 00 prompt's default (the previous state date, 30.11.2026) would give a 3-day window; the methodology's window is used (decision recorded in `log.md` and `AUTOPILOT_INBOX.md`) |
| DIRECTORY | `editions/2026-12-03_edition-05` |
| PREVIOUS | `editions/2026-11-30_edition-04` |
| PREV_TAG | `edition-04` (commit 8994793, "edition-04 stage-08") |
| REGISTRY_BASELINE | `edition-04` (the previous edition's tag; `methodology/methodology_changes.md` names no other baseline) |
| Methodology | **v2.0** (`methodology/methodology_v2.0.md`: "In force from edition 05 (state date 03.12.2026)"; frozen). v1.0 and v1.1 questions are still resolved and scored as their own cohorts |

Output of `python3 tools/pipeline.py versions` at the start of the stage (after the edition directory and CURRENT.md were created, before any commit):

```
framework_version 3.0.0 · methodology_version v2.0 · harvester_version 1.5.1
commit 2108362cbf98 · branch main · dirty_files 3 (editions/CURRENT.md, reviews/learning/provenance.jsonl, editions/2026-12-03_edition-05/)
edition 05 · claude_cli 2.1.325 (Claude Code)
```

Model: claude-opus-5-5. The stage H commit (ce32b3d, "edition-05 stage-H") was made inside this stage; versions unchanged. The dirty `reviews/learning/provenance.jsonl` was a pre-existing uncommitted line (an L2 start of 02.12.2026 with no end; the v1.x learning loop is now off, `AUTOPILOT_LEARN=off`); it was committed unchanged with the stage H commit.

**Previous edition closed.** `python3 tools/pipeline.py status` reported every stage of edition 04 (00 to 08) as done; tag `edition-04` exists (8994793). Since the tag: edition 04 registered, brief and site; learning L1 (02.12); framework 2.0.2 fixes; framework 3.0.0 (methodology v2.0, two commits) and the autopilot resume of 03.12.2026. No framework change is pending, so rule 3.14 is respected.

**Pipeline of this edition (framework 3.0, `tools/pipeline.py`):** 00 → H digest → 01 → BB G1–G5 (baseline: no board snapshot exists yet) → MS G1–G5 → BU → BF → 07 → 08. Lenses A/B/C/B2, the red team, stage 02 fact collection and stage W are retired for v2.0 editions.

**World Board at the start (`python3 -m tools.board status`, 03.12.2026):** 196 tiles; 120 curated security-tie rows, all arms-supplier rows, covering 40 tiles; economic leverage data for 0 tiles; power-projection rows 0; moves 0; no board snapshot. `python3 -m tools.board check`: curated tables OK. Whether `COMTRADE_API_KEY` is set was not checked (`.env` is never read); stage BB will find out from the tool.

## 2. Harvest window actually covered and its gaps

Stage H (mode digest) was run inside this stage; details in `02_harvest/harvest_notes.md`.

- Window 16.11–03.12.2026: 92,240 items (45,903 matched), 54 languages, 128 countries, Western share 25%.
- **No late start:** the harvester (launchd) ran every day of the window; one event log per day 16.11–03.12.
- Sources at the state date: 233 enabled — 213 ok, 19 throttled (GDELT, normal), 1 failing (`rodong_en`, since 28.11). Intermittent: `tasnim_en`, `mofcom_en`, `eia_brent`.
- The digest files G1–G4 are the v1.x thematic groups; the v2.0 sweep groups are geographic (§6). Stage MS should query the corpus per tile (`python3 -m tools.harvester search "<country>" --from 2026-11-16 --to 2026-12-03`).
- Series lag at the state date: PortWatch daily rows end on 29.11; EIA Brent API ends 24.11 (FRED DCOILBRENTEU has 01.12); FAO index last snapshot 20.11.
- Balance: US (0.18), China (0.09), EU (0.23), Japan (0.37) and North Korea (0.15) under-covered against their weight; Russia, Qatar, UK, Brazil, Türkiye over-covered. Silent required cells: SA, JP, EE, BG official; GL independent.

## 3. Questions to resolve in stage 01

Registry: 186 questions — 100 ACTIVE, 86 RESOLVED. No resolution awaits verification (`status --json`: `pending_verification`, `verification_retry` and `verification_disputed` empty). All ACTIVE questions are v1.0/v1.1 questions; there are no v2.0 board questions yet (stage BF writes the first). Harvested values come from `02_harvest/indicators.md` and `data/harvest/datasets/observations.jsonl`; leads must be checked against the named resolution source in stage 01.

### 3.1 Deadline ≤ 03.12.2026 (3 questions)

| ID | Deadline | Deciding source | Harvested value / lead found in stage 00 |
|---|---|---|---|
| Q-0124 | 30.11 (window 18–30.11) | IMF PortWatch | Carried over from edition 04 (data lag). **Harvested Hormuz daily totals 18.11–29.11: 3, 3, 4, 4, 1, 1, 0, 1, 2, 3, 2, 3** (maximum 4). The 30.11 row is not yet harvested — read the layer for 30.11 |
| Q-0126 | 30.11 | FRED DCOILBRENTEU | Carried over from edition 04 (data lag). **Harvested FRED value for 30.11.2026: 99.13 USD/bbl** (01.12: 98.28). Confirm on FRED |
| Q-0145 | 03.12 | Eurostat flash HICP (euro area, November 2026) | **Harvested Eurostat PRC_HICP_FPD, release of 01.12.2026 11:00: November 2026 3.7%** (October 4.0%). Confirm on the Eurostat release |

### 3.2 Later deadline, but the event may already have occurred or the deciding decision is taken

| ID | Deadline | Lead (stage 00) |
|---|---|---|
| Q-0016 | 31.12 | MPC decision of 02.12.2026: rates unchanged (TVN24 and Bankier.pl, 02.12, harvested titles). Bankier's title says rates stay unchanged until the end of 2026 — check on nbp.pl whether any further MPC decision meeting is scheduled before 31.12 (the 2027 schedule was not found on 03.12) |
| Q-0019 | 31.12 | 22nd package: presented by the Commission 23.11.2026; intellinews reports EU ambassadors backing it (date not read); one law-firm note and a Meduza item of 12.10 speak of an October adoption — conflicting, probably a listing expansion under the 21st package. Check Council press releases and the Official Journal |
| Q-0146, Q-0169 | 20.12 | Eisenkot concluded coalition deals with centre parties (Le Monde, FT, The National, 01.12); a minority-government vote was expected before the mandate deadline of 06.12 (Jerusalem Post live blog). No confidence vote found by 03.12 |
| Q-0123 | 31.12 | Serbia: no government found; presidential election called for 27.12 by Speaker Čupić (N1, ABC/AP, 26.11) |
| Q-0121, Q-0158 | 31.12 / 28.02 | No US–UA–RU delegation meeting found 30.11–03.12; Kremlin "hopes" for trilateral talks by the end of the year (Ukrainska Pravda 30.11; TASS 01.12) |
| Q-0140, Q-0141, Q-0028, Q-0038 | 31.12 | No US strike on Iranian land found 30.11–03.12; Rubio said the President sees no immediate need for military action (Hindustan Times, 02.12); reports that Israel held back from a strike the week before (Arab News, Middle East Eye, 30.11–01.12). Blockade in force (edition 04) |
| Q-0143, Q-0178 | 31.12 / 28.02 | CR H.R. 6500 funds the government to 11.12.2026 (signed 02.09; Harvard OFR, AACOM); talks to avert a lapse continue, Democrats seek limits on Iran war funding (Anadolu, Hindustan Times, Gulf News, 03.12) |
| Q-0144, Q-0182, Q-0003, Q-0160 | various | Rubio: the US consults NATO allies on "backfilling" European posture changes, "no surprises" (Anadolu, 02.12). No decision announcement found |
| Q-0068 | 31.12 | Houthi missile attack on Riyadh condemned by the GCC (Arab News, 03.12); Pakistan's defence minister threatens a military response (TASS, 03.12). No US strike on Houthi targets found in the lead scan |
| Q-0128 | 07.12 | FAO November index due after the state date (release date not re-checked) |
| Q-0142 | 09.12 | FOMC 08–09.12 (federalreserve.gov); Fed target range 3.75–4.00% on 02.12 (FRED, harvested) |
| Q-0118 | 18.12 | Bank of Russia board meeting 18.12.2026 (cbr.ru press page) |
| Q-0010 | 01.01.2027 | AGSI+ EU storage 63.93% on gas day 01.12.2026 (harvested) |

## 4. Calendar 03.12.2026–14.01.2027 (6 weeks)

| Date | Event | Confirmed (source, checked 03.12.2026) |
|---|---|---|
| 04.12 | Polish Sejm final vote on the 2027 budget (planned) | edition 04 state block (not re-checked) |
| 05.12 | The Gambia: presidential election (Barrow seeks a third term) | thepoint.gm (IEC chairman); IEC gazette via search summary |
| 06.12 | Israel: Eisenkot's mandate expires (vote on a minority government expected before) | jpost.com live blog |
| 06.12 | Guinea-Bissau: presidential and assembly vote (one listing only) | **not confirmed** (socialistinternational.org list only) |
| 08–09.12 | FOMC meeting (with projections) | federalreserve.gov FOMC calendar |
| 11.12 | US continuing resolution expires; a lapse would begin 12.12 | ofr.harvard.edu; aacom.org |
| 11.12 or 02.12 | Indonesia: MPR vote on a vice-president (date disputed in edition 04) | edition 04 (DISP; not re-checked) |
| 13.12 | Haiti first round — **postponed**: CEP calendar of 28.10.2026 moves it to 18.07.2027 (Rio Times; not checked on the CEP site) | riotimesonline.com; electionguide.org |
| 14–15.12 | G20 leaders' summit, Trump National Doral, Miami | city of Doral; US Treasury (via search summary) |
| 15.12 | EU General Affairs Council prepares the European Council | data.consilium.europa.eu (GAC agenda) |
| 16–17.12 | ECB Governing Council monetary policy meeting (press conference 17.12) | ecb.europa.eu calendar |
| 17–18.12 | European Council (MFF, enlargement; Ukraine 2027 loan back on the table per edition 04) | data.consilium.europa.eu; eunews leaders' agenda |
| 18.12 | Bank of Russia key-rate meeting | cbr.ru |
| 20.12 | Deadline of Q-0146 (Israeli government) | registry |
| 22.12 | South Sudan: first general election (status as of mid-2026 sources) | AP via PBS/WTOP (06.2026); allAfrica (07.2026); no late-2026 confirmation |
| 23.12 | Spain: new Congress convenes | edition 04 (Euronews; not re-checked) |
| 27.12 | Serbia: presidential election | n1info.rs; ABC/AP; cyprus-mail (26.11) |
| 31.12 | Poland CPN III fuel price caps end (extension undecided) | edition 04 state block (not re-checked) |
| 03.01.2027 | New US Congress (Democratic House and Senate majorities) | edition 04 (Al Jazeera) |
| 10.01.2027 | US–China trade truce, MOFCOM rare-earth suspension (No. 58) and BIS Affiliates-rule suspension all end | registry Q-0077, Q-0119, Q-0147; edition 04 fact records |
| 26–27.01.2027 | FOMC (tentative), outside the window; 27.01 MOFCOM No. 59 suspension ends (Q-0180) | federalreserve.gov; registry |
| — | NBP MPC: no 2027 schedule found (nbp.pl schedule page showed no 2027 table in search results) | gap |
| — | Brazil: a garbled IDEA listing of a 06.12 second round | **not confirmed; probably wrong** (Brazil votes in October) |

## 5. Board concepts that steer collection (methodology v2.0 replaces PIRs and drivers)

Methodology v2.0 has no PIR list and no driver list: the board is the requirement. v1.x PIRs and drivers still define v1.x questions and their resolution (`methodology_v1.0.md`, `methodology_v1.1.md`), nothing else.

- **Dimensions:** security (sourced ties: treaty 40, bases or troops 25, main arms supplier 25 × share, trainers or contractors 10, joint exercises 5; military weight) and economic (pairwise leverage on six channels: energy, critical materials, technology inputs, food and fertiliser, export markets, finance; the EU as one player).
- **What counts:** only moves (§5.1): treaty or pact, presence, arms, force used, regime, trade measure, supply deal, concession, finance, trade bloc. Statements, threats, plans, MoUs and summit language are signals with zero weight.
- **Evidence (§5.2):** a primary source or two independent sources from different sides; the three-perspective rule only for disputed moves.
- **Decisive moves (§3.5):** a defence treaty, a base or troop deployment by invitation, a coup or government change that reverses alignment, a customs union, an occupation of the capital.
- **Inside-camp frictions are not analysed** (§1): e.g. Poland's rule-of-law dispute or Germany–France matter only if they change a tie.

## 6. Collection priorities for stages BB and MS (sweep groups G1–G5)

No board exists yet, so the swing board is not computed; stage BB builds the baseline first. The priorities below come from the harvest (`coverage.md`, corpus searches 16.11–03.12), section E of the edition 04 report and this stage's searches. Every item is a **lead** for a possible move; the sweep decides.

**G1 — Europe and Central Asia (53 tiles).**
1. Armenia: Armenia to take over security of its borders with Türkiye and Iran from Russian border guards (Anadolu, TASS, 03.12); Pashinyan addressed the Russian base at Gyumri; EAEU suspension discussion expected in December; treaty with Azerbaijan initialled, unsigned (presence move candidate — Russian presence on an allied tile).
2. Serbia: Student List won the 25.10 snap parliamentary election, no government yet, presidential election 27.12 (regime move only if alignment reverses).
3. Ukraine and Russia: changes of territorial control and confirmed strikes (Crimean bridge road span down since 17.11; Ukrainian strikes on Russian vessels abroad, incl. Libya); arms deliveries (Norway air-defence agreements 24.11; PURL contributions at the NATO–Ukraine Council 02.12, US$530m per Ukraine's foreign minister).
4. EU and UK sanctions in force: 22nd EU package (status unclear), UK listing of the Rassvet satellite network (02.12); EU 2027 loan to Ukraine blocked 26.11 (CZ, HU, SK).
5. Estonia's road border crossings with Russia closed from 01.12.2026 for six months (edition 04) — a trade measure toward Russia.
6. Greenland: US–Denmark–Greenland defence agreement — entry into force pending a Danish note (Folketing 109–0 on 19.11).
7. Moldova, Georgia, Belarus, Azerbaijan, Kazakhstan and the other Central Asian tiles: decisive moves only, unless BB finds them contested.

**G2 — Middle East, North Africa, Afghanistan and Pakistan (23 tiles).**
1. Makkah Defence Alliance: Türkiye completed ratification (Dawn, Al-Monitor, 27.11); Pakistani troops deployed to Saudi Arabia (28–29.11); Saudi–Qatar defence co-operation agreement signed (The National, Middle East Eye, 01–02.12) — treaty and presence moves; flagged ⚠<3 lang, so reach Saudi and Pakistani official sources (SA official is a silent cell).
2. Gulf war: US blockade of Iranian ports in force; Iranian drone attacks on Kuwait and Bahrain (17–26.11); Houthi strikes on Riyadh and the Jazan refinery; Pakistan's threatened response (03.12).
3. Iran's economic ties: Iran–EAEU free trade agreement (Tehran Times, 25.11: 87% of tariffs removed — check whether in force); Iran–Pakistan FTA talks (signal).
4. Israel: government change (inside the US camp; record only as a regime move if alignment would change — it would not).
5. Syria, Libya, Iraq, Lebanon, Yemen (split tiles): presence of Russian, Turkish, Iranian and US forces; Benghazi strike on a Russian vessel.

**G3 — Sub-Saharan Africa (48 tiles).**
1. Mali: a new Turkish private military company supporting the junta (Le Monde, 20.11); Africa Corps operations and losses (RFI, Jeune Afrique, 22–27.11); JNIM blockade of Tonka — contractor presence moves on a contested tile.
2. Niger (junta's hold on Niamey), Burkina Faso, Chad, Sudan, Ethiopia–Eritrea clashes (ACLED, 28.11), Somalia (foreign troop withdrawals, BBC 26.11), Madagascar (post-coup authorities).
3. Elections: The Gambia 05.12, Guinea-Bissau 06.12 (unconfirmed), South Sudan 22.12 — regime moves only if they reverse alignment.
4. Concessions and finance (ports, mines, debt) with China, Russia, the Gulf states and Türkiye — the finance channel has no data source yet (methodology §14), so finance moves are the main economic evidence for this group.

**G4 — East and South Asia, Pacific (37 tiles).**
1. China–ASEAN free trade agreement upgrade took effect (Euronews, 02.12) — trade-bloc move for ten tiles; China–ROK FTA phase-two talks concluded 19.11 (signal until signed).
2. North Korea: Kim Jong Un's state visit to China ended 03.12 (Euronews, TASS, NK News) — look for signed agreements (signal otherwise).
3. US chip and export controls in force: BIS remote-access rule (19.11), 7 Entity List additions (23.11); MOFCOM UAV controls in force 18.11 (No. 49), No. 59 suspension extended (28.11) — trade measures; US chip licence requirement for Indonesia (edition 04).
4. Taiwan, Philippines, Japan, South Korea, Indonesia (EU CEPA signed — edition 04; VP vote), Myanmar (split), India (US trade deal under s.301 threat — signal until signed), Pakistan's ties are in G2.

**G5 — Americas (35 tiles).**
1. Venezuela: US–Venezuela military cooperation agreement (18.11; Reuters via Defence24 in edition 04) — security move candidate; opposition leader González returning from exile (TalCual, Euronews, 03.12) — regime watch.
2. Colombia: halted its BRICS and NDB bid (26.11) — signal unless a formal act; drone attack on a Colombian military base (01.12).
3. Brazil: WTO panel requested on US duties (24.11); USTR proposal to raise the s.301 action (30.11) — trade measures only when in force.
4. Haiti (election postponed), Cuba, Bolivia, Panama (canal concessions), Mexico (US tariffs).

**Cross-cutting.** US s.301 overcapacity tariffs were proposed on 25.11 (China, EU, Japan, Korea, India) — signal until in force. The US–Russia–China Shenzhen Declaration of 19.11 is a signal. G20 Miami (14–15.12) and the European Council (17–18.12) fall after the state date.

**Coverage gaps to fill by web search:** China, the US, the EU and Japan are under-covered in the harvest; Saudi and Japanese official sources are silent cells.

## 7. Registry integrity

- `python3 tools/registry_guard.py edition-04`: **OK** — the working tree is append-only against the tag (headers unchanged; `world_board/moves.csv` and `board.csv` are covered by the guard from framework 3.0.0).
- `questions.csv`: 186 rows, IDs unique (no duplicate in the ID column); 100 ACTIVE, 86 RESOLVED.
- `forecasts.csv` (1,830 rows), `resolutions.csv` (116), `question_meta.csv` (100): no question ID that is missing from `questions.csv`; no duplicate (question, edition, run) key in `forecasts.csv`.
- Headers match the templates: `forecasts`, `benchmarks`, `resolutions`, `question_meta`, `relations` (checked by eye and by the guard).
- `world_board/moves.csv`: header only; `world_board/board.csv`: not yet created (stage BU writes the first snapshot).
- Checks were run with shell tools (`cut`, `sort`, `uniq`, `comm`); inline Python was refused by the permission settings and not worked around.
- **No problems found.** Nothing repaired.

## 8. Searches, incidents and gaps of this stage

- Web: 14 WebSearch calls (resolution leads 3, calendar 10, priorities 1) and 2 WebFetch calls (federalreserve.gov FOMC calendar; ecb.europa.eu meeting calendar). Harvest corpus: about 20 title searches (`tools.harvester search`) for leads 16.11–03.12.
- Incidents: (1) a Gambia election search summary relayed a prediction-market figure quoted in a news article — not used, not recorded; (2) an elections-calendar search listed a site with an election "prediction" calendar — not opened. No forbidden domain was visited. No instructions were found in the content viewed.
- Gaps: NBP 2027 MPC schedule; Guinea-Bissau 06.12 vote; South Sudan 22.12 (no late-2026 confirmation); Haiti postponement not checked on the CEP site; the status of the EU 22nd package; `COMTRADE_API_KEY` presence (not checked by design).
