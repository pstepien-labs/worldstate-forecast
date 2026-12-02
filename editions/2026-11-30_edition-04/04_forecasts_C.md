# Stage 04 — Lens C "Domestic and economic constraints" (edition 04, state date 30.11.2026)

INFO_CUTOFF: 01.12.2026 16:15 (first line of `03_analysis.md`); forecast row date 2026-12-01. Methodology v1.1 (§5). Inputs: `02_facts/G1–G4.md`, `03_analysis.md` (incl. LT-01 … LT-13), `03W_world_model.md`, `world_model/` (ledger, chains, actor models), `registry/questions.csv` (100 ACTIVE), `registry/question_meta.csv`, own earlier rows via `pipeline.py lens-rows C`. Previous value = lens C row of edition 03 (17.11.2026) where one exists; "new" otherwise.

Lens questions asked of every item: (1) domestic politics and electoral calendars; (2) personal incentives of leaders; (3) budgets, markets, logistics; (4) institutional procedures and deadlines. Where the lens says little, confidence is low and this is stated.

Block per question: Y1/Y2 = strongest reasons for YES; N1/N2 = strongest reasons for NO; Expect = "by now we would expect to see …"; Min = smallest event that resolves YES; Band = numeric threshold reasoning where relevant; Stmt = kind of statement carrying the forecast where relevant; then p, confidence, change.

## Batch 1 — Iran, Gulf, Israel (11 questions)

**Q-0028** US–Iran agreement incl. Hormuz by 31.12.2026
- Y1: Iran's "two-day plan" stays on the table and Qatar works to revive talks (G4-019, G4-017). Y2: the midterm defeat blamed on the war and a Democratic Congress from 03.01 that wants war funds cut (G3-040, G4-035) push Trump toward an exit.
- N1: Trump 01.12: "We're not looking for an agreement in any way, shape, or form" (LT-08). N2: Iran refuses to move enriched uranium abroad (G2-036) and the Majlis/Leader track centralises power (G4-021); no direct channel.
- Expect: a same-room meeting or a mediator's announced text — none.
- Min: a memorandum confirmed by both governments that mentions reopening shipping.
- Stmt: Trump's line is a negotiating stance, which often reverses; but a stance plus no channel and four weeks.
- **p = 0.03**, confidence medium; previous 0.05 → down: the President's 01.12 rejection removes the only push and the window shortened.

**Q-0032** New video/audio of Mojtaba Khamenei by 31.12.2026
- Y1: clerics endorse him as a marja (G4-021 context) — a legitimacy campaign that a recording would serve. Y2: the security overhaul passed "on his orders" shows an active Leader.
- N1: written statements only since March (G4-021: "no audio or video found"). N2: four weeks left; months of text-only communication suggest a physical or security limit, not a choice.
- Expect: an announced speech or IRIB teaser — none.
- Min: one audio clip on khamenei.ir judged new by two international media.
- **p = 0.06**, confidence low; previous 0.10 → down for time.

**Q-0036** PortWatch Hormuz 7-day mean > 40 on any day by 31.12.2026
- Y1: UKMTO counts about 38/day incl. US-facilitated traffic (G1-002) — the ships exist. Y2: none from domestic politics.
- N1: AIS series 1–4/day to 22.11, 7-day mean 2.7 (G1-001). N2: three more mine claims on 01.12 (LT-06); insurers will not return without a deal (Q-0028).
- Band: from a mean of 2.7 to above 40 needs a fifteen-fold rise in four weeks; no mechanism short of a deal plus AIS switched on.
- **p = 0.01**, confidence high; previous 0.02.

**Q-0038** US lifts or suspends the blockade by 31.12.2026
- Y1: lifting is Iran's first condition (G3-015) and the price of the "two-day" reopening. Y2: Congress Democrats fight war funding (G3-040).
- N1: blockade widened on 18.11 and a sixth ship disabled 26.11 (G1-008). N2: Trump rejects an agreement (LT-08); a unilateral suspension would be a concession in his last month of unified control.
- Min: a CENTCOM statement suspending enforcement "temporarily".
- **p = 0.03**, confidence medium; previous 0.04.

**Q-0068** US strike on Houthi targets by 31.12.2026
- Y1: Houthi strikes on Riyadh and Jazan and 60+ Yemeni soldiers killed on Saudi soil (G1-015, LT-12); Rubio condemned them (G4-026). Y2: an attack on a US ship would bring an immediate reply.
- N1: Riyadh internationalises through the Makkah alliance, not the US (G1-017, G4-024); Houthis spare merchant shipping (G1-013). N2: a new front in a war Congress is trying to defund, four weeks before Democrats take over.
- Expect: US naval moves to the Red Sea or a US statement threatening the Houthis — none found.
- Min: one CENTCOM-confirmed strike on a Houthi launch site.
- **p = 0.06**, confidence medium; previous 0.10 → down for time and no trigger.

**Q-0096** Araghchi ceases to be FM by 31.12.2026
- Y1: the Leader-driven security overhaul shows Tehran reshaping the state (G4-021). Y2: a failed diplomacy could be blamed on him.
- N1: he carries the mediated track (G4-019); no impeachment vote has followed the October motion. N2: four weeks; a Majlis procedure (referral, vote) takes longer.
- **p = 0.03**, confidence medium; previous 0.05.

**Q-0124** PortWatch ≥ 10 Hormuz transits on one day 18–30.11.2026
- Y1: AIS-dark convoys could switch transponders on for a single lane (Iraqi lane, G2-010 ed.03). Y2: rows 23–30.11 are unpublished, so the maximum is not known.
- N1: published rows 18–22.11 peak at 4 (G1-001); mine claims and tanker strikes rose late in the window (G1-002, LT-06). N2: no announced lane or deal.
- Band: daily values 1–6 since 06.11; a 10 needs more than the series' maximum in four weeks.
- **p = 0.05**, confidence medium; previous 0.12 → down: half the window is now observed at ≤ 4.

**Q-0140** US-confirmed strike on Iranian land 18.11–31.12.2026
- Y1: the President has confirmed "minor strikes" on record before (G1-005 ed.03) and Iran keeps hitting US-host states (Kuwait deaths 26.11, G1-007) — the US repertoire is a self-defence strike within 1–3 days (actor model US). Y2: Netanyahu presses for a joint strike before Democrats take Congress (G4-020); Trump rejects a deal (LT-08).
- N1: no US land strike on record since 17.11 despite the 26.11 deaths (G1 block L) — the expected reply did not come. N2: Trump 22.11: strikes "could resume after the New Year" (G4-017) — his own timetable points past the window; the funding fight before 11.12 (G3-040) and holiday markets argue for quiet.
- Expect: a US reply to the Kuwait deaths — none by 01.12.
- Min: a presidential remark confirming one strike on an island launch site.
- Stmt: "after the New Year" is a declared own timetable, moderately reliable for weeks.
- **p = 0.35**, confidence low; previous 0.55 → down: two weeks without a reply to lethal attacks and the President's own date.

**Q-0141** US and Iranian representatives in the same room 18.11–31.12.2026
- Y1: Qatar's PM met Rubio and Vance to restart talks (G4-017). Y2: Pezeshkian: Iran will "move forward" through negotiations (G4-019).
- N1: messages pass only through Qatar and Pakistan (G4-019); N2: Trump does not seek an agreement (LT-08).
- Min: a mediator-hosted session with both delegations in the room, confirmed by one government.
- **p = 0.04**, confidence medium; previous 0.08.

**Q-0146** Knesset approves a new government 18.11–20.12.2026
- Y1: on 01.12 Eisenkot reached agreements with every Change-bloc party (48 seats) and the Arab parties (19) said they would back the government (LT-09); his bloc already elected the speaker 66–54 (G4-033). Y2: a confidence vote needs only more votes for than against — Arab support or Haredi abstention suffices; the mandate runs to 06.12 with one 14-day extension to 20.12, and once the government is announced the vote must follow within days.
- N1: relying on Arab-party votes is domestically costly and the Likud bloc (53) will try to peel off a member (G4-033). N2: Israeli coalitions tend to close near the deadline; a slip past 20.12 sends the mandate elsewhere.
- Expect: signed agreements and an announced line-up — the agreements exist (LT-09), no vote date.
- Min: a confidence vote passing by any margin on or before 20.12.
- **p = 0.60**, confidence low; previous 0.40 → up: the agreements were signed on the last day before the cutoff.

**Q-0169** CONDITIONAL — given a new government (Q-0146), Israeli-confirmed strike on Iranian territory within 60 days of the vote
- Y1: Trump said Israel should wait for a new government before striking (G4-020) — the condition he named is met by YES on the trigger; Israel was "a step away" (LT-10) and IDF–CENTCOM planning exists (G1-042). Y2: Trump: US strikes could resume after the New Year (G4-017), which a joint operation would follow.
- N1: a new government that depends on Arab-party votes (LT-09) and a Democratic US Congress from 03.01 raise the domestic cost of opening a war in its first weeks. N2: a new government's first 60 days go to ministries and the budget (ASSESSMENT), and Israel needs US consent (CH-005).
- Min: one IDF-confirmed strike on an Iranian coastal site.
- Note: the actor-model claim (IL: no unilateral strike before a confidence vote) is silent on after the vote; lens C reads the new coalition's base as a brake.
- **p = 0.22**, confidence low; new.

Batch 1 checked: each rationale points the way of its change; Q-0140 kept below 0.5 because both strongest NO items are dated in the window.

## Batch 2 — Oil, gas, fuels, uranium (14 questions)

Series facts used throughout: Brent front month (January, expiring) 95.66 and second month 90.73 on 30.11; window closes 86.68–92.44, intraday low 85.63; Dated Brent (FRED) 91.80 on 24.11 (G2 block L). Brent fell more than 18% in November (G2-001): realised volatility is high, about 45% annualised (ASSESSMENT from the November range).

**Q-0007** ICE Brent settlement > 120 on any day to 31.12.2026
- Y1: Hormuz stays shut and Iran claims new mines (LT-06). Y2: Trump: strikes could resume (G4-017).
- N1: from about 91 a +32% move in four weeks. N2: the President blames fuel prices for the midterm loss and wants lower prices; Gulf crude routes around Hormuz (03_analysis D).
- Band: central 90, one-month error about ±12; 120 is 2.5 errors away → touch about 0.02.
- **p = 0.02**, confidence medium; previous 0.04.

**Q-0008** ICE Brent settlement < 80 on any day to 31.12.2026
- Y1: IEA surplus and OPEC+ quota deferral (G2-003); the window low was 85.63 intraday. Y2: the White House wants lower pump prices before a hostile Congress.
- N1: no Hormuz deal (LT-08) and fresh mine claims keep a risk premium. N2: Gulf producers' budgets (Saudi GDP −3.3% in 2026, G3-044) argue against more barrels.
- Band: from 90.7 a −12% touch within 22 trading days at about 45% volatility gives about 0.30 by the touch rule; settlement (not intraday) and the risk premium cut it.
- **p = 0.20**, confidence low; previous 0.15 → up: the starting level is lower and November showed the volatility.

**Q-0010** EU storage < 55.0% on gas day 01.01.2027
- Y1: 65.06% on 29.11, falling 0.45–0.6 pp/day since 22.11 (G2-007); 33 gas days left — at 0.5 pp/day the fill reaches about 48–49%. Y2: December withdrawals in 2021–2024 were 12–14 pp of capacity (ASSESSMENT from AGSI+ history); Germany at 52% has no buffer.
- N1: TTF at 85 suppresses industrial demand; a mild December could halve the pace. N2: withdrawals slow as fill falls and LNG arrivals (US cargoes) rise.
- Band: YES needs an average draw above 0.31 pp/day; the current pace is 50–90% above that.
- **p = 0.75**, confidence medium; previous 0.40 → up: the late-November draw rate more than doubled.

**Q-0106** US ban or quota on distillate exports in force by 31.12.2026
- Y1: diesel stays tight worldwide (Russian refining at a 20-year low, G2-005). Y2: none from domestic politics.
- N1: Trump ruled it out in October; industry opposes. N2: crude down a fifth; four weeks.
- **p = 0.02**, confidence medium; previous 0.04.

**Q-0115** ICE Brent settlement < 70 on any day 08.10.2026–30.06.2027
- Y1: IEA 2027 surplus about 3.8 mb/d and EIA 4Q27 average of 77 (ed.03 G2); a Democratic Congress cutting Iran-war funds from January could force de-escalation. Y2: OPEC+ cohesion strained (Iraq disputes its capacity, G2-004).
- N1: Hormuz closed and the US rejects a deal (LT-08). N2: producers' budgets (Russia's 2027 base 50, Gulf deficits) push OPEC+ to defend prices.
- Band: −23% from 90.7 within seven months; at 40% volatility the touch rule gives about 0.40; the closed strait is a floor the rule ignores.
- **p = 0.28**, confidence low; previous 0.22 → up for the lower starting level.

**Q-0117** TTF front month close > 100 on any day 18.11–31.12.2026
- Y1: storage 15 pp below normal and falling fast (G2-007); Qatar's force majeure still cited (G2-011). Y2: end of long-term Russian LNG contracts on 01.01.2027 (ed.03 G2-016) is a policy date inside the window.
- N1: 85.32 on 30.11, window high 91.67 (G2-008). N2: weak industrial demand; US LNG arriving (G2-010).
- Band: +17% within one month; at about 60% volatility the touch rule gives about 0.35; the window range since 18.11 was narrower than that volatility.
- **p = 0.28**, confidence low; previous 0.30.

**Q-0126** FRED DCOILBRENTEU for 30.11.2026 > 90
- Y1: Dated Brent was 91.80 on 24.11 while the second-month future traded near 87 — Dated sat above futures (G2 block L). Y2: the expiring January future settled near 95.66 on 30.11, which Dated Brent tracks.
- N1: second month 90.73 on 30.11; a weak physical market could price Dated near that. N2: none from the lens.
- Band: central about 93, error ±3 for this gap → above 90 with about 0.8.
- Weak lens: a data question.
- **p = 0.80**, confidence medium; previous 0.50 → up: the 30.11 futures close is now known.

**Q-0170 / Q-0171 / Q-0172** FRED Brent on 31.03.2027 above 75 / 90 / 105 (LEVEL ladder)
- Central estimate: 87 (futures curve backwardated from 90.7; IEA surplus). Error over four months: ±20 (40% volatility).
- Y (higher rungs): Trump's "after the New Year" strike timetable (G4-017), Iranian mines, Houthi threats to Saudi Red Sea ports (G1-015). N (higher rungs): a Democratic Congress cutting war funds; the White House's interest in low prices; OPEC+ spare capacity.
- Band: P(>75) ≈ 0.74; P(>90) ≈ 0.44; P(>105) ≈ 0.21. Lens adjustment: none named strong enough to move the band; small cut on the top rung because Gulf exporters and the US both work to route around Hormuz.
- **Q-0170 p = 0.73**, **Q-0171 p = 0.43**, **Q-0172 p = 0.19**; confidence low; new. Monotonic.

**Q-0148** Polish maximum fuel price notice applying to any day of January 2027
- Y1: the Finance Minister said on 18.11 the decision on continuing CPN — "fully or partially" — is still open and due within weeks (C-01); 2027 is an election year and diesel trades close to the cap (7.22 average vs caps 7.15–7.25; G2-013, G2-014). Y2: the price-cap notice costs the budget nothing by itself; the cost (1.6 bn PLN a month, C-01) is in the VAT and excise cuts, so a partial extension that keeps the caps is the cheap option.
- N1: S&P's negative outlook and a 2027 deficit above 7% (G3 block L) argue for ending the package; Brent fell a fifth. N2: the Commission says the reduced VAT rate breaks EU law (Q-0107 context), which pushes Warsaw to redesign rather than roll over.
- Expect: a government statement on CPN after 31.12 — none by 01.12.
- Min: one daily notice dated in January.
- **p = 0.55**, confidence low; previous 0.45 → up: the minister's "fully or partially" leaves the cheap cap element open in an election year.

**Q-0107** Commission letter of formal notice to Poland on reduced fuel VAT by 31.12.2026
- Y1: the Commission said EU law does not allow the reduced rate (Oct, G2-028 ed.02). Y2: a December infringement package is due (last year's on 11.12.2025; search 02.12.2026).
- N1: no action in the October and November packages. N2: opening a case against a temporary war-related measure that may end on 31.12 is politically costly with Poland and others.
- Min: Poland named in the December package on the VAT Directive.
- **p = 0.06**, confidence medium; previous 0.12 → down: one package left.

**Q-0103** Cameco month-end U3O8 spot > 95 (Oct, Nov or Dec 2026)
- Y1: term price at a nominal high (98.00 October; G2-035). Y2: none from the lens.
- N1: October spot 91.55, futures 89.40 on 27.11 → November month-end near 89–90. N2: December needs about +6.5% in one month.
- Band: monthly spot error about ±6% → about 0.12.
- **p = 0.11**, confidence low; previous 0.18.

**Q-0150** Cameco month-end long-term price ≥ 100 (Nov 2026–Mar 2027)
- Y1: long-term 96.50 (IX) → 98.00 (X); TradeTech 99.00 (G2-035). Y2: utilities' term contracting continues; five month-ends.
- N1: spot is falling (89.40 futures), which tends to stall term prices. N2: the term indicator moves in 0.5–1.5 steps; 2% more is needed.
- **p = 0.58**, confidence low; previous 0.70 → down: spot weakness in November.

Batch 2 checked: ladder monotonic; Q-0008 and Q-0115 consistent (shorter window, smaller move).

## Batch 3 — NATO's eastern flank, Baltic, front line (11 questions)

**Q-0001** Russian mobilisation decree by 31.12.2026
- Y1: manpower needs of a war Moscow will not pause (Lavrov, G4-015). Y2: none from the lens.
- N1: the 2027–29 budget law signed 30.11 funds contract recruitment (G3-019). N2: a decree would hit a labour market with 1% growth and a population tired of war; the Kremlin is arresting governors to show discipline, not mobilising (G4-039).
- **p = 0.02**, confidence medium; unchanged.

**Q-0002** Person killed in a NATO state by a Russian drone/missile, to 31.12.2026
- Y1: three Kh-101 fell in Poland on 20.11 (G1-019) and mass strikes continue (LT-02). Y2: Russian strikes on Danube ports sit next to Romanian territory.
- N1: no casualty in any 2026 incident; Black Sea quiet 18–27.11 (G1-024). N2: the binding step is a government attribution, which Romania and Bulgaria have avoided.
- Min: one death in a border village with the government naming Russia.
- **p = 0.05**, confidence low; previous 0.06.

**Q-0186** Same event 02.12.2026–28.02.2027 (signpost of Q-0155)
- Y1/N1 as Q-0002; three months of winter strikes on western Ukraine. One line: a YES here would raise Q-0155 sharply because it creates the Article 5 trigger, though casualties alone have not produced Article 5 before.
- **p = 0.09**, confidence low; new.

**Q-0027** Article 4 request by any NATO state, 24.09–31.12.2026
- Y1: Tusk called the 20.11 incursion deliberate (G1-019); the President–government rivalry rewards visible toughness. Y2: Estonia faces Russian "open war" threats (G1-021).
- N1: Poland answered missiles on its soil with AWACS and air-component requests, not Article 4 (G1-020); N2: Rutte: no consensus on shooting down missiles over Ukraine (LT-04) — allies signal limits.
- Stmt: Polish ministers' requests are declared own actions — they chose reinforcement.
- **p = 0.05**, confidence medium; previous 0.08.

**Q-0156** Article 4 request 02.12.2026–28.02.2027 (signpost of Q-0155)
- Y1: three months of strikes with spill-over (Q-0165 likely YES). Y2: Baltic escalation (Estonia closure, Gulf of Finland strikes).
- N1: no Article 4 after the most serious incursion of the year. N2: governments prefer national and bilateral steps.
- One line: YES would move Q-0155 only slightly; Article 4 is consultative.
- **p = 0.11**, confidence low; new.

**Q-0155** North Atlantic Council invokes Article 5, 02.12.2026–31.12.2027 (tail)
- Reference: once in NATO's history (2001). Y1: Russian weapons now land on NATO soil (G1-019). Y2: Baltic sabotage and "open war" rhetoric (G1-021).
- N1: unanimity in the Council, including the US under Trump (Rutte: no consensus even on intercepts, LT-04). N2: Russia's revealed red line: no attributed lethal strike on NATO territory.
- **p = 0.02**, confidence low; new. Not rounded to 0.01: 13 months of active spill-over.

**Q-0165** Polish confirmation of a Russian missile/drone in Polish airspace, 02.12.2026–28.02.2027 (trigger of Q-0166)
- Y1: confirmed incidents on 30.07 (per investigators), 23.09, 20.11 and 23/24.11 (G1 §3) — about one a month lately, clustered with Russian mass strikes on western Ukraine, which continue (LT-02). Y2: the Polish government publicises incursions (Tusk, Operational Command), so detection becomes confirmation quickly.
- N1: on 01.12 airports closed with no violation (LT-03) — not every strike spills over. N2: Russia may steer routes away after AWACS and the diplomatic note.
- Band: rate about 0.5 a month over three months → about 0.75 by a constant rate; clustering lowers it.
- **p = 0.65**, confidence medium; new.

**Q-0166** CONDITIONAL — given an incursion (Q-0165), Polish Article 4 request within 7 days
- Y1: an incursion with casualties or repeated within days would change the domestic calculus. Y2: the President–government rivalry could push one side to demand it.
- N1: actor model PL — reinforcement requests, no Article 4 after incursions without casualties (CH-009, G1-020). N2: the most likely incursion is another fallen missile without victims.
- **p = 0.10**, confidence medium; new.

**Q-0040** Baltic cable/pipeline damage with external-action proceedings by 31.03.2027
- Y1: at least ten cables damaged in the Baltic since 2023, concentrated in winter; detentions in Dec 2024, Jan 2025 and on 31.12.2025 (Fitburg) (C-08). Y2: Ukraine now strikes Russian ships in the Gulf of Finland and Russia escorts them (G1-022) — more traffic of armed and shadow-fleet ships near cables.
- N1: NATO's Baltic Sentry patrols deter anchor-dragging. N2: none found in 2026 before July (C-08 only cites the late-2025 case).
- Min: one prosecutor's investigation of a dragged anchor after a cable fault.
- **p = 0.60**, confidence low; previous 0.55 → up on the winter base rate.

**Q-0113** ISW: Russian control of all of Kostiantynivka by 31.03.2027
- Y1: Russia funds the war through 2027 (G3-019) and claims about 40 km²/week (G1-032). Y2: Kostiantynivka has been under assault since autumn.
- N1: ISW put the Russian net gain at 117 km² for Jan–Oct (G1 block L); Ukrainian counter-attacks retook settlements. N2: winter logistics; the Kerch bridge span down since 17.11 (G1-027) strains supply.
- **p = 0.10**, confidence low; previous 0.15.

**Q-0073** ISW: Russian control of all of Kramatorsk or Sloviansk by 30.06.2027
- N1/N2: Kostiantynivka, a step before, still contested; front near-static. Y1: a collapse after a ceasefire failure.
- **p = 0.03**, confidence medium; previous 0.04.

Batch 3 checked: Q-0002 ≤ Q-0186 in hazard terms (four vs twelve weeks); Q-0027 and Q-0156 consistent with Q-0165 × Q-0166 (0.65 × 0.10 ≈ 0.07 inside Q-0156).

## Batch 4 — Russia–Ukraine talks, EU instruments, Russian finances, arms control (14 questions)

**Q-0121** Trilateral US–UA–RU delegation meeting 18.11–31.12.2026
- Y1: Ushakov: at least one more trilateral; Kremlin 23.11: a round "may" be in Abu Dhabi (G4-009); Kushner promises a large prisoner exchange "before the holidays" (G4-011). Y2: the US administration has four weeks of unified control and wants a deliverable before the new Congress.
- N1: no date as of 01.12; the channel narrowed to US envoys and Moscow, and Moscow now offers Europeans bilateral consultations (G4-015). N2: the next US step is a US–Ukraine high-level meeting (LT-05), not a trilateral; holidays and the funding fight crowd December.
- Expect: an announced date by now for a round before Christmas — none.
- Min: one meeting of delegations at any level in one place, confirmed by two governments.
- **p = 0.33**, confidence low; previous 0.55 → down: two weeks passed with no date and the US–Ukraine track goes first.

**Q-0158** Trilateral meeting 02.12.2026–28.02.2027 (signpost of Q-0157)
- Y1: both Washington and Moscow say talks continue (G4-009); a US–Ukraine meeting on guarantees (LT-05) prepares a round. Y2: three months; two rounds took place in the autumn.
- N1: format disputes (European seat). N2: a Democratic Congress may shift Kyiv's attention to Congress (G4-014).
- One line: a meeting here is necessary for Q-0157 but weak evidence by itself.
- **p = 0.60**, confidence low; new.

**Q-0110** Ceasefire on the whole front confirmed by both, by 30.06.2027
- Y1: Zelensky offers a contact-line ceasefire as "a very big compromise" (G4-014); Russia's refining at a 20-year low and reserves −24.9 bn in two weeks (G2-005, G3-021). Y2: the US reportedly returned to "land for peace" (G4-010, single report).
- N1: Lavrov: no pause in military operations during talks (G4-015); the 2027 budget funds the war (G3-019). N2: Kyiv cannot cede territory under domestic law; Moscow demands the rest of Donbas.
- Stmt: Lavrov's line is a negotiating stance (moderate persistence over seven months); Zelensky's offer is also a stance.
- **p = 0.10**, confidence medium; previous 0.09.

**Q-0157** Same, 02.12.2026–31.12.2027 (panel M)
- Y1/N1 as Q-0110; twelve more months, Russia's fiscal and fuel strain grows (ledger RU:FIS, RU:ENR) and US pressure continues.
- **p = 0.20**, confidence low; new.

**Q-0149** E5/EU representative in a round with US, UA, RU delegations, 18.11.2026–31.03.2027
- Y1: Washington and Kyiv want Europe in (Kushner after Abu Dhabi). Y2: EU sanctions relief can only be traded with the EU at the table.
- N1: Peskov: no "added value"; Lavrov: Europeans may come to Moscow for consultations — a bilateral, not a seat (G4-009, G4-015). N2: Kremlin confirmation required.
- **p = 0.15**, confidence low; previous 0.30 → down: Moscow's counter-offer moves Europe to a separate channel.

**Q-0159** Energy or Black Sea ceasefire confirmed by both, 02.12.2026–28.02.2027 (signpost of Q-0157)
- Y1: both sides' domestic energy is under strain — Russian fuel deficit acknowledged by Novak (G2-005), Ukrainian grid hit by winter strikes (LT-02); Kyiv offered a Black Sea ceasefire and would trade oil strikes inside an energy ceasefire (G4-013). Y2: a sectoral deal lets each leader show relief at home without conceding territory (ASSESSMENT; no verified precedent recorded in this edition — gap).
- N1: Russia wants oil included on its terms ("unrealistic", G4-013); Lavrov rejects pauses (G4-015). N2: Putin vowed retaliation for the Crimean Bridge (G1-019 context).
- One line: YES would raise Q-0157 modestly.
- **p = 0.22**, confidence low; new.

**Q-0019** EU Council adopts the 22nd sanctions package by 31.12.2026
- Y1: proposed 23.11 (G3-009); Interfax: adoption possible in December; the 17–18.12 European Council is a natural deadline. Y2: Hungary's new PM Magyar is less likely to block sanctions than his predecessor (G3-037 context).
- N1: the package is large (about 60 banks, energy services incl. refineries, Turkish and Indian firms; G3-009) and needs unanimity; Fico has held packages for weeks before (18th package: six vetoes before he relented on 17.07.2025; C-09). N2: Slovakia, Czechia and Hungary are already in a budget fight over the Ukraine loan (G3-037) and may link them; recent packages took about five weeks from proposal, which ends near 28.12 across the Christmas break.
- Min: formal Council adoption named "22nd package".
- **p = 0.25**, confidence low; previous 0.30 → down: the holdouts are now organised around the loan.

**Q-0071** EU legal act allowing use of Bank of Russia assets for Ukraine by 30.06.2027
- Y1: the Commission's loan papers say immobilised assets "may" be used if Russia does not pay (G3-036). Y2: the 2027 gap of 70 bn EUR (G3-036) keeps the assets on the table.
- N1: Belgium's legal risk and unanimity; the chosen design is EU borrowing repaid from reparations (G3-036). N2: even the borrowing route is blocked by three states (G3-037).
- **p = 0.08**, confidence medium; unchanged.

**Q-0118** Bank of Russia cuts at the 18.12.2026 meeting
- Y1: the Bank's 2027 average path of 12.5–13.5% (from 14.00%) implies cuts starting soon (G3-020 context, ed.03); growth about 1% and pressure from industry. Y2: the rouble is stable (82.27, G3-022) and the budget law keeps a 2.2% deficit for 2027.
- N1: inflation forecast for 2026 raised to 7.1–7.6% and "moderately tight" conditions for longer (ed.03 G3-018); December's spending bulge and the domestic fuel shortage (G2-005) add to prices. N2: reserves fell 24.9 bn in two weeks (G3-021) — the Bank's institutional caution favours waiting for the January data.
- Stmt: the Bank's guidance is a declared own policy path — usually followed within its range.
- **p = 0.22**, confidence low; previous 0.20.

**Q-0161 / Q-0162** SIPRI: Russia's 2026 military burden above 7.0% / 8.0% of GDP (LEVEL ladder)
- Central estimate: 7.0% (2025: 7.5%; the 2026 budget planned a small nominal cut in defence while nominal GDP grew about 7–8%; ASSESSMENT); error ±0.6 pp (SIPRI estimates for Russia are revised and partly imputed).
- Y: the 2026 federal deficit ran at 3.2% of GDP against a smaller plan (G3 block L) — overspending usually means defence. N: the Russian budget classifies a growing share of spending, and SIPRI's method may lag.
- Band: P(>7.0) ≈ 0.50; P(>8.0) ≈ 0.05; small upward adjustment for the overrun.
- **Q-0161 p = 0.52**, **Q-0162 p = 0.08**; confidence low; new. Monotonic.

**Q-0152** Date or venue for a US/RU/CN delegation meeting on nuclear risk or arms control, 02.12.2026–28.02.2027 (signpost of Q-0151)
- Y1: Trump wants an arms-control headline; the Shenzhen declaration pledged a dialogue (G1-039). Y2: Russia has an incentive after New START's expiry to show a bilateral channel; any two of the three count.
- N1: China's long refusal of trilateral arms control; N2: the President's attention goes to Iran and Congress; no follow-up statement by 01.12.
- One line: a date would lower Q-0151 slightly.
- **p = 0.30**, confidence low; new.

**Q-0151** Any nuclear explosive test 02.12.2026–31.12.2027 (tail)
- Reference: none since North Korea's sixth test (2017). Y1: Kim calls for tactical nuclear weapons and expands enrichment (G1-036). Y2: no arms-control limits came out of Shenzhen (G4-003 disputed reading) — the declaration binds nobody.
- N1: Kim's state visit to China (G4-005) — Beijing restrains its client; the Shenzhen declaration (G1-039). N2: the US and Russia gain nothing domestically from a test while summitry runs.
- **p = 0.06**, confidence low; new.

**Q-0184** ROK JCS or Japan MoD report a North Korean ICBM launch, 02.12.2026–28.02.2027 (signpost of Q-0151)
- Y1: tactical-nuclear rhetoric and enrichment expansion (G1-036) show a regime still signalling. Y2: a US–DPRK meeting did not happen (Q-0135 context), so Kim lacks a reason for restraint toward Washington. Launch frequency of past years not verified in this edition (gap) — weak lens.
- N1: Kim's announced state visit to China (G4-005) — a launch would embarrass the host; DIU reports a pause in arms to Russia (G1-031). N2: winter.
- **p = 0.10**, confidence low; new.

Batch 4 checked: Q-0121 ≤ Q-0158; Q-0110 ≤ Q-0157; ladder monotonic.

## Batch 5 — US Congress, fiscal calendar, Fed, US forces in Europe and Poland (15 questions)

**Q-0143** Lapse in appropriations beginning 12–31.12.2026
- Y1: Senate Democrats demand language barring funds for the Iran war; Thune calls it "not a realistic ask" (C-05); 60 votes needed with 53 Republicans (G3-040). Y2: Reps. Ansari and Khanna will oppose any package without the ban (G3-040); the Freedom Caucus wants cuts after a 1.99 trn deficit.
- N1: Jeffries floated a short extension into 2027 (C-05) — the obvious bargain: Democrats write the bills with their majorities from 03.01, so a holiday shutdown buys them nothing they will not have in three weeks. N2: Thune: a shutdown would be "a colossal mistake" (G3-040); lame-duck Republicans avoid a pre-Christmas lapse blamed on them.
- Expect: a CR text by early December — not found by 01.12 (NPR 30.11: less than two weeks left).
- Min: a lapse of hours over a weekend with OMB shutdown guidance.
- **p = 0.15**, confidence low; previous 0.25 → down: the incoming majority's leader proposed the short-CR exit.

**Q-0178** Lapse beginning 02.12.2026–28.02.2027 (signpost of Q-0176)
- Y1: if the December CR runs into late January or February, the next deadline falls under a Democratic Congress writing Iran-war restrictions into bills and a President who pledged to veto Democratic bills (G4-035) — a classic veto standoff. Y2: Q-0143 risk carries over.
- N1: a CR could run beyond 28.02 or to the full year. N2: both sides blame each other for shutdowns; new majorities often avoid an early one.
- One line: a lapse would add a small negative signal for Q-0176.
- **p = 0.38**, confidence low; new.

**Q-0109** FY2027 NDAA with a EUCOM troop floor enacted by 31.12.2026
- Y1: NDAAs are normally enacted in the second half of December, and the House bill carries the 76,000 floor (ed.02 note); Republican chairs want to finish before losing both chambers. Y2: informal conferences have produced December texts even when the Senate never passed its own bill.
- N1: the Senate never took up its bill — cloture on the motion to proceed failed 50–46 on 14.07 over Iran and the funding level (C-04); no compromise text found by 01.12 (C-04 negative check). N2: Democrats, who take both chambers on 03.01, gain by writing the bill themselves in January; the lame duck is crowded by the 11.12 funding fight over the same Iran money.
- Expect: an HASC–SASC compromise text by early December (last year 08.12) — none reported.
- Min: the President signs any FY2027 NDAA with a certification-style EUCOM floor by 31.12.
- **p = 0.25**, confidence low; previous 0.55 → down: the Senate stall and the incoming majority's incentive to wait.

**Q-0176** S&P, Moody's or Fitch downgrade of the US, 02.12.2026–31.12.2027
- Y1: deficit −8.5% of GDP and debt 126.8% (G3-044); October deficit 409 bn (G3-041); a Democratic Congress against a veto-wielding President means fiscal gridlock and shutdown risk. Y2: an open executive–Fed rift (G3-025) hurts institutional scores.
- N1: all three agencies already moved the US down one notch and S&P and Fitch affirmed with stable outlooks in 2026 (question notes) — a further cut usually follows a negative outlook first. N2: dollar's reserve role.
- **p = 0.12**, confidence low; new.

**Q-0177** FRED DGS10 > 5.25 on any day 02.12.2026–26.02.2027 (signpost of Q-0176)
- Central: 4.94 (27.11); window 4.85–5.15 in November.
- Band: +31 bp within three months; 10-year daily changes about 6–7 bp → three-month error about ±50 bp; touch rule about 0.5. Lens: a Fed hike lifts the short end more than the long end; shutdown fights and the deficit push the long end up.
- N: the 10-year fell 0.3 pp in late November despite hawkish Fed talk (G3-026).
- **p = 0.40**, confidence low; new.

**Q-0142** FOMC raises at the 08–09.12.2026 meeting
- Y1: Governors Waller (open to 50 bp), Cook (behind the curve) and Cleveland's Hammack lean to a hike (G3-024); PCE 3.8%, core 3.3%; two dissents for a hike in October. Y2: December is a projection meeting; Chair Warsh restated a 2% PCE target.
- N1: the Treasury Secretary publicly warns against overtightening and cites a stock sell-off (G3-025) — the President's camp leans on a chair it appointed. N2: the 10-year fell and oil fell a fifth; euro-area inflation is easing (LT-11).
- Stmt: Fed officials' remarks are declared policy leanings, which usually hold within six weeks unless data turn.
- **p = 0.62**, confidence medium; previous 0.60.

**Q-0122** Hegseth leaves office 18.11.2026–31.03.2027
- Y1: Republican Rep. Massie will force an impeachment vote unless Hegseth resigns; Sen. Tillis urged Trump to find a new chief; Jeffries: "he's got to go" (C-02); a Democratic House from 03.01 can impeach. Y2: post-midterm reshuffle under way (Miller replaced Wiles, ed.03 G4-034).
- N1: Trump repeatedly says Hegseth does "a very good job" (C-02); removal needs 67 senators. N2: a successor needs confirmation by a Democratic Senate from January, which makes a change costly for the President during the Iran war.
- **p = 0.25**, confidence low; previous 0.22 → up slightly: Republican defections on record.

**Q-0003** Announced cut of ≥ 10,000 US troops in Europe by 31.03.2027
- Y1: the posture review has five restructuring options (G1-025). Y2: Trump's stated aim of burden-shifting.
- N1: the planned move is about 5,000 from Germany to Poland — a move within Europe, which does not count (G1-025). N2: Trump says the Greenland deal changed his attitude toward European allies (G4-046), and a Democratic Congress from January resists cuts.
- **p = 0.07**, confidence medium; previous 0.10.

**Q-0144** Announced cut of ≥ 5,000 US troops in Europe, 18.11–31.12.2026
- N1: the review misses 01.12 and the NATO ministerial; officials cannot say whether a decision comes by the G20 (G1-025). N2: the reported plan relocates rather than cuts.
- Y1: a single White House announcement could package withdrawals (Romania brigade precedent).
- **p = 0.05**, confidence medium; previous 0.25 → down: the delay and the relocation design.

**Q-0182** On-record decision on US troop levels or basing in Europe, 02.12.2026–28.02.2027 (signpost of Q-0160)
- Y1: Polish ministers expect the decision "at the turn of 2026/2027" (G1-026); Trump and Nawrocki discussed stationing on 29.11 — both leaders gain at home from announcing a permanent presence. Y2: a relocation between countries counts.
- N1: the review already slipped once; anonymous briefings do not count. N2: holidays and the Congress change.
- One line: YES with a relocation would lower Q-0160; YES with a cut would raise it.
- **p = 0.50**, confidence low; new.

**Q-0160** Announced cut of ≥ 10,000 US troops in Europe, 02.12.2026–31.12.2027 (panel M)
- Y1: thirteen months and a President focused on burden-sharing; the 2027 NATO summit as a stage. Y2: Iran and Indo-Pacific demands on forces (one carrier moved back to the Pacific, G1-035).
- N1: Congress (statutory floor, new Democratic majorities) and the Poland move point to relocation; N2: Trump's softer line after Greenland (G4-046).
- **p = 0.22**, confidence low; new.

**Q-0114** Location of a new permanent US Army base in Poland officially named, by 31.03.2027
- Y1: negotiations with the Pentagon "finished", White House analysing (G1-026); Tusk's government and President Nawrocki both want credit before the 2027 election, and the Trump–Nawrocki channel is active. Y2: candidate cities were narrowed (ed.03).
- N1: the decision slipped to "the turn of the year"; a decision on "permanent presence" may come before any named site. N2: the format may be dispersed rather than one base.
- **p = 0.35**, confidence low; previous 0.45 → down for the slip.

**Q-0183** Same, 02.12.2026–28.02.2027 (signpost of Q-0160)
- As Q-0114 with one month less.
- **p = 0.28**, confidence low; new.

**Q-0012** US tariff under H.R. 5334 on a non-Russian country by 31.12.2026
- N1: third-country duties waived without expiry (EO 14436); N2: tariffs on fuel buyers would raise prices the President blames for the midterm loss. Y1: none new.
- **p = 0.02**, confidence medium; previous 0.03.

**Q-0015** US tariff on EU goods above the 15% ceiling, effective by 31.03.2027
- Y1: USTR proposed s.301 "overcapacity" duties of 15% for the EU, "up to 20%" (G3-001); final action "as early as January", so a 20% rate could take effect inside the window. Y2: the EU rejected the US case (G3-003) — a breakdown would move the rate up.
- N1: Greer: going beyond about 20% would be seen "as breaking our deal" and the base rate mirrors the 15% deal (G3-001); the s.301 duty is not additive to other duties. N2: procedure: comments, hearing, final determination — effective dates may slip past March.
- Min: a final s.301 action setting the EU rate above 15% with an effective date ≤ 31.03.2027.
- **p = 0.14**, confidence low; previous 0.06 → up: a legal vehicle now exists.

Batch 5 checked: Q-0143 ≤ Q-0178; Q-0144 implies Q-0182 (0.05 ≤ 0.50); Q-0183 ≤ Q-0114; Q-0003 ≤ Q-0160 for the common window.

## Batch 6 — US–China trade, technology, Taiwan, summits (19 questions)

Shared calendar: rare-earth and Affiliates-rule suspensions end 10.01.2027; Ga/Ge/Sb suspension ends 27.01.2027 (G2 block L); s.301 overcapacity final action "as early as January", China 20% rising to 40% "if talks fail" (G3-001); G20 Doral 14–15.12; China's Party Congress in the second half of 2027 (G4-038); Democratic Congress from 03.01.2027.

**Q-0077** Both governments announce a truce extension beyond 10.01.2027 (or a replacement deal) by 10.01.2027
- Y1: both sides renewed every instrument at or just before its date (MOFCOM No. 58 two days early; No. 59 signed four days before 27.11; G2-024). Y2: Trump needs farm sales and calm markets after the midterms; Beijing's growth slows to 4.5% (CN:ECO) — neither leader wants a January cliff.
- N1: Shenzhen produced no extension (G3-005); the s.301 proposal turns January into a bargaining deadline with a 40% threat (G3-001). N2: Beijing now prefers 60-day clocks (G2-024), and the US remote-access rule drew a conditional countermeasure threat (G2-030) — a short lapse used as leverage is plausible.
- Min: each side publishes any text moving its suspension past 10.01, even by weeks.
- **p = 0.65**, confidence medium; previous 0.75 → down: s.301 adds a reason to let dates slip into a January bargain.

**Q-0119** MOFCOM/GAC continue the rare-earth suspension beyond 10.01.2027 (or repeal) by 10.01.2027
- Y1: procedural habit of renewal shortly before expiry; the Ga/Ge/Sb renewal on 23.11 shows the pattern held after the US chip rule. Y2: China welcomes EU delistings and assesses EU firms' delisting requests (G3-011) — it uses minerals for bargaining, not rupture.
- N1: a deliberate lapse as an answer to s.301 final action. N2: the April-2025 licensing of seven rare earths stays anyway, so a lapse costs Beijing little.
- **p = 0.70**, confidence medium; previous 0.75.

**Q-0147** BIS extends the Affiliates-rule suspension beyond 10.01.2027 (or rescinds) by 10.01.2027
- Y1: the US committed to keep it suspended with the truce, and the last extension came on the deadline date (FR 2026-22793). Y2: White House control over Commerce in a truce month.
- N1: BIS is in a hawkish phase (remote-access rule, diversion listings; G2-029); a lapse is the default if no one acts. N2: a Democratic Congress from 03.01 pushes against concessions to China.
- **p = 0.63**, confidence medium; previous 0.70.

**Q-0180** MOFCOM extends the Ga/Ge/Sb paragraph-2 suspension beyond 27.01.2027 (or repeals) by 27.01.2027 (signpost of Q-0179)
- Y1: two renewals so far, each just before the date. Y2: Beijing's broker role after Shenzhen.
- N1: if January's s.301 decision goes to 40%, this is the first lever China would keep loaded. N2: the 60-day length signals conditionality.
- One line: a renewal is weak positive evidence for a Xi visit (Q-0179).
- **p = 0.65**, confidence medium; new.

**Q-0108** Both put 30-for-30 reduced tariffs into effect by 31.12.2026
- Y1: MOFCOM urges early implementation (G3-002) and the s.301 proposal exempts the arrangement's goods (G3-001), signalling US intent. Y2: none.
- N1: not implemented by 26.11 (CGTN, G3-005); US procedure needs a Federal Register/HTS notice and likely comment. N2: four weeks.
- **p = 0.08**, confidence medium; previous 0.10.

**Q-0023** MOFCOM lists a US entity (export-control or unreliable-entity list), 24.09–31.12.2026
- Y1: MOFCOM threatened countermeasures "if the US persists" (G2-030); s.301 proposal (G3-002). Y2: Huawei conviction (G2-032).
- N1: China answered with new item controls (UAV parts, legged robots; G2-025, G2-026), not listings — the calibrated repertoire (actor model CN). N2: no DSCA Taiwan notification, the usual trigger; G20 meeting with Trump on 14–15.12.
- **p = 0.10**, confidence medium; previous 0.15.

**Q-0167** BIS rule adding ≥ 5 PRC/HK entities, 02.12.2026–28.02.2027 (trigger of Q-0168)
- Y1: BIS hawks act (remote-access rule, diversion listings); a lapse of the truce on 10.01 would free Commerce. Y2: Democratic Congress pressure from January.
- N1: the latest listing (7 entities) deliberately avoided the PRC (G2-029) — the White House keeps China off lists during the truce. N2: three months mostly inside the truce.
- **p = 0.25**, confidence low; new.

**Q-0168** CONDITIONAL — given such a BIS rule (Q-0167), MOFCOM lists ≥ 1 US entity within 30 days
- Y1: actor model CN: mirror with calibrated counter-measures; MOFCOM's conditional threat of 17.11 (G2-030) names exactly this case. Y2: a listing of five PRC entities would signal the end of the truce, removing Beijing's reason for restraint.
- N1: Beijing's revealed preference in the window was new item controls, not entity listings (G2-025, G2-026). N2: a 30-day window; MOFCOM often answers with statements first.
- **p = 0.50**, confidence low; new.

**Q-0024** US permits Blackwell exports to the PRC by 31.12.2026
- N1: the Nvidia affair and the remote-access rule (G2-029, G2-031); bipartisan cost. N2: four weeks. Y1: a G20 trade-off. 
- **p = 0.03**, confidence medium; previous 0.06.

**Q-0069** DSCA notifications ≥ 1 bn USD for Taiwan by 31.12.2026
- N1: the package is a "negotiating chip" (ed.03 G1-043) before the G20 and the January cliff. Y1: Congress pressure.
- **p = 0.04**, confidence medium; previous 0.05.

**Q-0005** Named PLA exercise around Taiwan by 31.03.2027
- Y1: DPP gains in the 28.11 local elections followed by a CCG patrol and landing-bridge drills (G1-033, G1-034) — Beijing signals displeasure; the window includes Q1 2027 after the truce dates. Y2: before a Party Congress, Xi needs to look firm on Taiwan.
- N1: the truce and summit calendar (G20, possible Xi visit to the US) reward restraint; N2: pressure is on the coast-guard track, below a named exercise (03_analysis B). Frequency of named drills in past years not verified in this edition (gap).
- **p = 0.28**, confidence low; previous 0.30.

**Q-0154** Named PLA exercise 02.12.2026–28.02.2027 (signpost of Q-0153)
- As Q-0005 with one month less. One line: a named drill raises Q-0153 only slightly; the blockade step is a different decision.
- **p = 0.22**, confidence low; new.

**Q-0185** MND daily count ≥ 60 PLA aircraft, 02.12.2026–28.02.2027 (signpost of Q-0153)
- Y1: a named exercise would almost certainly exceed 60. Y2: large "joint combat readiness patrols" without a name.
- N1: record high in the series 49 (02.11.2026). N2: restraint around the G20.
- **p = 0.24**, confidence low; new.

**Q-0153** PRC blockade/quarantine of Taiwan, 02.12.2026–31.12.2027 (tail)
- Y1: CCG patrols east of Taiwan (G1-033) rehearse the coast-guard route. Y2: Party Congress year.
- N1: a quarantine would end the trade truce and chip access China needs (CN:TEC); N2: Xi's economy (growth 4.5%, debt >100% of GDP) cannot absorb sanctions.
- **p = 0.04**, confidence low; new. Not at the floor: the coast-guard path makes a limited inspection regime a real option.

**Q-0112** Fed restricts HKMA's FIMA access by 31.03.2027
- N1: Fed independence and the truce. Y1: Democratic Congress letters.
- **p = 0.03**, confidence medium; unchanged.

**Q-0018** OFAC lists a mainland PRC bank for Iran/Russia by 31.03.2027
- Y1: OFAC's Iran shadow-banking action of 23.11 listed a Hong Kong entity (G3-012) — the network reaches Chinese finance. Y2: if the truce lapses in January, Treasury is freer.
- N1: Treasury spared mainland banks during the truce. N2: Bessent's focus is UAE exchange houses (G3-012).
- **p = 0.07**, confidence medium; previous 0.06.

**Q-0179** Xi state/official visit to the US, 02.12.2026–31.12.2027 (M)
- Y1: Trump hosted at Shenzhen by Xi in person (G4-001); a reciprocal visit is the natural next step and Trump wants it. Y2: the G20 at Doral (14–15.12) is a further leader-level contact point (Xi's attendance not verified — gap; it would not count).
- N1: before the Party Congress Xi avoids a trip that could expose him to humiliation by a hostile Democratic Congress. N2: the s.301 and chip disputes may sour 2027.
- **p = 0.33**, confidence low; new.

**Q-0181** Dates of a Xi visit announced, 02.12.2026–28.02.2027 (signpost of Q-0179)
- N1: no visit announced to the cutoff; January is a bargaining month. Y1: an announcement around a leader call or the G20.
- **p = 0.08**, confidence low; new.

**Q-0120** New MOFCOM mineral control or early end of a suspension, 18.11–31.12.2026
- Y1: MOFCOM keeps adding item controls (UAV parts, robots). Y2: s.301.
- N1: no mineral control in the window; a mineral move would break the truce before the G20 (G2-025, G2-026). 
- **p = 0.06**, confidence medium; previous 0.12.

Batch 6 checked: Q-0154 ≤ Q-0005; Q-0181 ≤ Q-0179 plausibility; Q-0077 below both single-side measures.

## Batch 7 — European and Polish rates and the zloty, food prices, governments and transitions elsewhere (16 questions)

**Q-0016** MPC changes the NBP reference rate, 24.09–31.12.2026
- Only the 01–02.12 meeting remains; its decision is after the cutoff and not used.
- Y1: November CPI fell to 3.1% (−0.2% m/m; G3-030), real rate positive. Y2: GDP growth slows from 3.4% (2026) to 2.5% (2027, IMF; G3-044).
- N1: the zloty weakened 1.6% in the window (G3-032) and CPN fuel caps may end on 31.12, which would lift January CPI — this MPC waits for such events. N2: the NBP is in open conflict with the government over the Tribunal's accounts (G3-033) — a cut would read as a gift to the government before the budget; Glapiński warned of higher 2027 inflation.
- **p = 0.07**, confidence medium; previous 0.10.

**Q-0017** ECB raises the deposit rate at the 17.12.2026 meeting
- Y1: HICP still 3.7% in November (LT-11). Y2: staff projections at a projection meeting.
- N1: flash fell from 4.0% to 3.7% and core from 2.6% to 2.4% (LT-11); October hold. N2: the incoming President de Cos is counted among the doves and Lagarde, leaving 07.02, has no reason to open a cycle her successor may reverse (G3-028).
- **p = 0.10**, confidence medium; previous 0.35 → down: the November flash fell on both headline and core.

**Q-0145** Euro-area HICP flash for November ≥ 4.0%
- The flash published 01.12 is 3.7% (LT-11, CNBC citing Eurostat; Eurostat release not read directly). Only a misreport could make YES.
- **p = 0.01**, confidence high; previous 0.25.

**Q-0070** Fitch or S&P downgrades Poland below A− by 31.03.2027
- Y1: Fitch's negative outlook dates from 05.09.2025 and was kept on 21.08.2026 for "the absence of a credible fiscal consolidation plan … and risks of pre-election fiscal easing" (C-03); the 2027 bill plans a deficit of about 7.1% of GDP against Fitch's 6.2% forecast (C-03, G3 block L), and Fitch's next scheduled review falls in the window (ASSESSMENT from its six-month cycle: about February 2027). Y2: S&P moved to negative on 06.11 (G3 block L) and the President–government conflict now runs through the central bank (G3-033, G4-041).
- N1: agencies often extend a negative outlook through an election period; growth 3.4% (G3-044) and liquidity of about 200 bn PLN (G3-034) support the credit. N2: S&P's next review probably falls after March.
- **p = 0.35**, confidence low; previous 0.35 — unchanged: the deficit gap pushes up, the S&P timing pulls down.

**Q-0173 / Q-0174 / Q-0175** EUR/PLN (NBP table A) on 31.03.2027 above 4.40 / 4.50 / 4.60 (LEVEL ladder)
- Latest 4.4732 (30.11); window 4.4032–4.4809 (G3-032).
- Central estimate 4.47 (no drift named strongly enough). Error over four months ±0.14 (about 5% annual volatility).
- Y (higher rungs): a Fitch downgrade (Q-0070), the President–government conflict in an election year, dollar strength (G3-026). N: the MPC holds at 3.75% while the ECB may ease under de Cos — the rate gap supports the zloty; foreign investors bought 10.3 bn PLN of bonds in October (G3-034).
- Band: P(>4.40) ≈ 0.69; P(>4.50) ≈ 0.42; P(>4.60) ≈ 0.18.
- **Q-0173 p = 0.68**, **Q-0174 p = 0.42**, **Q-0175 p = 0.18**; confidence low; new. Monotonic.

**Q-0128** FFPI for November 2026 below 133.9
- Y1: crude fell about 18% in November (G2-001), weighing on vegetable oils through biodiesel; cereals and dairy were falling in October. Y2: weak demand.
- N1: sugar rose 6.6% m/m in October and fertiliser costs are up (ed.03 G2-025); Hormuz keeps fertiliser tight. N2: meat and dairy sub-indices can offset a fall in oils (no November sub-index read — gap). (The stronger dollar, G3-026, points to YES.)
- Weak lens.
- **p = 0.62**, confidence low; previous 0.60.

**Q-0163 / Q-0164** FFPI for February 2027 above 130.0 / 140.0 (LEVEL ladder)
- Central estimate 131.5 (133.9 in October with a likely small fall in November); error over four months ±4.5.
- Y: fertiliser supply through Hormuz, famine hot spots (G2-020), El Niño risk. N: lower energy prices and a strong dollar.
- Band: P(>130) ≈ 0.63; P(>140) ≈ 0.03 → 0.05 for fat tails.
- **Q-0163 p = 0.62**, **Q-0164 p = 0.05**; confidence low; new. Monotonic.

**Q-0034** Venezuela sets a presidential election date by 31.03.2027
- Y1: the sequence is TSJ → CNE → calendar; Rubio said the electoral authorities must be replaced (C-10) and the National Assembly announced repeal of the opposition-ban law (G4-052); the US–Venezuela military agreement (G4-051) raises US leverage. Y2: Rodríguez promised elections "with a renewed electoral authority" (29.10, search lead).
- N1: Rodríguez benefits from delay; no new CNE found by 01.12 although one had been expected "before December" (C-10). N2: a CNE schedule usually follows months after appointment.
- **p = 0.28**, confidence low; previous 0.38 → down: the CNE step has slipped.

**Q-0035** Goïta ceases to hold power by 31.03.2027
- Y1: JNIM began a blockade of Tonka near Timbuktu; FLA–JNIM alliance (G4-050). Y2: fuel shortages are the classic path to a palace coup.
- N1: no report of unrest in Bamako; Africa Corps support. N2: Algeria refuses mediation, which removes a soft exit but not the junta.
- **p = 0.06**, confidence low; previous 0.07.

**Q-0072** Armenia and Azerbaijan sign the peace treaty by 30.06.2027
- Y1: draft constitution published 23.11 — the step Baku demands (G4-036); Pashinyan links signature to the new constitution. Y2: Moscow's pressure on Yerevan (EU vs EAEU) pushes Pashinyan toward closing the Azerbaijani file.
- N1: a referendum date is not set and Pashinyan says he would resign and call elections if it is not held (G4-036) — the sequence probably runs past June. N2: a referendum defeat would block signature.
- **p = 0.12**, confidence low; previous 0.10.

**Q-0111** US–Denmark–Greenland defence agreement in force by 30.06.2027
- Y1: the Folketing ratified 109–0 on 19.11 (G4-045) after Greenland's approval; entry into force needs only a Danish note. Y2: Copenhagen wants the investment-screening clauses in force and to close the file with Trump.
- N1: Trump's "we got Greenland" remark and the Danish rebuttal (G4-046) could make Copenhagen hold the note as leverage. N2: none procedural.
- **p = 0.88**, confidence medium; previous 0.85.

**Q-0123** Serbia's Assembly elects a PM and government, 18.11–31.12.2026
- Y1: the Student List holds a majority alone (G4-034 context) and the likely PM has been named in press (Srđanović; C-06). Y2: the 90-day clock started 17.11.
- N1: no PM candidate named by 27.11 (G4-034); a presidential election on 27.12 with candidacies due 06.12 absorbs the movement; the legal limit runs to mid-February. N2: a new movement without a cadre of ministers.
- **p = 0.15**, confidence low; previous 0.35 → down: the presidential campaign now fills December.

**Q-0125** ACP puts more than 34 daily booking slots in force, 18.11–31.12.2026
- Y1: the ACP raised slots 33 → 34 on 09.11 citing improving lake levels and favourable hydrological forecasts (C-07); December is the end of the rainy season, when Gatún is fullest. Y2: revenue incentive and demand from route shifts away from the Middle East.
- N1: the authority restores slots stepwise and cautiously before the dry season (January–April). N2: no December advisory found by the cutoff.
- **p = 0.33**, confidence low; previous 0.25 → up: the 09.11 advisory cited favourable forecasts.

Batch 7 checked: ladders monotonic; Q-0145 left above the floor only by one point for the unread primary release.

## Additional facts (lens C, all dated on or before INFO_CUTOFF; searches run 02.12.2026)

| ID | date | actor | action | target | vector | region | status | publisher | URL | rating | persp. | PIR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C-01 | 18.11.2026 | Poland (Finance Minister Andrzej Domański, on TVN24) | No final decision yet on continuing the CPN fuel package beyond 31.12.2026; the package costs 1.6 bn PLN a month; the government weighs keeping it fully or partially; decision expected within weeks | fuel prices | ENE/FIN | Poland | DECL | Super Biznes (se.pl) | https://superbiz.se.pl/wiadomosci/cpn-zostanie-przedluzony-na-2027-rok-domanski-ujawnia-kiedy-zapadnie-decyzja-aa-RBQK-zaCp-j56p.html | B/2 | A | PIR-3, PIR-6 |
| C-02 | 05.11.2026 (and earlier November reports) | USA (Rep. Thomas Massie, R; House Minority Leader Jeffries; Sen. Tillis; President Trump) | Massie will push an impeachment vote on Hegseth unless he resigns; Jeffries: Hegseth should go; Tillis urged Trump to find a new Pentagon chief after Army Secretary Driscoll resigned; Trump says Hegseth does a "very good job" | Hegseth | DOM | USA | DECL | Stars and Stripes; Newsweek (search summaries, pages not opened) | https://www.stripes.com/theaters/us/2026-11-05/hegseth-could-face-impeachment-massie-23371684.html ; https://newsweek.com/jeffries-backs-republican-led-hegseth-impeachment-effort-hes-got-to-go-12683483 | C/3 | W | PIR-2, PIR-7 |
| C-03 | 21.08.2026 (outlook negative since 05.09.2025) | Fitch Ratings; Poland (Ministry of Finance notice) | Fitch affirmed Poland at A− with a negative outlook, citing the absence of a credible fiscal consolidation plan, domestic political challenges and risks of pre-election fiscal easing; Fitch forecasts a deficit of 6.5% (2026) and 6.2% of GDP (2027) | Poland | FIN | Poland | DONE | gov.pl (Ministry of Finance); The Star (Reuters) 08.09.2025 | https://www.gov.pl/web/finance/fitch-rating-agency-affirmed-polands-credit-rating12 ; https://www.thestar.com.my/business/business-news/2025/09/08/fitch-cuts-poland-credit-outlook-warns-of-risks | B/2 (search summaries; exact gov.pl notice not opened) | A (MF), T (The Star) | PIR-6 |
| C-04 | 14.07.2026; 22.07.2026; status 01.09.2026 | US Congress (Senate; House) | Senate cloture on the motion to proceed to the FY2027 NDAA failed 50–46 (Democrats cited Iran and the funding level); House passed H.R. 8800 on 22.07; no Senate passage. Negative check: web searches on 02.12.2026 found no House–Senate compromise text for the FY2027 NDAA up to the cutoff | FY2027 NDAA | DOM/MIL | USA | DONE / negative check | CRS IN12704 via EveryCRSReport; Air & Space Forces Magazine; search pages | https://www.everycrsreport.com/files/2026-09-01_IN12704_5febe81defbc4a83dad47a95acd74ace07d6be21.html ; https://www.airandspaceforces.com/house-passes-2027-ndaa-reconciliation-package/ | B/2 | W | PIR-2 |
| C-05 | 12.11.2026 | US Senate Democrats (Van Hollen, Sanders, Bennet, Duckworth); Majority Leader Thune; Rep. Jeffries | Democrats: a short-term funding bill "must include language" restricting funds for the war against Iran; Thune: "That's not a realistic ask"; Jeffries floated a short-term extension into 2027 (search summary) | federal funding | FIN/DOM | USA | DECL | Tennessee Lookout (States Newsroom) | https://tennesseelookout.com/2026/11/12/repub/us-senators-demand-end-to-iran-war-funding-in-bill-averting-shutdown/ | B/2 | W | PIR-6, PIR-7 |
| C-06 | 26.10.2026 | Serbia (Student List) | Ilija Srdanović named by Al Jazeera as the most likely PM; the movement had not formally announced its choice | Serbian government | DOM | Serbia | DECL (press assessment) | Al Jazeera | https://www.aljazeera.com/news/2026/10/26/serbia-after-vucic-who-will-be-pm-and-when-will-a-government-be-formed | B/3 | T | PIR-7 |
| C-07 | 09.11.2026 | Panama Canal Authority | Advisory: daily transit slots raised to 34 (24 Panamax, 10 Neopanamax), citing improving lake levels, favourable hydrological forecasts and water-saving measures. Negative check: no later ACP slot advisory found (search 02.12.2026) | shipping | INF | Panama | DONE | pancanal.com; Seatrade Maritime | https://pancanal.com/en/panama-canal-announces-increase-in-draft-and-daily-transit/ ; https://www.seatrade-maritime.com/maritime-transportation/panama-canal-increases-capacity-to-34-daily-slots | A/2 | A (ACP), T | PIR-3 |
| C-08 | 31.12.2025 (report 26.07.2026) | Finland (police) | Cargo ship Fitburg, from St Petersburg, detained after a subsea cable in the Gulf of Finland was damaged; police: anchor dragged for tens of kilometres; reports count at least ten Baltic cables damaged since 2023 | Baltic cable | INF | Baltic | DONE | The Moscow Times | https://www.themoscowtimes.com/2026/07/26/vessel-coming-from-russia-dragged-anchor-before-subsea-cable-damaged-finnish-police | B/2 | W | PIR-1, PIR-3 |
| C-09 | 17.07.2025 | Slovakia (PM Fico) | Slovakia ready to approve the 18th EU sanctions package after vetoing it six times | EU sanctions | FIN | EU | DECL | Yahoo News (Reuters relay) | https://www.yahoo.com/news/slovakia-agrees-approve-eus-18th-223031063.html | B/2 | W | PIR-1 |
| C-10 | 06.11.2026; 07.08.2026 | USA (Secretary Rubio, NYT interview); Venezuela (opposition deputy Dinorah Figuera) | Rubio: talks must move toward replacing Venezuela's electoral authorities; Figuera (August) expected a new CNE before December 2026 | Venezuelan CNE | DOM | Venezuela | DECL | La Patilla | https://lapatilla.com/2026/11/06/rubio-revelo-el-proximo-movimiento-de-la-an-de-2015-y-el-regimen-de-delcy-para-cambiar-el-cne/ ; https://lapatilla.com/2026/08/07/dinorah-figuera-revelo-cuando-espera-tener-listo-el-nuevo-cne/ | C/3 (search summaries) | A (Venezuelan outlet), W (Rubio) | PIR-7 |

Further negative checks (search pages, 02.12.2026): no report of member-state positions on the 22nd sanctions package (Q-0019); no analysts' poll for the Bank of Russia's 18.12 meeting (Q-0118); no date of the December 2026 infringement package (Q-0107); no confidence-vote date for an Eisenkot government (Q-0146). Searches used: 15 web searches and 2 fetches (one unreadable PDF). Post-cutoff facts seen: 0.

## Summary table (lens C, edition 04; previous = lens C, edition 03)

| Q | p | conf. | prev. | Q | p | conf. | prev. |
|---|---|---|---|---|---|---|---|
| Q-0001 | 0.02 | medium | 0.02 | Q-0144 | 0.05 | medium | 0.25 |
| Q-0002 | 0.05 | low | 0.06 | Q-0145 | 0.01 | high | 0.25 |
| Q-0003 | 0.07 | medium | 0.10 | Q-0146 | 0.60 | low | 0.40 |
| Q-0005 | 0.28 | low | 0.30 | Q-0147 | 0.63 | medium | 0.70 |
| Q-0007 | 0.02 | medium | 0.04 | Q-0148 | 0.55 | low | 0.45 |
| Q-0008 | 0.20 | low | 0.15 | Q-0149 | 0.15 | low | 0.30 |
| Q-0010 | 0.75 | medium | 0.40 | Q-0150 | 0.58 | low | 0.70 |
| Q-0012 | 0.02 | medium | 0.03 | Q-0151 | 0.06 | low | new |
| Q-0015 | 0.14 | low | 0.06 | Q-0152 | 0.30 | low | new |
| Q-0016 | 0.07 | medium | 0.10 | Q-0153 | 0.04 | low | new |
| Q-0017 | 0.10 | medium | 0.35 | Q-0154 | 0.22 | low | new |
| Q-0018 | 0.07 | medium | 0.06 | Q-0155 | 0.02 | low | new |
| Q-0019 | 0.25 | low | 0.30 | Q-0156 | 0.11 | low | new |
| Q-0023 | 0.10 | medium | 0.15 | Q-0157 | 0.20 | low | new |
| Q-0024 | 0.03 | medium | 0.06 | Q-0158 | 0.60 | low | new |
| Q-0027 | 0.05 | medium | 0.08 | Q-0159 | 0.22 | low | new |
| Q-0028 | 0.03 | medium | 0.05 | Q-0160 | 0.22 | low | new |
| Q-0032 | 0.06 | low | 0.10 | Q-0161 | 0.52 | low | new |
| Q-0034 | 0.28 | low | 0.38 | Q-0162 | 0.08 | low | new |
| Q-0035 | 0.06 | low | 0.07 | Q-0163 | 0.62 | low | new |
| Q-0036 | 0.01 | high | 0.02 | Q-0164 | 0.05 | low | new |
| Q-0038 | 0.03 | medium | 0.04 | Q-0165 | 0.65 | medium | new |
| Q-0040 | 0.60 | low | 0.55 | Q-0166 | 0.10 | medium | new |
| Q-0068 | 0.06 | medium | 0.10 | Q-0167 | 0.25 | low | new |
| Q-0069 | 0.04 | medium | 0.05 | Q-0168 | 0.50 | low | new |
| Q-0070 | 0.35 | low | 0.35 | Q-0169 | 0.22 | low | new |
| Q-0071 | 0.08 | medium | 0.08 | Q-0170 | 0.73 | low | new |
| Q-0072 | 0.12 | low | 0.10 | Q-0171 | 0.43 | low | new |
| Q-0073 | 0.03 | medium | 0.04 | Q-0172 | 0.19 | low | new |
| Q-0077 | 0.65 | medium | 0.75 | Q-0173 | 0.68 | low | new |
| Q-0096 | 0.03 | medium | 0.05 | Q-0174 | 0.42 | low | new |
| Q-0103 | 0.11 | low | 0.18 | Q-0175 | 0.18 | low | new |
| Q-0106 | 0.02 | medium | 0.04 | Q-0176 | 0.12 | low | new |
| Q-0107 | 0.06 | medium | 0.12 | Q-0177 | 0.40 | low | new |
| Q-0108 | 0.08 | medium | 0.10 | Q-0178 | 0.38 | low | new |
| Q-0109 | 0.25 | low | 0.55 | Q-0179 | 0.33 | low | new |
| Q-0110 | 0.10 | medium | 0.09 | Q-0180 | 0.65 | medium | new |
| Q-0111 | 0.88 | medium | 0.85 | Q-0181 | 0.08 | low | new |
| Q-0112 | 0.03 | medium | 0.03 | Q-0182 | 0.50 | low | new |
| Q-0113 | 0.10 | low | 0.15 | Q-0183 | 0.28 | low | new |
| Q-0114 | 0.35 | low | 0.45 | Q-0184 | 0.10 | low | new |
| Q-0115 | 0.28 | low | 0.22 | Q-0185 | 0.24 | low | new |
| Q-0117 | 0.28 | low | 0.30 | Q-0186 | 0.09 | low | new |
| Q-0118 | 0.22 | low | 0.20 | Q-0121 | 0.33 | low | 0.55 |
| Q-0119 | 0.70 | medium | 0.75 | Q-0122 | 0.25 | low | 0.22 |
| Q-0120 | 0.06 | medium | 0.12 | Q-0123 | 0.15 | low | 0.35 |
| Q-0124 | 0.05 | medium | 0.12 | Q-0125 | 0.33 | low | 0.25 |
| Q-0126 | 0.80 | medium | 0.50 | Q-0128 | 0.62 | low | 0.60 |
| Q-0140 | 0.35 | low | 0.55 | Q-0141 | 0.04 | medium | 0.08 |
| Q-0142 | 0.62 | medium | 0.60 | Q-0143 | 0.15 | low | 0.25 |

100 ACTIVE questions, 100 forecasts. Ladders monotonic (Q-0161/0162, Q-0163/0164, Q-0170–0172, Q-0173–0175). Signposts consistent with their long questions (Q-0152/0184 → Q-0151; Q-0154/0185 → Q-0153; Q-0156/0186 → Q-0155; Q-0158/0159 → Q-0157; Q-0182/0183 → Q-0160; Q-0177/0178 → Q-0176; Q-0180/0181 → Q-0179). Rows: `04_rows_C.csv`.
