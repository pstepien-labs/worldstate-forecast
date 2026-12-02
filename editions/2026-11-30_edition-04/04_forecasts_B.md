# Stage 04 — Lens B "Outside view" (edition 04, state date 30.11.2026)

Lens B, methodology v1.1 (§5), first v1.1 edition. Run: AUTO mode, model claude-opus-5-5. Session: provenance start 01.12.2026 22:06 (no output written then); resumed 02.12.2026 02:07 (`stage-resume 04 --arg B`).
INFO_CUTOFF: 01.12.2026 16:15 (first line of `03_analysis.md`). Forecast date in the registry rows: 2026-12-01. Days left are counted from 01.12.2026.

Inputs read: `CLAUDE.md`, `methodology/methodology_v1.1.md` §4–§5, `03_analysis.md`, `02_facts/G1–G4.md` (selected records by ID), `registry/questions.csv` (ACTIVE), `registry/question_meta.csv`, `registry/relations.csv`, lens B's own earlier rows (`pipeline.py lens-rows B`). No other lens's file, no stage 05/06 file, no benchmark, no forecasting service.

Method per question (lens B): (1) reference class and base rate named explicitly; (2) persistence of the status quo and time left, at a constant rate p ≈ 1 − (1 − r)^t; for price thresholds a random-walk band from the series' own recent volatility; (3) a cautious adjustment for the case at the end. For each question the lines are: **RC** reference class and base rate · **Y** two strongest reasons for YES · **N** two strongest reasons for NO · **Now** what we would already see if YES were coming · **Min** the smallest event that resolves YES · **Band** (thresholds) or **Stmt** (statement-borne forecasts) where they apply · then p, the change against lens B's previous forecast, and confidence.

Known bias carried from editions 01–02 (events that happened were forecast too low): checked in each batch — where the base rate and the time left point to YES, p is not pulled toward the status quo.

## Additional facts

| ID | date | actor | action | target | vector | region | status | publisher | URL | rating | persp. | PIR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B-01 | 06.11.2026 | Israel (Gadi Eisenkot; President Herzog) | Eisenkot secured the recommendation of 67 of 120 MKs before receiving the mandate; the core bloc has 48 seats and reaches a majority only with the 19 Arab-party MKs voting for it from outside | Knesset | DOM | Israel | DECL | Algemeiner 06.11.2026 | https://algemeiner.com/2026/11/06/herzog-task-would-be-pm-forming-govt-sunday-eisenkot-secures-backing-67-mks | B/2 | W (US outlet); A — Israeli statements relayed; T — none read | PIR-5, PIR-7 |
| B-02 | 10–12.11.2026 | Reuters poll (71 economists) | All 71 economists expected the ECB to raise the deposit rate to 2.75% in December; 46 of 71 saw it as the peak | ECB | FIN | euro area | DECL (survey) | FXStreet 12.11.2026 (Reuters poll) | https://www.fxstreet.com/news/economists-agree-ecb-will-hike-rates-to-275-in-december-reuters-poll-shows-202611121202 | B/2 | W | PIR-6 |
| B-03 | 06–10.11.2026 | Reuters poll (101 economists) | All 101 economists expected a 25 bp FOMC hike on 09.12.2026 (to 4.00–4.25%); 56 of 101 saw it as the last of the cycle | Federal Reserve | FIN | USA | DECL (survey) | FXStreet 10.11.2026 (Reuters poll) | https://www.fxstreet.com/news/25-basis-points-is-the-unanimous-call-for-december-fed-hike-reuters-poll-202611101326 | B/2 | W | PIR-6 |
| B-04 | 12.10.2026 (note of 30.10.2026) | EU Council | The listings package adopted on 12.10.2026 (1,569 persons and entities) is not named the 22nd package; the note says the Commission is "working hard to put together a 22nd package" — so no 22nd package was adopted before the 23.11 proposal (G3-009) | Russia | FIN | EU–Russia | DONE | McCann FitzGerald 30.10.2026 | https://www.mccannfitzgerald.com/knowledge/disputes/eu-russia-sanctions-update-22nd-round-of-eu-sanctions | B/2 (law-firm summary of the Council act) | W | PIR-1 |
| B-05 | 17.11.2026 | Serbia (National Assembly) | New Assembly constituted 17.11 (Speaker Čupić, 140 votes, also acting president); the 90-day deadline for electing a government runs to about 15.02.2027; the Student List had named no PM candidate (names mentioned: Dejan Šoškić, Ilija Srdanović); a government needs 126 votes | Serbian government | DOM | Serbia | DONE (constitution) / DECL | B92 (EN); Al Jazeera 17.11.2026 | https://www.b92.net/english/politics/285966/these-are-the-potential-candidates-for-the-position-of-prime-minister-of-serbia/vest ; https://www.aljazeera.com/news/2026/11/17/election-winning-student-movement-enters-serbias-new-parliament | B/2 | A (B92), T (Al Jazeera) | PIR-7 |
| B-06 | FY2027 cycle (read 02.12.2026) | US Senate Armed Services Committee | SASC FY2027 NDAA executive summary: prohibits reductions of US force posture in Europe without a NATO impact assessment at least 120 days before cuts; House FY2027 bill carries a 76,000 floor (Fox News, V 2026). Negative check: no FY2027 NDAA conference text or enactment found in a web search on 02.12.2026 | US forces in Europe | DOM/MIL | USA | DECL (bill texts) | SASC; Fox News | https://www.armed-services.senate.gov/imo/media/doc/fy2027_ndaa_exsum.pdf ; https://www.foxnews.com/politics/congress-moves-block-pentagon-from-cutting-us-troops-europe-south-korea | A/2 (committee document) | W (US), A (US as actor) | PIR-2 |
| B-07 | date not shown in the snippet (after 03.10.2026 by content) | Poland (Finance Minister Domański) | The government is weighing whether the CPN package applies at the start of 2027; decision "in the coming weeks"; cost about 1.6 bn PLN a month | Polish fuel prices | ENE/ECO | Poland | DECL | Super Biznes (se.pl) | https://superbiz.se.pl/wiadomosci/cpn-zostanie-przedluzony-na-2027-rok-domanski-ujawnia-kiedy-zapadnie-decyzja-aa-RBQK-zaCp-j56p.html | C/3 (date not verified) | A | PIR-3, PIR-6 |

Negative checks (web search, 02.12.2026; nothing found dated on or before INFO_CUTOFF): a date for a further US–UA–RU trilateral round (nearest results were December 2025 items, e.g. https://kyivindependent.com/ukraines-top-negotiator-to-again-meet-trumps-envoys-after-moscow-talks); an analysts' consensus for the Bank of Russia meeting of 18.12.2026 (nearest: https://iz.ru/en/node/2006563, late 2025); an Armenia–Azerbaijan treaty signing or a signing date (nearest: https://www.whitehouse.gov/articles/2025/08/president-trump-brokers-another-historic-peace-deal, 08.2025); a December 2026 funding deal after the 11.12 CR (nearest: https://www.deseret.com/politics/2026/08/03/senate-releases-continuing-resolution-text); an Eisenkot confidence-vote date (nearest: B-01).

## Batch 1 — ARMS_CONTROL, BAB_EL_MANDAB, BALTIC_INFRA, CAUCASUS, CN_RARE_EARTHS, CN_SECONDARY_SANCTIONS, DEFENCE_SPENDING (11 questions)

**Q-0151** nuclear explosive test 02.12.2026–31.12.2027 (395 days; tail).
- RC: declared nuclear explosive tests since 1998 — only North Korea (6 tests 2006–2017), none in the last 9 years; Laplace on years since 2018: (0+1)/(9+2) ≈ 0.09 a year.
- Y: US order (2025) to prepare testing "on an equal basis" and Russian readiness statements; Kim's call (26.11) for wider tactical-nuclear deployment and Yongbyon expansion (G1-036).
- N: no test in 9 years by anyone; the Shenzhen declaration pledges nuclear risk reduction (G1-039).
- Now: test-site preparation reports (Punggye-ri, Novaya Zemlya, Nevada) — none in the record.
- Min: one declared test by any state, however small, or a CTBTO attribution.
- p = **0.07** (new). Confidence low. One line: the 9-year zero streak sets the floor; the base rate is cut slightly for the newly opened risk channel.

**Q-0152** date or venue for a Shenzhen nuclear-risk delegation meeting announced 02.12.2026–28.02.2027 (89 days; signpost of Q-0151).
- RC: follow-through of summit-pledged working groups — US–Russia strategic stability dialogue (Geneva 06.2021 → first meeting 28.07.2021, 6 weeks); US–China military talks after Woodside (11.2023 → resumed within about 2 months); US–China AI dialogue (11.2023 → 05.2024, 6 months). About half within 3 months.
- Y: three leaders signed a text naming the channel; the criterion needs only a date or a venue from any one of the three governments.
- N: China has never joined trilateral arms-control talks; no date by INFO_CUTOFF (12 days after the summit).
- Now: a sherpa-level announcement or a named lead negotiator — none.
- Min: one MFA statement naming a city for a bilateral expert meeting.
- Signpost: YES lowers the nuclear-test risk of Q-0151 only marginally; NO leaves it unchanged.
- p = **0.35** (new). Confidence low.

**Q-0068** US strike on Houthi targets in Yemen, to 31.12.2026 (30 days).
- RC: no US strike since II 2026 (about 9 months) despite Houthi–Saudi war and Saudi requests; hazard about 0.03–0.05 a month.
- Y: Houthi strikes on Saudi refineries and Yemeni forces on Saudi soil (LT-12); CENTCOM chief's visits and air-defence advisers (G1-018).
- N: Trump refused strikes when asked; US forces are committed to Iran.
- Now: a US warning to the Houthis or carrier movement to the Red Sea — none.
- Min: one CENTCOM-confirmed strike on a Houthi site.
- p = **0.05** (previous 0.07; down for less time left and no new signal). Confidence medium.

**Q-0040** Baltic subsea cable/pipeline damage with external-action proceedings, to 31.03.2027 (120 days).
- RC: December–March windows of the last three winters: 2023/24 no qualifying case in that window (Balticconnector was 10.2023), 2024/25 yes (Eagle S 25.12.2024, Vezhen 01.2025), 2025/26 yes (Fitburg, 31.12.2025): 2 of 3, Laplace 0.6.
- Y: the high season (winter storms, anchors) is inside the window; Baltic war risk now direct (Gulf of Finland ship strike, Estonia's border closure; G1-022, LT-01).
- N: NATO Baltic Sentry patrols since 2025; no case recorded in autumn 2026.
- Now: not applicable (sudden events).
- Min: one prosecutor opening an investigation into a damaged cable with a suspected anchor drag.
- p = **0.62** (previous 0.72 for a longer window; down for 69 fewer days). Confidence medium.

**Q-0072** Armenia–Azerbaijan peace treaty signed, to 30.06.2027 (211 days).
- RC: initialled treaties that wait on a constitutional change in one party: signature typically follows the referendum; Armenia's draft constitution appeared only on 23.11 (G4-036) and a referendum has no date.
- Y: US pressure and TRIPP momentum; Aliyev met Trump in Washington on 01.12 (LT-08 context).
- N: Baku conditions signature on the Armenian constitution; no signing date found (negative check above).
- Now: a referendum date or a signing summit — none.
- Min: both foreign ministers signing the text.
- p = **0.10** (previous 0.12; down for 69 fewer days). Confidence medium.

**Q-0119** MOFCOM continues the rare-earth suspension beyond 10.01.2027 (or repeals), to 10.01.2027 (40 days).
- RC: continuations of China's truce suspensions: rare earths 11.2025 and 09.11.2026 (No. 58), Ga/Ge/Sb 11.2025 and 23.11.2026 (No. 59) — 4 of 4 published before expiry; Laplace 5/6 ≈ 0.83.
- Y: unbroken record; Ga/Ge/Sb already extended to 27.01 (G2-024).
- N: s.301 final action "as early as January" with 20–40% on China (G3-001); MOFCOM's conditional countermeasure threat (G2-030).
- Now: China extended the other suspension on 23.11 — consistent with YES.
- Min: one MOFCOM announcement extending the suspension by any period.
- p = **0.75** (previous 0.75; unchanged — record improved, frictions grew). Confidence medium.

**Q-0120** MOFCOM new critical-mineral item control or early end of a suspension, to 31.12.2026 (30 days).
- RC: new Chinese mineral item controls about 3 a year in 2023–2025, none in 13 months of truce; blended about 0.05 a month.
- Y: unanswered US remote-access rule and Huawei verdict; China added UAV and robot controls in November (G2-025, G2-026), showing the instrument is in use.
- N: truce suspensions just extended; no mineral control since 10.2025.
- Now: MOFCOM drafts or consultations on new mineral items — none.
- Min: one announcement adding one listed mineral-related item.
- p = **0.05** (previous 0.07; less time). Confidence medium.

**Q-0180** MOFCOM suspends paragraph 2 of No. 46 beyond 27.01.2027, to 27.01.2027 (57 days; signpost of Q-0179).
- RC: as Q-0119 — 4 of 4 continuations; Laplace 0.83.
- Y: two consecutive Ga/Ge/Sb suspensions; China uses short clocks rather than lapses.
- N: the date falls after the s.301 final-action window, where a 40% rate would invite retaliation.
- Now: as Q-0119.
- Min: one announcement extending the suspension by any period.
- Signpost: YES keeps the summit track alive and raises Q-0179 a little; NO would lower it.
- p = **0.70** (new). Confidence medium.

**Q-0018** OFAC SDN listing of a mainland-PRC bank tied to Iran or Russia, to 31.03.2027 (120 days).
- RC: SDN listings of mainland-PRC licensed banks are isolated events over a decade (about 1 in 10 years); about 0.01 a month.
- Y: "Operation Economic Outcast" against Iran's shadow banking (30 designations 23.11; G3-012); blockade economics favour financial chokepoints.
- N: the 23.11 action listed UAE, Iran, Türkiye and Hong Kong entities, no mainland bank; the truce with Beijing.
- Now: a mainland bank named in an OFAC advisory — none.
- Min: one small PRC-registered bank designated under an Iran authority.
- p = **0.05** (previous 0.05; unchanged). Confidence medium.

**Q-0161 / Q-0162** SIPRI Russia military burden 2026 above 7.0% / above 8.0% of GDP (LEVEL ladder; publication about 04.2027).
- RC: SIPRI series for Russia: about 4.1% (2022), 5.9% (2023), 7.1% (2024), 7.5% (2025; G1-037) — rises decelerating (+1.8, +1.2, +0.4 pp).
- Band: central estimate 7.1% (2026 federal defence allocation flat to lower in nominal roubles while nominal GDP grows about 7–9%; execution overshoot in past years offsets part); typical error of a one-year-ahead estimate of this series about ±0.5 pp. P(> 7.0) ≈ 0.58, P(> 8.0) ≈ 0.04.
- Y: war intensity in 2026 did not fall; SIPRI's Russia estimate includes items outside "national defence".
- N: the trend is flattening; the budget law path (G3-019) cuts defence's share; higher oil-driven nominal GDP lowers the ratio.
- Now: 2026 budget execution data showing defence overshoot — not read (gap).
- Min: a first SIPRI value of 7.1% (Q-0161) / 8.1% (Q-0162).
- p = **0.55** (Q-0161, new) and **0.06** (Q-0162, new); monotone. Confidence low.

| ID | p | conf. | change vs own previous | rationale (short) | key indicator |
|---|---|---|---|---|---|
| Q-0151 | 0.07 | low | new | No declared test in 9 years; Laplace about 0.09 a year, cut slightly for the Shenzhen risk pledge | test-site activity reports |
| Q-0152 | 0.35 | low | new | Summit-pledged working groups got a date within 3 months about half the time; China's trilateral record cuts it | MFA or State Department announcement |
| Q-0068 | 0.05 | medium | −0.02 (less time) | No US strike on the Houthis in about 9 months; about 0.04 a month | CENTCOM releases |
| Q-0040 | 0.62 | medium | −0.10 (shorter window) | 2 of the last 3 Dec–Mar windows had a qualifying case; Laplace 0.6 | Baltic prosecutors' statements |
| Q-0072 | 0.10 | medium | −0.02 (less time) | Signature waits on an Armenian referendum without a date | referendum date |
| Q-0119 | 0.75 | medium | 0 | 4 of 4 continuations before expiry; down for the s.301 January window | MOFCOM announcement list |
| Q-0120 | 0.05 | medium | −0.02 (less time) | No mineral item control in 13 months of truce | MOFCOM announcement list |
| Q-0180 | 0.70 | medium | new | Same record as Q-0119; expiry later, after the s.301 window | MOFCOM announcement list |
| Q-0018 | 0.05 | medium | 0 | Mainland-bank SDN listings about 1 per decade | OFAC recent actions |
| Q-0161 | 0.55 | low | new | Central estimate 7.1% ± 0.5 pp | 2026 budget execution |
| Q-0162 | 0.06 | low | new | Same band; 8% needs a reversal of the flattening | 2026 budget execution |

Batch 1 log: minutes not timed separately (see run log); 1 search (Armenia–Azerbaijan signing), 0 fetches.

## Batch 2 — EASTERN_FLANK, EU_ENERGY, FOOD, GREENLAND (13 questions)

**Q-0002** death on NATO territory from a Russian drone or missile, to 31.12.2026 (30 days).
- RC: no such death in about 51 months of full-scale war (Przewodów 2022 was a Ukrainian missile); Laplace about 0.02 a month.
- Y: three Kh-101s fell in Poland on 20.11 and another drone on 23/24.11 (G1-019, G1-020); ships hit in Romanian waters earlier in autumn.
- N: zero deaths despite dozens of incursions; YES also needs the government's attribution to Russia.
- Now: incursions are visible and frequent — consistent with a raised hazard, not with a death.
- Min: one person killed by debris of a Russian drone shot down over a NATO state, attributed by its government.
- p = **0.04** (previous 0.09 for 1.45 months; now 1 month at a doubled base hazard). Confidence medium.

**Q-0027** Article 4 request, window to 31.12.2026 (30 days left).
- RC: Article 4 episodes since 2014: 2014, 2015, 2020, 2022, 2025 (two requests, one episode) — about 0.4 episodes a year, 0.035 a month.
- Y: physical spill-over into Poland in November; airports closed 01.12 (LT-03).
- N: the November missiles in Poland produced no request; Rutte: no consensus on shooting down missiles (LT-04).
- Now: Polish officials raising Article 4 publicly — none in the record.
- Min: one state's formal request, confirmed by NATO or that state.
- p = **0.05** (previous 0.06). Confidence medium.

**Q-0155** North Atlantic Council invokes Article 5, 02.12.2026–31.12.2027 (395 days; tail).
- RC: one invocation in 77 years (2001); Laplace (1+1)/(77+2) ≈ 0.025 a year.
- Y: Russian missiles landing in Poland; Baltic war risk.
- N: invocation needs consensus of 32; allies avoided it even after Kh-101s in Poland.
- Now: Article 4 consultations as a step before — none.
- Min: a Council decision invoking Article 5 after any attack.
- p = **0.03** (new). Confidence medium. Reference class stated; not rounded to the floor.

**Q-0156** Article 4 request 02.12.2026–28.02.2027 (89 days; signpost of Q-0155).
- RC: long-run 0.035 a month; last 15 months one episode (2025) — blended about 0.04 a month → 1 − 0.96^2.9 ≈ 0.11.
- Y/N/Now/Min as Q-0027.
- Signpost: YES would raise Q-0155 modestly (an Article 4 step precedes any Article 5 case); NO keeps it at the base rate.
- p = **0.12** (new). Confidence medium.

**Q-0165** Polish government confirms a Russian missile or drone in Polish airspace, 02.12.2026–28.02.2027 (89 days; trigger of Q-0166).
- RC: officially confirmed incursions into Poland: about 4–6 a year in 2023–2026; three in the last ten weeks (23.09, 20.11, 23/24.11); rate about 0.4 a month → 1 − e^(−1.2) ≈ 0.70.
- Y: Russian mass strikes on western Ukraine continue through winter (LT-02); airports closed during the 01.12 strike.
- N: 01.12 brought no violation; strike routes can avoid the border.
- Now: repeated Polish scrambles — consistent with YES.
- Min: one drone confirmed by the Operational Command as having crossed into Poland.
- p = **0.68** (new). Confidence medium.

**Q-0166** CONDITIONAL — given an incursion (Q-0165), Poland requests Article 4 within 7 days.
- RC: Poland's responses to confirmed Russian incursions since 2022 (about 10 cases): Article 4 once (09.2025, 19 drones); Laplace (1+1)/(10+2) ≈ 0.17.
- Y: a mass incursion like 09.2025 would repeat the 2025 response.
- N: the first incursion of a window is usually small (one drone or one missile); the November missiles produced no request.
- Now: not applicable (conditional).
- Min: one formal Polish request within 7 days of the first incursion.
- p = **0.10** (new; probability given the trigger). Confidence medium.

**Q-0186** death on NATO territory from a Russian drone or missile, 02.12.2026–28.02.2027 (89 days; signpost of Q-0155).
- RC: as Q-0002 at about 0.035–0.04 a month → about 0.10 for 2.9 months.
- Signpost: a death would sharply raise Q-0155 (it is the most plausible path to an Article 5 case); NO keeps it at the base rate.
- p = **0.10** (new). Confidence medium.

**Q-0010** EU gas storage below 55.0% on gas day 01.01.2027 (31 days).
- Band: 65.06% on 29.11 (G2-007); YES needs a fall of more than 10.06 pp in 33 gas days (0.31 pp a day). December drawdowns in the EU in 2021–2025 were all about 11–14 pp in 31 days (0.35–0.45 pp a day); the current pace is 0.45–0.6 pp a day. Central estimate for 01.01: about 51–53%, error about ±3 pp → P(< 55.0) ≈ 0.85.
- Y: drawdown accelerated after 22.11; the Qatari LNG outage limits imports (G2-011).
- N: a mild late December can cut the pace to about 0.3 pp a day; high prices curb demand.
- Now: the pace needed is below the pace observed — yes, visible.
- Min: a reading of 54.9% on 01.01.
- p = **0.85** (previous 0.40; the gap fell from 15.6 pp in 48 days to 10.1 pp in 33 days and the observed pace exceeds the needed one). Confidence medium.

**Q-0117** TTF front-month close above 100.00 EUR/MWh on any day to 31.12.2026 (about 21 sessions left; no close above 92 since 18.11).
- Band: last 85.32 (30.11; G2-008); ln(100/85.32) = 0.159; realised daily moves in the window about 3% (annualised about 50%) → 21-session σ ≈ 14%; touch probability 2·(1 − Φ(1.13)) ≈ 0.26; daily-close sampling trims it to about 0.23.
- Y: cold-weather upside skew with storage 15 pp below normal; Hormuz.
- N: November traded 81–92; IEA expects no shortages (G2-012).
- Now: closes above 95 — none since 30.10.
- Min: one close at 100.01.
- p = **0.25** (previous 0.33; fewer sessions, lower level). Confidence low.

**Q-0128** FFPI November first value below 133.9 (release 04.12; 6 days).
- RC: monthly FFPI direction about 50/50 with positive autocorrelation (same sign as the previous month about 60%); October −1.2%.
- Y: crude −18% in November weighs on vegetable oils and sugar; October fell.
- N: harvest-season grain prices can firm; meat index at highs in 2026.
- Now: not visible before release.
- Min: 133.8.
- p = **0.60** (previous 0.57). Confidence low.

**Q-0163 / Q-0164** FFPI February 2027 above 130.0 / above 140.0 (LEVEL ladder).
- Band: central estimate about 132.5 (October 133.9, slight drift down with energy); a 4-month error of this series about ±5% (≈ 7 points). P(> 130) ≈ 0.64, P(> 140) ≈ 0.14.
- Y: energy and fertiliser costs stay high with Hormuz closed; hunger hotspots (G2-020) signal supply stress.
- N: crude down 18% in November; seasonally weak Southern Hemisphere harvest prices in February.
- Min: 130.1 / 140.1.
- p = **0.62** (Q-0163, new) and **0.14** (Q-0164, new); monotone. Confidence low.

**Q-0111** US–Denmark–Greenland defence agreement enters into force, to 30.06.2027 (211 days).
- RC: defence agreements approved by all required parliaments enter into force by note usually within 1–3 months; both Greenland (03.11) and the Folketing (19.11, 109–0) approved; no US Senate vote needed (G4-045).
- Y: only a Danish diplomatic note remains.
- N: "we got Greenland" remarks and the Danish rebuttal (27–28.11) could delay the note as a signal.
- Now: a Danish statement on the timing of the note — none in the record.
- Min: one official statement that the agreement has entered into force.
- p = **0.85** (previous 0.65; the Folketing vote passed). Confidence medium.

| ID | p | conf. | change vs own previous | rationale (short) | key indicator |
|---|---|---|---|---|---|
| Q-0002 | 0.04 | medium | −0.05 (less time) | No attributed death in 51 months; hazard doubled for spill-over, 1 month left | Polish/Romanian government statements |
| Q-0027 | 0.05 | medium | −0.01 | About 0.035 Article 4 episodes a month; November missiles brought none | NATO/Polish statements |
| Q-0155 | 0.03 | medium | new | One invocation in 77 years | Article 4 step first |
| Q-0156 | 0.12 | medium | new | Blended 0.04 a month over 2.9 months | Polish/Baltic requests |
| Q-0165 | 0.68 | medium | new | About 0.4 confirmed incursions a month recently | Operational Command posts |
| Q-0166 | 0.10 | medium | new | Article 4 after about 1 in 10 incursions, first ones small | Polish government |
| Q-0186 | 0.10 | medium | new | As Q-0002 over 2.9 months | government statements |
| Q-0010 | 0.85 | medium | +0.45 (gap smaller, pace faster) | Needed 0.31 pp/day vs 0.35–0.45 in past Decembers and 0.45–0.6 now | AGSI+ EU daily fill |
| Q-0117 | 0.25 | low | −0.08 | Touch probability about 0.23–0.26 from 85.32 | TTF daily closes |
| Q-0128 | 0.60 | low | +0.03 | Direction persistence plus the oil fall | FAO release 04.12 |
| Q-0163 | 0.62 | low | new | Central 132.5 ± 7 | FFPI monthly |
| Q-0164 | 0.14 | low | new | Same band | FFPI monthly |
| Q-0111 | 0.85 | medium | +0.20 (Folketing approved) | Only the Danish note remains | Danish MFA |

Batch 2 log: minutes not timed separately (see run log); 0 searches.

## Batch 3 — HORMUZ, IL_GOVERNMENT, IRAN_LEADERSHIP, IRAN_WAR, KOREA (11 questions)

**Q-0028** US–Iran agreement including the opening of Hormuz, to 31.12.2026 (30 days).
- RC: mediated agreements in active wars without a running channel, within one month: well under 0.05.
- Y: Qatar and Pakistan mediate (G4-017, G2-036); Iran's "two-day plan" exists.
- N: Trump 01.12: "We're not looking for an agreement in any way, shape, or form" (LT-08); Iran refuses to move enriched uranium (G2-036).
- Now: a meeting or a draft text — none.
- Min: both governments confirming a memorandum that includes reopening.
- Stmt: Trump's refusal is a negotiating stance; such stances often reverse, but the reversal plus signature inside 30 days is the rare part.
- p = **0.02** (previous 0.05). Confidence medium.

**Q-0036** PortWatch Hormuz 7-day mean above 40 on any day to 31.12.2026.
- Band: 7-day mean 2.7 (16–22.11; G1-001); maximum daily count since July 8; reaching 40 needs a full AIS-visible reopening within weeks.
- p = **0.02** (previous 0.03). Confidence high.

**Q-0038** US lifts or suspends the blockade of Iranian ports, to 31.12.2026 (30 days).
- RC: naval blockades are rarely lifted without an agreement; here no agreement is sought.
- Y: Gulf hosts and Qatar press for de-escalation; Iran's LT-07 threats.
- N: blockade widened 18.11 (G1-008); LT-08.
- Min: a CENTCOM announcement of a temporary suspension.
- p = **0.03** (previous 0.05). Confidence medium.

**Q-0124** PortWatch daily Hormuz transits ≥ 10 on any day 18–30.11.2026 (past deadline, data pending).
- Band: known days 18–22.11 at 3, 3, 4, 4, 1 (G1-001); no day ≥ 10 in about 100 days (max 8); 8 days unknown, mine claims and tanker hits continued (LT-06, G1-002).
- p = **0.03** (previous 0.07). Confidence high.

**Q-0141** US and Iranian representatives meet in one room, to 31.12.2026 (30 days left).
- RC: same-room meetings about every 2–3 months while a channel existed (about 0.35 a month); with no channel and a declared refusal, about a quarter of that.
- Y: Qatari PM met Rubio and Vance to revive talks (G4-017).
- N: LT-08; Araghchi: "no significant new development" (G2-036).
- Now: an announced venue — none.
- Min: one mediator-hosted session with both delegations present.
- Stmt: the US refusal is a negotiating stance (holds over a month more often than not).
- p = **0.06** (previous 0.12). Confidence low.

**Q-0146** Knesset approves a new government, to 20.12.2026 (19 days).
- RC: Israeli designated PMs who completed coalition agreements with a majority behind them were sworn in within about 2 weeks in almost all cases (2021: agreements 02.06, vote 13.06); Rabin 1992 governed with Arab parties' outside support (precedent for the 48 + 19 arithmetic).
- Y: agreements with all Change-bloc parties signed 01.12 (LT-09); 67 MKs recommended Eisenkot (B-01).
- N: the bloc alone has 48; the vote depends on 19 Arab-party MKs voting yes from outside, which some partners have resisted before; no vote date set by the cutoff.
- Now: a notification to the Knesset of a formed government — not yet, but agreements are the step that precedes it.
- Min: a confidence vote passing by simple majority on any day to 20.12.
- p = **0.72** (previous 0.35; agreements reached, mandate extendable to 20.12). Confidence medium.

**Q-0032** new video or audio of Mojtaba Khamenei, to 31.12.2026 (30 days).
- RC: leaders absent from video for about 9 months rarely reappear on video in the following month (hazard falls with time).
- p = **0.03** (previous 0.05). Confidence medium.

**Q-0096** Araghchi ceases to be foreign minister, to 31.12.2026.
- RC: Iranian foreign-minister turnover about once in 4 years (about 0.02 a month); the 06.10 impeachment motion was not referred.
- p = **0.03** (previous 0.05). Confidence medium.

**Q-0140** US government confirms on record a US strike on Iranian land, carried out 18.11–31.12.2026 (30 days left).
- RC: confirmed US land strikes in November: 02.11, 06.11 and the 17.11 Qeshm strike — 3 in about 17 days, then none in 14 days (18.11–01.12). An episodic Poisson rate of about 1.5 a month with clustering, discounted for the pause: about 0.6 a month → 1 − e^(−0.6) ≈ 0.45.
- Y: Iranian attacks on host states continue (deaths in Kuwait 26.11); Iran's "military options" (LT-07).
- N: Trump (22.11): strikes "could resume after the New Year" (G4-017) — a declared timing that places them after the window; the 26.11 Kuwait deaths brought no US land strike.
- Now: a US land strike after 17.11 — none in 14 days.
- Min: one presidential remark confirming one strike on an Iranian island site.
- Stmt: the "after the New Year" remark is a declared own action with a date; such timing statements hold over a month in perhaps two cases in three.
- p = **0.40** (previous 0.55; two quiet weeks and the declared timing). Confidence low.

**Q-0169** CONDITIONAL — given a new Israeli government (Q-0146), Israel confirms a strike on Iranian territory within 60 days of the vote.
- RC: confirmed Israeli strikes on Iranian territory 2024–2026: 04.2024, 10.2024, 06.2025 and episodes in 2026 — about 0.15 a month → 60 days ≈ 0.26.
- Y: an Israeli official: Israel was "a step away" (LT-10); Trump tied Israeli restraint to the new government (G4-020).
- N: a new government relying on Arab-party votes, a US brake, and a 60-day window that starts with coalition set-up.
- Min: one IDF-confirmed strike on any Iranian site.
- p = **0.28** (new; given the trigger). Confidence low.

**Q-0184** ROK JCS or Japan MoD reports a DPRK ICBM launch, 02.12.2026–28.02.2027 (89 days; signpost of Q-0151).
- RC: DPRK ICBM launches: 2022 about 8, 2023 5, 2024 1 (31.10), 2025 none found; no launch in the 2026 record — recent rate about 0.4 a year → 0.10 for 2.9 months.
- Y: Kim's tactical-nuclear and enrichment push (G1-036).
- N: Kim's announced visit to China (G4-005) — Beijing discourages launches around such visits.
- Signpost: an ICBM launch raises Q-0151 slightly (test-readiness signal); NO leaves it unchanged.
- p = **0.10** (new). Confidence medium.

| ID | p | conf. | change vs own previous | rationale (short) | key indicator |
|---|---|---|---|---|---|
| Q-0028 | 0.02 | medium | −0.03 | No channel, declared refusal, one month | US–Iran meeting |
| Q-0036 | 0.02 | high | −0.01 | 7-day mean 2.7, needs 40 | PortWatch |
| Q-0038 | 0.03 | medium | −0.02 | Blockades rarely lifted without a deal | CENTCOM |
| Q-0124 | 0.03 | high | −0.04 | Max 4 in known days, no day ≥10 in about 100 days | PortWatch rows 23–30.11 |
| Q-0141 | 0.06 | low | −0.06 | Meetings about 0.35 a month with a channel, none now | Qatari mediation |
| Q-0146 | 0.72 | medium | +0.37 (agreements signed) | Completed agreements are usually followed by investiture within 2 weeks | Knesset vote date |
| Q-0032 | 0.03 | medium | −0.02 | 9 months without video | IRIB |
| Q-0096 | 0.03 | medium | −0.02 | FM turnover about 0.02 a month | Majlis presidium |
| Q-0140 | 0.40 | low | −0.15 (two quiet weeks, "after New Year") | Clustered November strikes, then a pause | presidential remarks |
| Q-0169 | 0.28 | low | new | Israeli strikes on Iran about 0.15 a month | IDF statements |
| Q-0184 | 0.10 | medium | new | About 0.4 ICBM launches a year recently | JCS reports |

Batch 3 log: minutes not timed separately (see run log); 1 search (Knesset vote date).

## Batch 4 — OIL_PRICE, PANAMA, PLN, PL_FINANCE, PL_FUELS (15 questions)

Common oil band: ICE Brent second month (now the front month after the January expiry) 90.73 on 30.11; window range 86.68–92.44; front January expired at about 95.7–96.2 (G2-001); Dated Brent (FRED) 91.80 on 24.11, 1–5 USD above the second month (G2-002). Realised volatility in November high (−18% in the month): daily σ about 2.8–3%. Supply-shock reference class: after the 1990 and 2022 spikes Brent returned to near pre-shock levels within 5–12 months of the peak.

**Q-0007** Brent front-month settlement above 120 on any day to 31.12.2026 (about 21 sessions).
- Band: ln(120/90.73) = 0.28; 21-session σ ≈ 13%; touch ≈ 2·(1 − Φ(2.15)) ≈ 0.03; jump risk (a renewed US/Israeli campaign, Saudi export hits) adds about 0.01.
- Min: one settlement at 120.01. p = **0.04** (previous 0.05). Confidence medium.

**Q-0008** Brent front-month settlement below 80 on any day to 31.12.2026.
- Band: ln(80/90.73) = −0.126; σ ≈ 13.5% → touch ≈ 2·(1 − Φ(0.93)) ≈ 0.35; settlement sampling ≈ 0.31.
- Y: November's −18% momentum; OPEC+ levels unchanged and Iraq pushing for more (G2-003, G2-004).
- N: attacks on tankers and Saudi sites set a floor (G1-003, G1-015); intraday low only 85.63 in the window.
- Min: one settlement at 79.99. p = **0.30** (previous 0.27; higher volatility, same distance). Confidence low.

**Q-0106** US ban or quota on distillate exports, to 31.12.2026.
- RC: no US refined-product export restriction since the 1970s; the October threat was withdrawn ("We're not going to be doing the export ban").
- p = **0.02** (previous 0.02). Confidence high.

**Q-0115** Brent front-month settlement below 70 on any day 08.10.2026–30.06.2027 (about 145 sessions left).
- Band: ln(70/90.73) = −0.259; 7-month σ ≈ 0.40·√0.58 ≈ 30% → touch ≈ 0.39; backwardation lowers later front months.
- Regime check: if Hormuz reopens by mid-2027 (reference: wars' chokepoint closures rarely exceed a year) prices fall toward the pre-war range; if not, they stay near 90.
- p = **0.37** (previous 0.35). Confidence low.

**Q-0126** FRED Brent spot for 30.11.2026 above 90.00 (value pending).
- Band: Dated Brent sat 1–5 USD above the second month through November (G2-002); second month 90.73 and front month about 95.7 on 30.11 (G2-001) → central estimate for the spot about 93, error about ±2 → P(> 90) ≈ 0.85.
- p = **0.85** (previous 0.55; the end-November futures level is now known). Confidence medium.

**Q-0170 / Q-0171 / Q-0172** FRED Brent spot on 31.03.2027 above 75 / 90 / 105 (LEVEL ladder).
- Band: central estimate about 88 (spot about 92–93 rolled down a backwardated curve); 4-month σ about 23% in logs. P(> 75) ≈ 0.75, P(> 90) ≈ 0.46, P(> 105) ≈ 0.22. Reopening of Hormuz (no agreement in sight) would shift mass below 75; renewed escalation above 105.
- Y: Hormuz closed, Gulf energy targets, Russian product losses.
- N: November's fall without reopening shows the market routes around Hormuz; OPEC+ spare capacity outside the Gulf.
- Min: 75.01 / 90.01 / 105.01 on 31.03.2027.
- p = **0.74 / 0.47 / 0.22** (new); monotone. Confidence low.

**Q-0125** ACP daily booking slots above 34 in force on any day to 31.12.2026.
- RC: ACP added about one slot a month in autumn (32 → 33 → 34 on 09.11); the dry season from late December makes steps cautious. Chance of another step within the 7 weeks after 09.11 about 0.4.
- p = **0.35** (previous 0.40). Confidence low.

**Q-0173 / Q-0174 / Q-0175** NBP EUR/PLN on 31.03.2027 above 4.40 / 4.50 / 4.60 (LEVEL ladder).
- Band: 4.4732 on 30.11 (G3-032); EUR/PLN annual volatility about 4.5–5.5% → 4-month σ ≈ 2.8% (≈ 0.125 PLN); mild mean reversion toward the 2025–2026 range puts the centre at about 4.45. P(> 4.40) ≈ 0.66, P(> 4.50) ≈ 0.35, P(> 4.60) ≈ 0.12.
- Y: dollar strength, domestic institutional conflict (G3-033), falling CPI allowing cuts.
- N: Poland's 200 bn PLN cash buffer and foreign bond inflows (G3-034); EUR/PLN rarely stays above 4.45 for long.
- p = **0.68 / 0.37 / 0.12** (new); monotone. Confidence low.

**Q-0070** Fitch or S&P downgrades Poland below A−, to 31.03.2027.
- RC: negative outlooks end in a downgrade in roughly 35–50% of cases within 12–24 months; Fitch's negative outlook dates from 09.2025, so its spring 2027 review is the decision point; about a third of such reviews downgrade.
- Y: deficit and debt path; the NBP–Tribunal conflict now in rating language.
- N: strong growth and financing buffer (G3-034); Fitch's review may fall after 31.03.
- p = **0.33** (previous 0.37; S&P's next review falls after the deadline). Confidence low.

**Q-0107** Commission letter of formal notice on Poland's reduced fuel VAT, to 31.12.2026.
- RC: infringement steps against temporary crisis cuts in energy taxation are rare; one December package left; the Commission sent only a warning letter.
- p = **0.06** (previous 0.08). Confidence medium.

**Q-0148** Polish maximum retail fuel price notice applying to any day in January 2027, by 31.01.2027.
- RC: Poland's 2026 CPN packages at their end dates: extended at least twice in May–June (B-07 search results), ended 01.07 when prices eased, re-introduced in August and October — about half of end dates led to an extension; European crisis caps in general are extended about half the time.
- Y: diesel still about 7.1–7.2 PLN/l (G2-013); a parliamentary election year in 2027; the decision is explicitly open (G2-014, B-07).
- N: pump prices at their lowest since February; cost about 1.6 bn PLN a month.
- Min: one notice setting a cap for 01.01.2027.
- p = **0.50** (previous 0.50). Confidence low.

| ID | p | conf. | change vs own previous | rationale (short) | key indicator |
|---|---|---|---|---|---|
| Q-0007 | 0.04 | medium | −0.01 | Touch about 0.03 plus jump risk | ICE Brent settlements |
| Q-0008 | 0.30 | low | +0.03 | Touch about 0.31 from 90.73 | ICE Brent settlements |
| Q-0106 | 0.02 | high | 0 | No US product export ban since the 1970s | Federal Register |
| Q-0115 | 0.37 | low | +0.02 | Touch about 0.39 over 7 months | ICE Brent settlements |
| Q-0126 | 0.85 | medium | +0.30 (30.11 futures known) | Spot 1–5 above second month 90.73 | FRED DCOILBRENTEU 30.11 |
| Q-0170 | 0.74 | low | new | Centre 88, σ 23% | FRED Brent |
| Q-0171 | 0.47 | low | new | Same band | FRED Brent |
| Q-0172 | 0.22 | low | new | Same band | FRED Brent |
| Q-0125 | 0.35 | low | −0.05 | One slot a month, dry season | ACP advisories |
| Q-0173 | 0.68 | low | new | Centre 4.45, σ 0.125 | NBP table A |
| Q-0174 | 0.37 | low | new | Same band | NBP table A |
| Q-0175 | 0.12 | low | new | Same band | NBP table A |
| Q-0070 | 0.33 | low | −0.04 | A third of negative-outlook reviews downgrade | Fitch review calendar |
| Q-0107 | 0.06 | medium | −0.02 | Rare for temporary crisis tax cuts | December infringement package |
| Q-0148 | 0.50 | low | 0 | About half of cap end dates extended | Energy Minister notices |

Batch 4 log: minutes not timed separately (see run log); 1 search (CPN extension).

## Batch 5 — RATES_ECB, RATES_FED, RATES_PL, RATES_RU, RS_GOVERNMENT, RU_MOBILIZATION, RU_SANCTIONS, SAHEL (10 questions)

**Q-0017** ECB deposit rate above 2.50% after a meeting to 31.12.2026 (17.12 meeting).
- RC: moves expected by all economists in the Reuters poll a month ahead are delivered in roughly 9 of 10 cases; misses follow data surprises.
- Y: all 71 economists expected a hike to 2.75% (B-02); HICP still 3.7%, about twice the target.
- N: the November flash surprised down — headline 4.0 → 3.7%, core 2.6 → 2.4% (LT-11); Lagarde "not pre-committing" (G3-027); the incoming president is classed a dove (G3-028).
- Now: Governing Council members pushing back on a December hike — none in the record.
- Min: a 25 bp increase on 17.12.
- p = **0.78** (previous 0.88; down for the downside inflation surprise). Confidence medium.

**Q-0145** euro-area November HICP flash ≥ 4.0%.
- The flash of 01.12 is 3.7% (LT-11); the criterion is the first flash value. Only a misreport could resolve YES.
- p = **0.01** (previous 0.55). Confidence high.

**Q-0142** FOMC raises the target range on 09.12.2026 (8 days).
- RC: FOMC decisions expected unanimously by surveyed economists and signalled by governors are delivered in about 9 of 10 cases.
- Y: all 101 economists in the Reuters poll expected +25 bp (B-03); Waller, Hammack and Cook leaned to a hike; PCE 3.8% (G3-024).
- N: the Treasury Secretary warns of "a policy mistake" (G3-025); the October decision was a hold with dissents, so the Chair's majority view is not public.
- Min: a 25 bp increase.
- p = **0.82** (previous 0.60; the poll showed unanimity). Confidence medium.

**Q-0016** MPC changes the NBP reference rate at a meeting to 31.12.2026 (one meeting, 01–02.12; decision after the cutoff, not used).
- RC: after a hold of about 8 months with stability guidance, a change at the next meeting about 0.10–0.15; no new NBP projection in December.
- Y: CPI fell to 3.1% (G3-030), below forecasts.
- N: weak zloty (G3-032); the energy shock not over.
- p = **0.12** (previous 0.10). Confidence medium.

**Q-0118** Bank of Russia cuts the key rate on 18.12.2026 (17 days; date DISP 15/18.12, G3-020).
- RC: after a hold that raised the rate path, a cut at the next meeting in about a quarter of cases; the October path (average 12.5–13.5% for 2027) implies cuts in 2027 rather than in December.
- Y: the path points down from 14%; the Bank of Russia cut in December in recent years.
- N: fuel shortages push inflation (G2-005); reserves falling (G3-021).
- p = **0.25** (previous 0.25). Confidence medium.

**Q-0123** Serbia's Assembly elects a PM and government, to 31.12.2026 (30 days).
- RC: Serbian governments since 2012 were elected within about 44 days of the Assembly's constitution in 1 of 6 cases; here the constitution was 17.11 (44 days = 31.12) and the legal deadline is about 15.02.2027 (B-05).
- Y: the Student List has 140 of 250 votes; its speaker is acting president and can nominate quickly.
- N: no PM candidate named to the cutoff; a presidential election on 27.12 absorbs the movement's attention (G4-034).
- Min: one investiture vote with 126 votes.
- p = **0.15** (previous 0.25). Confidence low.

**Q-0001** Russian mobilisation decree, to 31.12.2026.
- RC: one decree in about 57 months of war (about 0.018 a month).
- p = **0.02** (previous 0.02). Confidence medium.

**Q-0019** EU Council adopts the 22nd package, to 31.12.2026 (proposed 23.11; G3-009; no earlier package carried that number, B-04).
- RC: proposal-to-adoption times of the 11th–19th packages: 7 of 9 within about 38 days (the 11th and 14th took about 7 weeks); this window is 38 days and includes the holidays.
- Y: Interfax: adoption possible in December; the December European Council is a natural deadline.
- N: three blockers on Ukraine files (CZ, HU, SK; G3-037); the package widens energy services and bank bans, which drew Hungarian and Slovak vetoes before (20th package, 02.2026).
- p = **0.40** (previous 0.40; proposal made, but three blockers). Confidence low.

**Q-0012** US tariff under H.R. 5334 on a third country, to 31.12.2026.
- RC: waived statutory sanctions authorities rarely reactivated within weeks; no Russia-related designation in the window (G3-012).
- p = **0.02** (previous 0.03). Confidence high.

**Q-0035** Goïta loses power in Mali, to 31.03.2027.
- RC: annual hazard of a Sahel junta leader losing power about 0.15 → about 0.05 for 4 months; no siege of Bamako established.
- p = **0.04** (previous 0.05). Confidence low.

| ID | p | conf. | change vs own previous | rationale (short) | key indicator |
|---|---|---|---|---|---|
| Q-0017 | 0.78 | medium | −0.10 (HICP surprise down) | Unanimous poll moves delivered about 9 in 10 | ECB 17.12 |
| Q-0145 | 0.01 | high | −0.54 (flash 3.7%) | First flash below 4.0 | Eurostat flash |
| Q-0142 | 0.82 | medium | +0.22 (unanimous poll) | Unanimous poll moves delivered about 9 in 10 | FOMC 09.12 |
| Q-0016 | 0.12 | medium | +0.02 | Change after a long hold about 0.1–0.15 | MPC statement |
| Q-0118 | 0.25 | medium | 0 | Cut after a hawkish hold about a quarter of cases | CBR 18.12 |
| Q-0123 | 0.15 | low | −0.10 | 1 in 6 Serbian governments within 44 days; no candidate | Assembly agenda |
| Q-0001 | 0.02 | medium | 0 | One decree in 57 months | pravo.gov.ru |
| Q-0019 | 0.40 | low | 0 | 7 of 9 packages within 38 days, three blockers | Coreper agenda |
| Q-0012 | 0.02 | high | −0.01 | Waived authority, weeks left | Federal Register |
| Q-0035 | 0.04 | low | −0.01 | About 0.15 a year | Bamako security |

Batch 5 log: minutes not timed separately (see run log); 5 searches and 1 fetch (polls, 22nd package numbering, Serbia, Bank of Russia).

## Batch 6 — TAIWAN, UA_FRONT, UA_FUNDING, UA_TALKS (14 questions)

**Q-0005** named PLA exercise around Taiwan, to 31.03.2027 (120 days).
- RC: named exercises 2023–2025 about 1.7 a year (Joint Sword 04.2023, 2024A, 2024B, Strait Thunder 2025A, the late-2025 exercise); none in 11 months of 2026; blended about 0.8 a year → 1 − e^(−0.8·0.33) ≈ 0.23.
- Y: DPP gains in the 28.11 local elections; China Coast Guard patrol east of Taiwan (G1-033); landing-bridge drills (G1-034).
- N: summit diplomacy (Shenzhen; US–China truce dates in January); coercion kept on the coast-guard track.
- Min: one Eastern Theater Command announcement of a named drill.
- p = **0.23** (previous 0.22). Confidence low.

**Q-0154** named PLA exercise 02.12.2026–28.02.2027 (89 days; signpost of Q-0153; implies Q-0005).
- Same rate over 2.9 months → about 0.18. Signpost: a named exercise raises Q-0153 a little (blockade rehearsals are part of recent drills); NO leaves it at the base rate.
- p = **0.18** (new). Confidence low.

**Q-0185** MND daily report ≥ 60 PLA aircraft, 02.12.2026–28.02.2027 (signpost of Q-0153).
- RC: days ≥ 60 occurred almost only during named exercises (04.2023, 10.2024, the late-2025 drill) plus one surge without a name (09.2023); 2026 high 49 (02.11). P ≈ P(named exercise) 0.18 × 0.85 + non-exercise surge about 0.04 ≈ 0.19.
- Signpost: as Q-0154. p = **0.20** (new). Confidence low.

**Q-0153** PRC blockade or quarantine of Taiwan or Penghu, 02.12.2026–31.12.2027 (395 days; tail).
- RC: no interdiction of Taiwan-bound commercial shipping since 1958; drills rehearse it. A reference rate for a first quarantine by a great power that rehearses one: about 0.02–0.04 a year.
- Y: at least seven publicised coast-guard patrols east of Taiwan since June (G1-033).
- N: interdiction would end the US–China truce and summit track.
- Min: one CCG boarding of a Taiwan-bound freighter announced as law enforcement.
- p = **0.04** (new). Confidence low. Reference class stated; not rounded to the floor.

**Q-0069** DSCA notifications for Taiwan ≥ 1 bn USD, to 31.12.2026.
- RC: arms-sale holds during summit cycles usually last; the 14 bn package has been on hold since 23.05 through Shenzhen.
- p = **0.06** (previous 0.07). Confidence medium.

**Q-0073** ISW: all of Kramatorsk or Sloviansk under Russian control, to 30.06.2027.
- RC: medium cities took 5–12+ months from direct threat; both lie behind a still-contested Kostiantynivka; Ukraine regained more than it lost in October (G1-032).
- p = **0.03** (previous 0.04). Confidence medium.

**Q-0113** ISW: all of Kostiantynivka under Russian control, to 31.03.2027.
- RC: towns of this size under sustained assault fell after 5–16 months (Avdiivka, Pokrovsk); hazard once the assault phase is reached about 0.04 a month → about 0.15 for 4 months.
- Y: Putin's "humanitarian evacuation" proposal implies pressure on the town (G1-032).
- N: Ukraine says Russia does not control the town; front static by the October figures.
- p = **0.13** (previous 0.15). Confidence low.

**Q-0071** EU legal act allowing use of the Bank of Russia's frozen assets themselves, to 30.06.2027.
- RC: the 2025 attempt failed and was replaced by joint borrowing; the 2027 loan itself is blocked by three states (G3-037).
- p = **0.05** (previous 0.06). Confidence medium.

**Q-0110 / Q-0157** Russia and Ukraine confirm a signed whole-front ceasefire, to 30.06.2027 / 02.12.2026–31.12.2027.
- RC: annual hazard of a negotiated end to an interstate war in its fifth year about 0.10–0.15 → 7 months ≈ 0.07, 13 months ≈ 0.13.
- Y: Zelensky offers a ceasefire on the contact line (G4-014); US–Ukraine "shared vision" (LT-05); Russia's fuel crisis.
- N: Lavrov: no pause in fighting during talks (G4-015); mass strikes continue (LT-02).
- Min: both governments confirming a signed general ceasefire.
- p = **0.07** (Q-0110, previous 0.07) and **0.13** (Q-0157, new). Confidence low.

**Q-0121** US–UA–RU delegations meet together, to 31.12.2026 (30 days left; none 18.11–01.12).
- RC: trilateral rounds in 2026 came in clusters, then gaps of months; after the 10–11.11 round Moscow said at least one more would follow (no date). Rate while the format is active about 0.5 a month; no date announced 20 days after the last round, which usually comes a few days ahead → about 0.4.
- Y: Kushner and Zelensky prepare a high-level meeting (LT-05); Witkoff briefed the Senate (G4-016).
- N: the holiday period; Moscow controls format and timing; no date found (negative check).
- Min: one meeting of all three delegations in one place, confirmed by two.
- p = **0.38** (previous 0.55; 14 days gone without a date). Confidence low.

**Q-0158** trilateral meeting 02.12.2026–28.02.2027 (89 days; signpost of Q-0157; implied by Q-0121).
- Same rate over about 3 months: 1 − e^(−0.4·2.9) ≈ 0.69, cut for Moscow's control of timing → 0.65. Signpost: a meeting raises Q-0157 slightly; NO lowers it.
- p = **0.65** (new). Confidence low.

**Q-0149** E5 or EU representative in a round with US, UA and RU delegations, to 31.03.2027.
- RC: Moscow rejects a European seat and offers only "consultations" in Moscow (G4-015); such vetoes on format rarely ease within months.
- p = **0.10** (previous 0.15). Confidence low.

**Q-0159** Russia and Ukraine confirm an energy or Black Sea ceasefire, 02.12.2026–28.02.2027 (signpost of Q-0157).
- RC: partial ceasefires confirmed by both sides: the energy moratorium of 03.2025 (both declared it) and the Black Sea arrangement of 03.2025 (conditional, not implemented) — about 1 qualifying case in 4 years, 0.3 a year with active offers → about 0.07 for 3 months; up for a concrete bargaining object (Moscow wants oil included; G2-021) and Russia's fuel crisis.
- Signpost: YES raises Q-0157 materially (partial ceasefires were the step before wider talks); NO lowers it slightly.
- p = **0.12** (new). Confidence low.

| ID | p | conf. | change vs own previous | rationale (short) | key indicator |
|---|---|---|---|---|---|
| Q-0005 | 0.23 | low | +0.01 | Blended 0.8 named exercises a year | Eastern Theater Command |
| Q-0154 | 0.18 | low | new | Same rate over 2.9 months | Eastern Theater Command |
| Q-0185 | 0.20 | low | new | 60+ days come almost only with named drills | MND daily report |
| Q-0153 | 0.04 | low | new | No interdiction since 1958; rehearsals only | CCG statements |
| Q-0069 | 0.06 | medium | −0.01 | Holds last through summit cycles | DSCA releases |
| Q-0073 | 0.03 | medium | −0.01 | Cities behind a contested town | ISW |
| Q-0113 | 0.13 | low | −0.02 | About 0.04 a month in assault phase | ISW |
| Q-0071 | 0.05 | medium | −0.01 | Attempt failed in 2025, loan blocked | EUR-Lex |
| Q-0110 | 0.07 | low | 0 | Annual end-of-war hazard 0.10–0.15 | Kremlin and Kyiv |
| Q-0157 | 0.13 | low | new | Same hazard over 13 months | Kremlin and Kyiv |
| Q-0121 | 0.38 | low | −0.17 (no date, 14 days gone) | About 0.4 for the month | trilateral date |
| Q-0158 | 0.65 | low | new | Same rate over 3 months | trilateral date |
| Q-0149 | 0.10 | low | −0.05 | Moscow vetoes a European seat | Kremlin statements |
| Q-0159 | 0.12 | low | new | About 1 partial ceasefire in 4 years, offer on the table | Russian reply to the offer |

Batch 6 log: minutes not timed separately (see run log); 1 search (trilateral date).

## Batch 7 — URANIUM, US_CHINA_FIN, US_CHINA_SUMMITS, US_CHINA_TECH, US_CHINA_TRADE (12 questions)

**Q-0103** Cameco month-end U3O8 spot above 95.00 for October, November or December 2026.
- Band: October 91.55 (not above); futures 89.40 on 27.11 (G2-035) → November about 89–90, not above. December needs about +6% in one month; monthly σ about 5–6% → about 0.13.
- p = **0.12** (previous 0.22; November near 89). Confidence medium.

**Q-0150** Cameco month-end long-term price ≥ 100.00 for any month-end November 2026–March 2027.
- Band: 98.00 (October), TradeTech 99.00 (G2-035); the long-term indicator moves in small, trending steps (96.50 → 98.00); five month-end readings left; needs +2%. Spot softened in November, which slows term contracting.
- p = **0.55** (previous 0.60). Confidence low.

**Q-0112** Fed restricts or conditions HKMA access to FIMA repo, to 31.03.2027.
- RC: congressional letters asking the Fed to restrict facility access have not led to action.
- p = **0.02** (previous 0.03). Confidence medium.

**Q-0179** Xi state, official or working visit to the US, 02.12.2026–31.12.2027 (395 days).
- RC: Xi's bilateral visits to the US: 2015 (state), 2017 (Mar-a-Lago), 2023 (bilateral at APEC, multilateral — would not count); reciprocal visits after a US presidential visit to China came within about 1–2 years in most pairs. About 0.35 over 13 months.
- Y: three in-person Xi–Trump encounters in 2026 (Shenzhen); Trump's habit of summitry.
- N: no invitation date; January cliffs (s.301, suspensions) could sour relations; the G20 in the US (12.2026) does not count.
- p = **0.35** (new). Confidence low.

**Q-0181** dates announced for a Xi visit to the US, 02.12.2026–28.02.2027 (signpost of Q-0179).
- RC: visit dates are usually announced 1–3 months ahead; a visit in the first half of 2027 announced by February about 0.12.
- Signpost: YES raises Q-0179 to near certainty; NO lowers it modestly.
- p = **0.12** (new). Confidence low.

**Q-0023** MOFCOM lists a US entity, window to 31.12.2026 (30 days left).
- RC: MOFCOM listings of US firms: about 6 episodes in 2025, one in 2026 (22.06) — truce-era rate about 0.1 a month.
- Y: MOFCOM's conditional threat over the remote-access rule (G2-030); Huawei verdict.
- N: no listing since June; the Ga/Ge/Sb extension of 23.11 signals restraint.
- p = **0.12** (previous 0.12). Confidence low.

**Q-0024** US permits Blackwell-class Nvidia exports to the PRC, to 31.12.2026.
- RC: chip-export loosening took about a year for H200; the November rule tightened remote access (G2-029); Hassett: controls would be "tightened up" (G2-031).
- p = **0.03** (previous 0.05). Confidence medium.

**Q-0147** BIS extends the Affiliates-rule suspension beyond 10.01.2027 or rescinds it, to 10.01.2027.
- RC: both BIS continuations were published before the deadline (Laplace 0.75); the US side of the truce has been renewed with each Chinese step.
- Y: China extended Ga/Ge/Sb on 23.11; the truce is the stated policy.
- N: 10.01.2027 is a Sunday; the s.301 China action may change the bargain.
- p = **0.68** (previous 0.68). Confidence medium.

**Q-0167** BIS rule adding ≥ 5 PRC entities to the Entity List, 02.12.2026–28.02.2027 (trigger of Q-0168).
- RC: in 2018–2025 BIS issued about 4–6 such rules a year (about 0.4 a month); during the truce the latest rules listed South-East Asian diverters, none in the PRC (G2-029) — truce rate about 1 a year. Blend about 0.13 a month → 1 − e^(−0.13·2.9) ≈ 0.32.
- p = **0.33** (new). Confidence low.

**Q-0168** CONDITIONAL — given such a BIS rule, MOFCOM lists a US entity within 30 days.
- RC: Chinese answers to large BIS PRC listings in 2024–2025 came within 30 days in about 3 of 4 cases (12.2024 → 02.01.2025 listings; 03.2025 → 04.2025; 09.2025 → 09.2025); under the truce the reflex is weaker, and a ≥ 5-entity rule itself signals the truce ending.
- p = **0.50** (new; given the trigger). Confidence low.

**Q-0077** both governments announce extension of the trade truce beyond 10.01.2027 or a replacement, to 10.01.2027.
- RC: all US–PRC truce deadlines of 2025–2026 were extended on time by both (Laplace about 0.83); both sides must announce, and the US s.301 China action (20–40%) lands in the same window.
- p = **0.65** (previous 0.70; YES needs both, after Q-0119 and Q-0147 each at about 0.7). Confidence medium.

**Q-0108** both sides put the "30 for 30" tariff cuts into effect, to 31.12.2026.
- RC: tariff cuts via public comment take months; CGTN (26.11): not yet implemented (G3-005).
- p = **0.06** (previous 0.08). Confidence medium.

| ID | p | conf. | change vs own previous | rationale (short) | key indicator |
|---|---|---|---|---|---|
| Q-0103 | 0.12 | medium | −0.10 (November near 89) | Only December left, needs +6% | Cameco month-end |
| Q-0150 | 0.55 | low | −0.05 | Needs +2% in five readings, spot softer | Cameco long-term |
| Q-0112 | 0.02 | medium | −0.01 | Letters rarely lead to action | Fed announcements |
| Q-0179 | 0.35 | low | new | Reciprocal visits usually within 1–2 years | White House |
| Q-0181 | 0.12 | low | new | Dates announced 1–3 months ahead | White House or PRC MFA |
| Q-0023 | 0.12 | low | 0 | Truce-era listing rate about 0.1 a month | MOFCOM list |
| Q-0024 | 0.03 | medium | −0.02 | Controls tightening | BIS rules |
| Q-0147 | 0.68 | medium | 0 | Both earlier continuations on time | Federal Register |
| Q-0167 | 0.33 | low | new | Blend of pre-truce and truce listing rates | Federal Register |
| Q-0168 | 0.50 | low | new | 3 of 4 responses within 30 days before the truce | MOFCOM list |
| Q-0077 | 0.65 | medium | −0.05 | Every deadline extended, both must act | USTR and MOFCOM |
| Q-0108 | 0.06 | medium | −0.02 | Comment process, not implemented | Federal Register, Tariff Commission |

Batch 7 log: minutes not timed separately (see run log); 0 searches.

## Batch 8 — US_ELECTIONS, US_EUROPE, US_EU_TRADE, US_FISCAL, VENEZUELA (14 questions)

**Q-0122** Hegseth leaves office, 18.11.2026–31.03.2027 (120 days left).
- RC: cabinet secretaries leave at about 25–30% a year after a midterm loss → about 0.10 for 4 months; impeachment by the new House cannot remove him without 67 senators.
- p = **0.12** (previous 0.13). Confidence low.

**Q-0003** US decision to cut troops in Europe by ≥ 10,000, to 31.03.2027.
- RC: posture reviews end in announced cuts of ≥ 10,000 in roughly a third of cycles; here the reported options are about 5,000, a 76,000 floor stands in law (FY2026) and in the House FY2027 bill (B-06), and about 80,000 are in Europe — a 10,000 cut would breach the floor.
- p = **0.08** (previous 0.15). Confidence low.

**Q-0160** same, 02.12.2026–31.12.2027 (signposts Q-0182, Q-0183).
- Same reference class over 13 months, with the Democratic Congress from 03.01.2027 adding a second brake. p = **0.15** (new). Confidence low.

**Q-0144** US decision to cut ≥ 5,000 troops in Europe announced 18.11–31.12.2026 (30 days left).
- RC: decisions follow review recommendations within weeks about half the time; the review missed 01.12 and may slip past the G20 (G1-025): P(decision by 31.12) ≈ 0.3; P(it includes a net cut ≥ 5,000 rather than moves within Europe) ≈ 0.35.
- p = **0.10** (previous 0.25). Confidence low.

**Q-0182** on-record US decision on troop levels or basing in Europe, 02.12.2026–28.02.2027 (signpost of Q-0160).
- RC: reviews that missed a first deadline were announced within the next 3 months in roughly 6 of 10 cases; Poland says negotiations are finished and a decision is due at the turn of the year (G1-026).
- Signpost: a decision announcing only relocations or a Polish presence lowers Q-0160; one with a cut raises it.
- p = **0.60** (new). Confidence low.

**Q-0183** location of a new permanent US Army base in Poland named, 02.12.2026–28.02.2027 (signpost of Q-0160; implies Q-0114).
- RC: P(decision on Poland within 3 months) ≈ 0.55 × P(the announcement names the site) ≈ 0.55 → about 0.30.
- p = **0.30** (new). Confidence low.

**Q-0114** same, to 31.03.2027.
- One more month than Q-0183 → **0.38** (previous 0.40). Confidence low.

**Q-0109** FY2027 NDAA with a EUCOM floor enacted by 31.12.2026.
- RC: NDAAs signed by 31.12 in 6 of the last 7 years (FY2021 only after a veto override on 01.01.2021); both FY2027 bills restrict cuts in Europe, the House one with a number (B-06).
- N: no conference text found by 02.12 (B-06); the 11.12 funding fight and the Iran-war votes crowd the calendar; the Senate text may carry a process rule rather than a number.
- p = **0.50** (previous 0.58). Confidence low.

**Q-0015** US tariff above the 15% ceiling on EU goods, effective by 31.03.2027.
- RC: breaches of agreed US tariff ceilings within months are rare (about 0.1); the s.301 overcapacity proposal puts the EU at 15% "up to 20%" with final action from January (G3-001).
- p = **0.14** (previous 0.08; a live legal vehicle for a rate above 15% now exists). Confidence low.

**Q-0143** lapse in appropriations beginning 12–31.12.2026.
- RC: about one funding deadline in six since 2013 ended in a lapse; lame-duck sessions after a presidential-party midterm loss raise the risk (12.2018).
- Y: Democrats can block in the Senate and some tie votes to Iran-war funding limits (G3-040).
- N: a short CR into the new Congress suits both sides; Thune: a shutdown would be "a colossal mistake".
- p = **0.20** (previous 0.22). Confidence low.

**Q-0178** lapse beginning 02.12.2026–28.02.2027 (signpost of Q-0176; implied by Q-0143).
- P = 0.20 (December) + 0.80 × P(another deadline before 28.02 ends in a lapse under a Democratic Congress and a veto-pledging President, about 0.15) ≈ 0.32. Signpost: a lapse raises Q-0176 a little (rating agencies cite governance); NO leaves it.
- p = **0.32** (new). Confidence low.

**Q-0176** downgrade of the US sovereign rating by S&P, Moody's or Fitch, 02.12.2026–31.12.2027.
- RC: three US downgrades in 15 years (2011, 2023, 2025), about 0.2 a year for the first notch from AAA; all three now at AA+/Aa1, and a second-notch cut has no precedent — about 0.1 a year.
- Y: deficit 8.5% of GDP, debt 127%, 10-year yield near 5%.
- N: all three affirmed stable outlooks in 2026; no outlook change, which usually precedes a cut.
- p = **0.12** (new). Confidence low.

**Q-0177** FRED DGS10 above 5.25% on any day, 02.12.2026–26.02.2027 (signpost of Q-0176).
- Band: 4.94 on 27.11, 5.12–5.15 in mid-November (G3-026); daily σ about 6–7 bp → 60-session σ ≈ 50 bp; touch ≈ 2·(1 − Φ(0.62)) ≈ 0.53, trimmed for daily sampling and the November reversal → 0.45.
- Signpost: a print above 5.25% raises Q-0176 a little; NO lowers it slightly.
- p = **0.45** (new). Confidence low.

**Q-0034** Venezuela sets a presidential election date, to 31.03.2027.
- RC: transitional regimes set election dates after a new electoral body is formed, usually 6–12 months into the transition; the opposition-ban law is to be repealed (G4-052) and the CNE is being rebuilt.
- p = **0.30** (previous 0.28). Confidence low.

| ID | p | conf. | change vs own previous | rationale (short) | key indicator |
|---|---|---|---|---|---|
| Q-0122 | 0.12 | low | −0.01 | About 0.10 for 4 months after a midterm loss | White House |
| Q-0003 | 0.08 | low | −0.07 (floor, 5,000 options) | Cuts of 10,000 rare, floor in law | Pentagon review |
| Q-0160 | 0.15 | low | new | Same class over 13 months | Pentagon review |
| Q-0144 | 0.10 | low | −0.15 (review slipped) | Decision by 31.12 about 0.3, cut ≥5,000 within it about 0.35 | Pentagon review |
| Q-0182 | 0.60 | low | new | Delayed reviews usually land within 3 months | White House or Pentagon |
| Q-0183 | 0.30 | low | new | Decision about 0.55, site named about 0.55 | Polish MoD |
| Q-0114 | 0.38 | low | −0.02 | As Q-0183 plus one month | Polish MoD |
| Q-0109 | 0.50 | low | −0.08 (no conference text) | NDAAs on time in 6 of 7 years, late this year | conference report |
| Q-0015 | 0.14 | low | +0.06 (s.301 vehicle) | Ceiling breaches rare, new vehicle | USTR final action |
| Q-0143 | 0.20 | low | −0.02 | One deadline in six lapses | CR vote before 11.12 |
| Q-0178 | 0.32 | low | new | December risk plus a later deadline | CR end date |
| Q-0176 | 0.12 | low | new | About 0.1 a year for a further notch | agency outlooks |
| Q-0177 | 0.45 | low | new | Touch about 0.5 from 4.94 | FRED DGS10 |
| Q-0034 | 0.30 | low | +0.02 | Dates follow a new electoral body | CNE |

Batch 8 log: minutes not timed separately (see run log); 2 searches (NDAA, CR).

## Consistency checks

- LEVEL ladders monotone: Q-0161 0.55 > Q-0162 0.06; Q-0163 0.62 > Q-0164 0.14; Q-0170 0.74 > Q-0171 0.47 > Q-0172 0.22; Q-0173 0.68 > Q-0174 0.37 > Q-0175 0.12.
- Implications (`relations.csv`): Q-0154 0.18 ≤ Q-0005 0.23; Q-0183 0.30 ≤ Q-0114 0.38; Q-0143 0.20 ≤ Q-0178 0.32; Q-0121 0.38 ≤ Q-0158 0.65; Q-0144 0.10 ≤ Q-0182 0.60. Same event, later deadline: Q-0110 0.07 ≤ Q-0157 0.13; Q-0003 0.08 ≤ Q-0160 0.15. Overlaps: Q-0002 (1 month) 0.04 vs Q-0186 (3 months) 0.10; Q-0027 0.05 vs Q-0156 0.12.
- CONDITIONAL questions (Q-0166, Q-0168, Q-0169) are probabilities given the trigger.
- Q-0077 (both sides) 0.65 ≤ each one-sided step (Q-0119 0.75, Q-0147 0.68).
- Tail questions (Q-0151, Q-0153, Q-0155) carry a named reference class, none at the 0.01 floor.
- Rationale against p re-read in each batch: where all arguments point one way (Q-0010, Q-0126, Q-0145, Q-0146, Q-0142), p moved that way from the previous forecast.

## Run log

- Resumed session 02.12.2026 02:07 – 02:20 by the local clock (whole lens, all 8 batches). The first session (provenance start 01.12.2026 22:06) wrote no output. Forecasts: 100 (36 new questions). Searches: 11 web searches, 1 fetch. Post-cutoff facts seen: 0.
