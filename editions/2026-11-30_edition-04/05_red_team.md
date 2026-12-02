# Stage 05 — Red team (edition 04, state 30.11.2026)

Input: `03_analysis.md` (INFO_CUTOFF 01.12.2026 16:15 CET = 15:15 UTC), `04_forecasts_A.md`, `04_forecasts_B.md`, `04_forecasts_C.md` and the row files `04_rows_A.csv`, `04_rows_B.csv`, `04_rows_C.csv` (including the lens fact records A-01 – A-07, B-01 – B-03, C-01 – C-10), `05_coherence.md` (task 0), `02_facts/G1–G4.md`, `03W_world_model.md`, `world_model/` (chains, actor models, ledger), `registry/questions.csv` (100 ACTIVE), `registry/question_meta.csv`, `registry/relations.csv` (16 relations). Registry check: `pipeline.py lens-rows` gives 100 edition-04 rows for each of A, B and C, equal in number to the row files. Shadow runs B2 and QNT were not read (task 0). No file of stage 06, no `07_annex_benchmarks.md`, `registry/benchmarks.csv`, `reviews/learning/`, `social/`, `docs/data/` or `docs/briefs/` was opened; no forecasting service or prediction market was visited.
Stage run on 02.12.2026 from 14:42 (CET), AUTO mode (autopilot), model claude-opus-5-5. Methodology v1.1 (first v1.1 edition).
Verification: 1 page fetch (CNBC 01.12.2026, the source of LT-11) — new record RT-01 (§8). No web search. Harvested dataset rows read for EU gas storage (AGSI+). Post-cutoff facts seen: 1 (AGSI+ EU fill for gas day 30.11, fetched by the harvester at 19:53 UTC on 01.12 — after the cutoff; not used).
Role: refute, not confirm. Adjustments only with specific evidence or a logical error; limit ±0.15 per question (methodology v1.0 §5, kept by v1.1 §6).
Convention: AGG = mean of A, B, C (3 decimals); AGG_RT = AGG + proposed adjustment, rounded to 0.01. Without an adjustment AGG_RT = AGG (decided in stage 06). Labels from 03: KA# key assumptions (§1.3), H# ACH hypotheses (§1.4), I# indicators (§1.5), LT-# §1.7 records; CH-### chains.

---

## 0. Coherence check (framework 1.9, WP-12)

`python3 tools/coherence.py 04 --out 05_coherence.md`: 16 relations in `registry/relations.csv`, all 16 with both questions forecast in this edition, **0 violated** (3 `higher_threshold` ladders + 2 more ladders, 3 `conditional_on`, 2 `same_event_later_deadline`, 5 `implies`). No logic adjustment follows from task 0.

Relations reviewed for soundness: all 16 look right. Two relations that are not in the registry but hold in substance were checked by hand (§2.3); neither is violated by more than rounding.

---

## 1. Ten weakest points of the analysis

| # | Weak point (type) | Evidence or argument | Impact on questions |
|---|---|---|---|
| 1 | **Monetary policy framed by the HICP flash alone — an omitted fact** (overreaction to a headline) | §F and I26 read the November flash (4.0 → 3.7%, LT-11) as "the inflation impulse from energy is peaking"; the analysis never states that the ECB is in a hiking cycle — +25 bp in June and September, hold in October, deposit 2.50% (G3-027), and that 17.12 is a projection meeting, the type of meeting at which both 2026 hikes came. A Reuters poll of 10–12.11 had all 71 economists expecting a hike to 2.75% in December (B-02), and the CNBC report of the flash itself (01.12, before the cutoff) says money markets still expected a December hike and quotes an economist that "the risks remain firmly on the upside" (RT-01). Lenses A and C cut to 0.12 / 0.10 on the flash; C's rationale says an outgoing President has no reason "to open a hiking cycle" — the cycle is already open (G3-027). | Q-0017 (adjusted, §3); Q-0174/Q-0175 (rate gap argument of C) — no adjustment |
| 2 | **Hormuz mining picture rests on one side** (one-sided sources) | Every mine claim (G1-003, LT-06) is IRGC-sourced, names no vessel; UKMTO speaks of projectiles and CENTCOM of clear main lanes (G1-010). §C nonetheless reads the strait as shut by "the US blockade" plus Iranian threat; the AIS count (2.7/day) is the only measured series and US-escorted traffic is AIS-dark (G1-002). The level of physical risk is therefore unknown, not high. | Q-0036, Q-0124 (direction unaffected — AIS series measured); Q-0170–Q-0172 (oil ladder); no adjustment — no counter-evidence that moves a number |
| 3 | **Trump's 01.12 remark treated as a policy change** (overreaction to a headline) | LT-08 ("not looking for an agreement") is a statement, as the analysis itself notes in §A, yet KA1 and ACH 1 weigh it as the decisive item against H2. The same day Qatar was reported working to revive talks (LT-08 note); in late November the US still stated a wish for a "permanent deal" (CH-004, 04/G4-017). The stated aim moved from a deal to "no agreement" within days; it can move back as fast. | Q-0028, Q-0038, Q-0141 — all lenses cut further on LT-08; AGG already 0.03–0.05, so the effect is small; no adjustment |
| 4 | **KA7 rests on Polish statements only** (one-sided sources, assumption without evidence) | That the posture decision "comes and does not reduce forces in Poland" is supported by Deputy Minister Zalewski and Kosiniak-Kamysz (G1-026); the US side has only the mission's note that the review missed 01.12 and five Pentagon restructuring options (G1-025), and Zalewski denies a Bloomberg-reported delay — a denial is a fact about a statement. No US official has said what the decision contains. | Q-0182 (0.533), Q-0183, Q-0114 — the lenses rely on the same Polish sourcing; no counter-evidence, no adjustment; flagged for stage 07 wording |
| 5 | **Omitted actor: Israel has no actor model, North Korea none either** (omitted actors) | `actor_models.md` covers 13 ledger actors; Q-0169 is a CONDITIONAL whose responding actor is IL, and lens A says it "relies on the IL actor-model claim" — that claim exists only as the `expected_next` text of CH-005, which covers the period *before* the confidence vote, not after it. Q-0151/Q-0184 depend on DPRK behaviour, with no model. | Q-0169 (spread 0.13; no adjustment — no model to test against); report to stage W (§5a) |
| 6 | **Arab-party support assumed to constrain an Israeli strike** (assumption without evidence) | §E: "such support would constrain strike decisions" — no source; the Change bloc includes parties led by Bennett and Lieberman (LT-09), whose record on Iran is not dovish; the only evidence on Israeli intent in the window is a single anonymous official via a headline (LT-10, C/3). Lens C uses the constraint argument for its 0.22. | Q-0169, Q-0140 — evidence thin on both sides; no adjustment |
| 7 | **Russia's economic strain read as pressure toward a ceasefire** (mirror-imaging, flagged in §1.6 but still used) | §1.6 itself warns that the Kremlin absorbs costs, and KA8 holds; yet ACH 2 marks the fuel deficit as consistent with H2, and lenses A/C cite refining losses and reserves as arguments for Q-0159/Q-0157. The only Russian statement on sequencing is Lavrov's "no pause in fighting during talks" (G4-015); no Russian official links fuel or reserves to talks. | Q-0159 (0.18), Q-0157 (0.177), Q-0110 — no adjustment (B's base rate already pulls down) |
| 8 | **Front balance in Ukraine has no third-party measure** (one-sided sources, standing gap since edition 02) | G1-032 is DISP; ISW's net Russian gain of 117 km² Jan–Oct (cited by C) is one Western estimate; no Russian MoD territorial claim set against it. All D1 questions (Q-0001, Q-0073, Q-0113) point to "no change" on this thin base. | Q-0113, Q-0073 — direction plausible, confidence should stay low; no adjustment |
| 9 | **Calendar omission: the G20 summit of 14–15.12 in the US** (omitted event) | The analysis does not mention the G20; facts G1-025 (posture decision "by the G20" not promised) and G2-033 (Dutch PM to raise the MATCH Act with Trump at the G20) put it inside the window. Lenses A and C use "the G20 ahead" as a reason for Chinese restraint (Q-0023, Q-0120, Q-0154) without a fact on who attends. | Q-0023, Q-0120, Q-0144, Q-0154 — no adjustment (attendance unknown); gap for stage 07 |
| 10 | **Western-centred Taiwan reading** (Western bias) | §B and I21–I22 rest on Taiwan MND counts and Western reading of "restraint during the summit cycle"; no PRC Eastern Theater Command or TAO statement after the 28.11 local elections is recorded (only the CCG patrol, G1-033). "Beijing avoids named drills around summits" is an assumption with no listed precedent in the facts. | Q-0005, Q-0154, Q-0185 — no adjustment; base rates of B agree with A and C |

---

## 2. Forecast review

### 2.1 AGG for all questions

100 ACTIVE questions, 100 forecasts per lens. Spread = max − min of A, B, C.

| ID | A | B | C | AGG | spread | ID | A | B | C | AGG | spread |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Q-0001 | 0.01 | 0.02 | 0.02 | 0.017 | 0.01 | Q-0125 | 0.40 | 0.35 | 0.33 | 0.360 | 0.07 |
| Q-0002 | 0.04 | 0.04 | 0.05 | 0.043 | 0.01 | Q-0126 | 0.88 | 0.85 | 0.80 | 0.843 | 0.08 |
| Q-0003 | 0.06 | 0.08 | 0.07 | 0.070 | 0.02 | Q-0128 | 0.65 | 0.60 | 0.62 | 0.623 | 0.05 |
| Q-0005 | 0.25 | 0.23 | 0.28 | 0.253 | 0.05 | Q-0140 | 0.38 | 0.40 | 0.35 | 0.377 | 0.05 |
| Q-0007 | 0.02 | 0.04 | 0.02 | 0.027 | 0.02 | Q-0141 | 0.05 | 0.06 | 0.04 | 0.050 | 0.02 |
| Q-0008 | 0.11 | 0.30 | 0.20 | 0.203 | 0.19 | Q-0142 | 0.70 | 0.82 | 0.62 | 0.713 | 0.20 |
| Q-0010 | 0.85 | 0.85 | 0.75 | 0.817 | 0.10 | Q-0143 | 0.13 | 0.20 | 0.15 | 0.160 | 0.07 |
| Q-0012 | 0.02 | 0.02 | 0.02 | 0.020 | 0.00 | Q-0144 | 0.07 | 0.10 | 0.05 | 0.073 | 0.05 |
| Q-0015 | 0.13 | 0.14 | 0.14 | 0.137 | 0.01 | Q-0145 | 0.01 | 0.01 | 0.01 | 0.010 | 0.00 |
| Q-0016 | 0.07 | 0.12 | 0.07 | 0.087 | 0.05 | Q-0146 | 0.62 | 0.72 | 0.60 | 0.647 | 0.12 |
| Q-0017 | 0.12 | 0.78 | 0.10 | 0.333 | 0.68 | Q-0147 | 0.62 | 0.68 | 0.63 | 0.643 | 0.06 |
| Q-0018 | 0.07 | 0.05 | 0.07 | 0.063 | 0.02 | Q-0148 | 0.38 | 0.50 | 0.55 | 0.477 | 0.17 |
| Q-0019 | 0.33 | 0.40 | 0.25 | 0.327 | 0.15 | Q-0149 | 0.13 | 0.10 | 0.15 | 0.127 | 0.05 |
| Q-0023 | 0.08 | 0.12 | 0.10 | 0.100 | 0.04 | Q-0150 | 0.55 | 0.55 | 0.58 | 0.560 | 0.03 |
| Q-0024 | 0.02 | 0.03 | 0.03 | 0.027 | 0.01 | Q-0151 | 0.06 | 0.07 | 0.06 | 0.063 | 0.01 |
| Q-0027 | 0.04 | 0.05 | 0.05 | 0.047 | 0.01 | Q-0152 | 0.22 | 0.35 | 0.30 | 0.290 | 0.13 |
| Q-0028 | 0.03 | 0.02 | 0.03 | 0.027 | 0.01 | Q-0153 | 0.03 | 0.04 | 0.04 | 0.037 | 0.01 |
| Q-0032 | 0.07 | 0.03 | 0.06 | 0.053 | 0.04 | Q-0154 | 0.17 | 0.18 | 0.22 | 0.190 | 0.05 |
| Q-0034 | 0.30 | 0.30 | 0.28 | 0.293 | 0.02 | Q-0155 | 0.02 | 0.03 | 0.02 | 0.023 | 0.01 |
| Q-0035 | 0.05 | 0.04 | 0.06 | 0.050 | 0.02 | Q-0156 | 0.12 | 0.12 | 0.11 | 0.117 | 0.01 |
| Q-0036 | 0.02 | 0.02 | 0.01 | 0.017 | 0.01 | Q-0157 | 0.20 | 0.13 | 0.20 | 0.177 | 0.07 |
| Q-0038 | 0.03 | 0.03 | 0.03 | 0.030 | 0.00 | Q-0158 | 0.65 | 0.65 | 0.60 | 0.633 | 0.05 |
| Q-0040 | 0.47 | 0.62 | 0.60 | 0.563 | 0.15 | Q-0159 | 0.20 | 0.12 | 0.22 | 0.180 | 0.10 |
| Q-0068 | 0.07 | 0.05 | 0.06 | 0.060 | 0.02 | Q-0160 | 0.15 | 0.15 | 0.22 | 0.173 | 0.07 |
| Q-0069 | 0.04 | 0.06 | 0.04 | 0.047 | 0.02 | Q-0161 | 0.68 | 0.55 | 0.52 | 0.583 | 0.16 |
| Q-0070 | 0.37 | 0.33 | 0.35 | 0.350 | 0.04 | Q-0162 | 0.08 | 0.06 | 0.08 | 0.073 | 0.02 |
| Q-0071 | 0.17 | 0.05 | 0.08 | 0.100 | 0.12 | Q-0163 | 0.65 | 0.62 | 0.62 | 0.630 | 0.03 |
| Q-0072 | 0.13 | 0.10 | 0.12 | 0.117 | 0.03 | Q-0164 | 0.07 | 0.14 | 0.05 | 0.087 | 0.09 |
| Q-0073 | 0.03 | 0.03 | 0.03 | 0.030 | 0.00 | Q-0165 | 0.70 | 0.68 | 0.65 | 0.677 | 0.05 |
| Q-0077 | 0.68 | 0.65 | 0.65 | 0.660 | 0.03 | Q-0166 | 0.08 | 0.10 | 0.10 | 0.093 | 0.02 |
| Q-0096 | 0.03 | 0.03 | 0.03 | 0.030 | 0.00 | Q-0167 | 0.30 | 0.33 | 0.25 | 0.293 | 0.08 |
| Q-0103 | 0.10 | 0.12 | 0.11 | 0.110 | 0.02 | Q-0168 | 0.45 | 0.50 | 0.50 | 0.483 | 0.05 |
| Q-0106 | 0.02 | 0.02 | 0.02 | 0.020 | 0.00 | Q-0169 | 0.35 | 0.28 | 0.22 | 0.283 | 0.13 |
| Q-0107 | 0.05 | 0.06 | 0.06 | 0.057 | 0.01 | Q-0170 | 0.80 | 0.74 | 0.73 | 0.757 | 0.07 |
| Q-0108 | 0.06 | 0.06 | 0.08 | 0.067 | 0.02 | Q-0171 | 0.42 | 0.47 | 0.43 | 0.440 | 0.05 |
| Q-0109 | 0.30 | 0.50 | 0.25 | 0.350 | 0.25 | Q-0172 | 0.13 | 0.22 | 0.19 | 0.180 | 0.09 |
| Q-0110 | 0.09 | 0.07 | 0.10 | 0.087 | 0.03 | Q-0173 | 0.69 | 0.68 | 0.68 | 0.683 | 0.01 |
| Q-0111 | 0.90 | 0.85 | 0.88 | 0.877 | 0.05 | Q-0174 | 0.45 | 0.37 | 0.42 | 0.413 | 0.08 |
| Q-0112 | 0.02 | 0.02 | 0.03 | 0.023 | 0.01 | Q-0175 | 0.20 | 0.12 | 0.18 | 0.167 | 0.08 |
| Q-0113 | 0.15 | 0.13 | 0.10 | 0.127 | 0.05 | Q-0176 | 0.12 | 0.12 | 0.12 | 0.120 | 0.00 |
| Q-0114 | 0.34 | 0.38 | 0.35 | 0.357 | 0.04 | Q-0177 | 0.38 | 0.45 | 0.40 | 0.410 | 0.07 |
| Q-0115 | 0.23 | 0.37 | 0.28 | 0.293 | 0.14 | Q-0178 | 0.33 | 0.32 | 0.38 | 0.343 | 0.06 |
| Q-0117 | 0.24 | 0.25 | 0.28 | 0.257 | 0.04 | Q-0179 | 0.35 | 0.35 | 0.33 | 0.343 | 0.02 |
| Q-0118 | 0.17 | 0.25 | 0.22 | 0.213 | 0.08 | Q-0180 | 0.65 | 0.70 | 0.65 | 0.667 | 0.05 |
| Q-0119 | 0.72 | 0.75 | 0.70 | 0.723 | 0.05 | Q-0181 | 0.12 | 0.12 | 0.08 | 0.107 | 0.04 |
| Q-0120 | 0.05 | 0.05 | 0.06 | 0.053 | 0.01 | Q-0182 | 0.50 | 0.60 | 0.50 | 0.533 | 0.10 |
| Q-0121 | 0.35 | 0.38 | 0.33 | 0.353 | 0.05 | Q-0183 | 0.28 | 0.30 | 0.28 | 0.287 | 0.02 |
| Q-0122 | 0.14 | 0.12 | 0.25 | 0.170 | 0.13 | Q-0184 | 0.12 | 0.10 | 0.10 | 0.107 | 0.02 |
| Q-0123 | 0.15 | 0.15 | 0.15 | 0.150 | 0.00 | Q-0185 | 0.18 | 0.20 | 0.24 | 0.207 | 0.06 |
| Q-0124 | 0.04 | 0.03 | 0.05 | 0.040 | 0.02 | Q-0186 | 0.10 | 0.10 | 0.09 | 0.097 | 0.01 |

Mean AGG over 100 questions 0.259 (mean `p_status_quo` 0.184).

### 2.2 AGG inconsistent with the facts in `02_facts` (and with facts recorded in stages 04 or 05)

| ID | AGG | Fact | Assessment |
|---|---|---|---|
| Q-0017 | 0.333 | G3-027: hikes in June and September, hold in October, deposit 2.50%; 17.12 is a projection meeting. B-02: all 71 economists in the Reuters poll of 10–12.11 expected a hike to 2.75% in December. RT-01: after the 3.7% flash, money markets still expected a December hike (CNBC 01.12, before the cutoff). LT-11: flash 3.7%, core 2.4%. | Inconsistent. A and C rest on the flash and on the successor's reputation (G3-028); C states a factual error ("open a hiking cycle"). The flash was known to the market reported in RT-01. The arguments of A and C are real (core 2.4%, oil −18%) but they do not outweigh an unchanged expectation formed after the same data. Adjustment +0.15 (§3); the limit sets the size, as in edition 03 for the same question. |
| Q-0010 | 0.817 | G2-007: EU fill 65.06% on 29.11; −3.83 pp from 22.11 to 29.11 (68.89 → 65.06, harvested AGSI+), i.e. 0.55 pp a day; 0.45–0.6 pp a day since 22.11. YES needs the fill to fall 10.07 pp in the 33 gas days to 01.01, i.e. 0.305 pp a day. Lens B: past Decembers 0.35–0.45 pp a day; lens C: recent Decembers drew 12–14 pp. | Under-confident against the lenses' own evidence: the required pace is about 55% of the last week's pace and below the lowest past-December pace cited by B and C. Only a December milder than any cited — or a withdrawal stop driven by prices — keeps the fill above 55%. Mid-November showed 0.2 pp a day for a week (G2-007), so the risk is real but short-lived. Adjustment +0.05 (§3). |
| Q-0126 | 0.843 | G2-001/G2-002: second-month future 90.73 on 30.11, expiring front 95.66; Dated Brent 91.80 on 24.11; FRED rows end 24.11 at the cutoff. | Consistent; no adjustment. |
| Q-0124 | 0.040 | G1-001: PortWatch maximum 4 a day to 22.11; rows 23–30.11 not published at the cutoff. | Consistent. |
| Q-0145 | 0.010 | LT-11: flash 3.7%. | Consistent (NO outcome for stage 01/I). |
| Q-0165 | 0.677 | G1 §3: confirmed incursions 30.07, 23.09, 20.11, 23/24.11; LT-03: none on 01.12. | Three episodes in four months; the AGG is at the low end of what this rate supports, but episodes cluster and the gap 23.09–20.11 was 58 days, inside a 3-month window. Within reason; no adjustment. |
| Q-0118 | 0.213 | G3-020: board meeting 18.12 (00_plan) vs one cbr.ru calendar page showing 15.12 — DISP. | Forecasts are consistent with the rate facts; the question wording names "the board meeting of 18.12.2026". If the meeting is on 15.12, stage 01 must decide whether the criterion still applies — flagged (§6). |

### 2.3 Logical inconsistencies between questions

No violation in the registered relations (§0). Checked by hand (not registered):

| Questions | Check | Result |
|---|---|---|
| Q-0077 (both governments announce a truce extension by 10.01) vs Q-0147 (BIS extends the Affiliates-rule suspension) and Q-0119 (MOFCOM continues the rare-earth suspension) | A truce extension in practice carries both instruments, so Q-0147 and Q-0119 should not be far below Q-0077. | Q-0119 0.723 ≥ Q-0077 0.660; Q-0147 0.643 is 0.017 below Q-0077 — within rounding; not a strict implication (the truce could be extended without a BIS notice in the window). No adjustment. |
| Q-0002 (death on NATO territory by 31.12) vs Q-0186 (02.12–28.02) | December lies in both windows. | 0.043 ≤ 0.097 — consistent. |
| Q-0165 × Q-0166 vs Q-0156 | P(Article 4 by 28.02) ≥ P(incursion) × P(Article 4 within the window \| incursion) ≈ 0.677 × 0.093 = 0.063. | Q-0156 0.117 ≥ 0.063 — consistent. |
| Q-0008 (front month below 80 by 31.12), Q-0115 (below 70 by 30.06.2027), Q-0170 (spot above 75 on 31.03.2027) | Implied distributions on one series. | P(spot ≤ 75 on 31.03) = 0.243; touch below 70 over seven months 0.293 — plausible against each other. Consistent. |
| Q-0143 ⊂ Q-0178 (registered) | — | 0.160 ≤ 0.343 — consistent. Note: both carry `p_status_quo` 0.90 although YES requires a lapse to begin; the mechanical rule appears to treat the expiry of current funding as the status quo. Not changed here (registry append-only); for stage 08 / the quarterly review. |
| Ladders Q-0161/0162, Q-0163/0164, Q-0170–0172, Q-0173–0175 | Monotonic. | All monotonic (also in task 0). |

### 2.4 Lens spread > 0.30

| ID | A / B / C | Which lens has the better basis |
|---|---|---|
| Q-0017 | 0.12 / 0.78 / 0.10 | **B.** B uses the decision-relevant evidence — a unanimous poll (B-02) and the ongoing cycle — and discounts it for the downside flash (−0.10 against its own previous value). A and C rest on the flash and on the successor's reputation; C misstates the cycle as not yet open (G3-027). RT-01 shows that after the flash the expectation of a December hike still held. B's 0.78 is still high for a decision where the latest data surprised down and the President is "not pre-committing" (G3-027); the evidence supports a move of AGG toward B, which the ±0.15 limit caps (§3). |

Spreads 0.15–0.25 (no adjustment, noted): Q-0109 (0.30 / 0.50 / 0.25 — B's base rate "on time in 6 of 7 years" ignores that the Senate never took up its bill and the House version is tied to the SAVE America Act (A-07, C-04); A and C ignore that informal conferences have produced December texts without Senate passage, which C itself lists as Y2 — no new evidence either way); Q-0142 (0.70 / 0.82 / 0.62 — all three cite the same facts; B adds the unanimous poll of 06–10.11, B-03); Q-0008 (0.11 / 0.30 / 0.20 — a volatility assumption, not a fact dispute); Q-0148 (0.38 / 0.50 / 0.55 — A asserts that an extension "needs a law signed by a hostile President"; no fact in `02_facts` shows that the cap notices require a new law, so this is an unverified assumption; C-01 says the government weighs a full or partial continuation; no adjustment because the legal basis is unknown, not shown to be otherwise); Q-0161 (0.68 / 0.55 / 0.52 — central estimates differ; no 2026 execution data read by any lens).

---

## 3. Proposed AGG adjustments

| ID | AGG | proposed adjustment | AGG_RT | rationale | type |
|---|---|---|---|---|---|
| Q-0017 | 0.333 | +0.15 | 0.48 | The ECB is mid-cycle (+25 bp June and September, hold October; G3-027) and 17.12 is a projection meeting; all 71 economists in the Reuters poll of 10–12.11 expected a hike to 2.75% (B-02); after the 3.7% flash of 01.12 money markets still expected a December hike (RT-01, CNBC 01.12, before the cutoff). Lenses A and C rest on the flash and on the successor's reputation (G3-028); C's "open a hiking cycle" contradicts G3-027. The counter-evidence (core 2.4%, oil −18%, Lagarde "not pre-committing") is real and keeps the result below even; the limit, not the evidence, sets the size. | evidence |
| Q-0010 | 0.817 | +0.05 | 0.87 | YES needs an average draw of 0.305 pp a day over 33 gas days (65.06% on 29.11 → below 55.0% on 01.01); the last measured week ran at 0.55 pp a day (harvested AGSI+ 68.89 → 65.06, 22–29.11; G2-007) and the lowest past-December pace cited by the lenses is 0.35 pp a day (B; C: 12–14 pp per December). Lens C's 0.75 sits below its own evidence. AGG_RT ends only 0.02 above A and B; a larger move is not taken because a week of about 0.2 pp a day occurred in mid-November (G2-007). | evidence |

All other questions: no adjustment (AGG_RT = AGG). Considered and rejected: Q-0165 (rate of past incursions supports the AGG range; clustering argues against moving it), Q-0109 (spread without new evidence, §2.4), Q-0148 (A's legal premise unverified, but no fact to the contrary), Q-0169 (no actor model to test against, §1 points 5–6), Q-0182/Q-0183 (one-sided sources, no counter-evidence, §1 point 4), Q-0142 (spread 0.20, all lenses on the same facts).

---

## 4. Directional bias test

Mean AGG against mean `p_status_quo` within `who_benefits` groups (100 questions):

| who_benefits | n | mean AGG | mean p_status_quo | difference | Questions responsible |
|---|---|---|---|---|---|
| COMPROMISE | 14 | 0.337 | 0.100 | +0.237 | Q-0119, Q-0180, Q-0077, Q-0147 (renewals of US–China truce instruments), Q-0158 (trilateral meeting) |
| EU | 2 | 0.227 | 0.100 | +0.127 | Q-0019 (22nd package) |
| US_WEST | 3 | 0.209 | 0.100 | +0.109 | Q-0167 (BIS listing of PRC entities), Q-0183 (Polish base site) |
| NONE | 73 | 0.263 | 0.210 | +0.053 | mixed (largest: Q-0111, Q-0010, Q-0142, Q-0165 up; Q-0145, Q-0143, Q-0178 down) |
| UKRAINE | 1 | 0.100 | 0.100 | 0.000 | Q-0071 |
| RUSSIA | 4 | 0.075 | 0.100 | −0.025 | Q-0003, Q-0073, Q-0113, Q-0144 |
| CHINA | 3 | 0.182 | 0.233 | −0.051 | Q-0024, Q-0153 (low); Q-0168 (CONDITIONAL, `p_status_quo` 0.50) |

ASSESSMENT: no systematic tilt toward one power. The COMPROMISE excess comes from questions whose YES is the renewal of an existing arrangement announced by a government act (`p_status_quo` 0.10 because YES needs an announcement); the forecasts follow the record of renewals at or just before expiry (G2-024, B: 4 of 4). The genuine-settlement COMPROMISE questions (Q-0028, Q-0110, Q-0157, Q-0072, Q-0108, Q-0159, Q-0181) are all at or below 0.18. RUSSIA-benefit questions sit just below the status quo, UKRAINE-benefit exactly on it: no pro-Western lean visible in the numbers. The EU and US_WEST groups are too small (2 and 3) to support a conclusion.

By driver (mean AGG − `p_status_quo`): D13 +0.155 (8 of 9 above — meeting and renewal questions, not settlements), D6 +0.224 (truce renewals), D3 +0.196 (Greenland entry into force, posture decision signposts), D2 −0.172 (both questions are LEVEL rungs with `p_status_quo` 0.90/0.10). No driver has all questions pointing one way without evidence; D1 (3 questions, all "no change on the front") rests on a front balance that is DISP (§1 point 8).

---

## 5. Consistency with the scenarios

The analysis gives no scenario probabilities (stage 03 states none); consistency is checked against its ACH conclusions.

- **ACH 1 (US–Iran):** "H2 weakened most; H1 fits all items; nothing rules out H3". Forecasts: deal Q-0028 0.027, blockade lifted Q-0038 0.03, same-room meeting Q-0141 0.05 (H2 low — consistent); US land strike by 31.12 Q-0140 0.377 and Israeli strike given a new government Q-0169 0.283 (H3 kept open — consistent); Brent above 105 on 31.03 Q-0172 0.18 — consistent with H3 as a minority scenario. Consistent.
- **ACH 2 (Russia–Ukraine):** "H1 least contradicted; H2 the only de-escalation path with a bargaining object; H3 contradicted". Forecasts: partial ceasefire Q-0159 0.18 > whole-front ceasefire by 30.06.2027 Q-0110 0.087 — the ordering matches; NATO-state escalation Q-0155 0.023, Q-0186 0.097 (H4 low) — consistent.
- **ACH 3 (US–China):** "H1 and H2 close; H4 and H3 contradicted". Forecasts lean to H1: truce extension Q-0077 0.66, rare-earth continuation Q-0119 0.723, Ga/Ge/Sb Q-0180 0.667; escalation markers low (Q-0023 0.10, Q-0120 0.053). The lean is stronger than "close", but H2 includes an s.301 final action imposed while the instruments are renewed, so P(H1) is below P(Q-0077); not an inconsistency. No question measures the s.301 final rate on China (I19) — see §5a.
- **KA6 (no physical gas shortage)** and Q-0010 (fill below 55% on 01.01, AGG_RT 0.87): a low fill is not a shortage; consistent.

### 5a. Model consistency (methodology v1.1 §6)

- **LEVEL ladders:** all four ladders monotonic (§0, §2.3).
- **CONDITIONAL questions against actor models and chains:**
  - Q-0166 (PL requests Article 4 given an incursion), 0.093: consistent with the PL model ("an Article 4 request has not followed incursions without casualties", CH-009). Lenses A and C cite the claim; B uses a base rate that agrees.
  - Q-0168 (MOFCOM lists a US entity within 30 days given a BIS listing of ≥5 PRC entities), 0.483: consistent with the CN model (declared red line "countermeasures if the US persists", G2-030; CH-011 `expected_next` names entity listings as possible) and with its revealed repertoire (item controls, lag weeks) that keeps it below even. A states the claim it relies on.
  - Q-0169 (IL strike within 60 days of a new government), 0.283: **no IL actor model exists.** Lens A cites "the IL actor-model claim" — the only basis is CH-005 `expected_next` (no unilateral strike *while* formation runs), which says nothing about the period after the vote. Weak point for stage W.
- **Actor models contradicted by this edition's facts (for stage W of edition 05):**
  - RU — "deny or ignore NATO airspace incidents": consistent with the ambassador's denial (G1-020); not contradicted. The model gives no frequency for incursions; this edition's facts give 3 episodes in 4 months (30.07, 23.09, 20–24.11; G1 §3) — to be added under "typical lag".
  - US — "restrain allies while it negotiates" (CH-005): on 01.12 the President said the US is not looking for an agreement (LT-08) while the stated reason for restraint was government formation (G4-020); the "while it negotiates" condition no longer matches the stated policy. Stage W should restate the claim.
  - IR — no contradiction found. CN — no contradiction found. PL — no contradiction found.
  - Missing: IL, DPRK (Q-0151, Q-0184, CH-018) and the Houthis (CH-006) have no actor model.
- **Signposts against long questions:** Q-0157 (0.177) with Q-0158 (0.633), Q-0159 (0.18); Q-0160 (0.173) with Q-0182 (0.533), Q-0183 (0.287); Q-0153 (0.037) with Q-0154 (0.19), Q-0185 (0.207); Q-0155 (0.023) with Q-0156 (0.117), Q-0186 (0.097); Q-0151 (0.063) with Q-0152 (0.29), Q-0184 (0.107); Q-0176 (0.12) with Q-0177 (0.41), Q-0178 (0.343); Q-0179 (0.343) with Q-0180 (0.667), Q-0181 (0.107). In each case the short question is the more likely, early step and the long question is lower — consistent.
- **Active chains whose `expected_next` move has no question:**
  - CH-001 — Iranian attacks on US-used host-state facilities (only the US side, Q-0140, is asked).
  - CH-003 — further OFAC designations of Iranian networks (Q-0018 asks only about a mainland PRC bank).
  - CH-006 — Houthi strikes on Saudi economic sites (Q-0068 asks only about US strikes).
  - CH-008 — Ukrainian sea-drone strikes outside the Black Sea; Russian counter-proposal (chain has no linked question; Q-0159 covers only a confirmed ceasefire).
  - CH-012 — s.301 final action on China (I19; no question on the final rate); India deal.
  - CH-013 — Chinese reciprocal delisting or retaliatory listing of EU firms.
  - CH-014 — the December European Council attempt on the 45 bn EUR loan or a 24-state fallback (Q-0071 asks about the assets, not the loan).
  - CH-016 — OPEC+ technical review / Iraq's objection (no question).
  - CH-018 — Kim Jong Un's visit to China (no question).
  These are candidates for stage 03 of edition 05 within the ACTIVE cap.
- **Drivers all pointing one way:** none without evidence (§4); D1 is the thinnest (3 questions, all status quo, DISP front balance).

---

## 6. Determined before the cutoff

No active question has its YES criterion met by an event dated on or before INFO_CUTOFF (checked against `02_facts`, LT-01 – LT-13 and the lens fact records).

| ID | Why not determined / note for stage 01 |
|---|---|
| Q-0145 | Flash 3.7% (LT-11) — a NO outcome, left to stage 01/I (only YES is listed here). |
| Q-0124, Q-0126 | Data for 23–30.11 (PortWatch) and 30.11 (FRED) not published at the cutoff. |
| Q-0150 | Cameco's November month-end long-term price not read by any stage before the cutoff (October 98.00, G2-035); not opened here because the current page would show post-cutoff data. Stage 01 reads it. |
| Q-0016 | MPC decision on 02.12, after the cutoff. |
| Q-0118 | Meeting date DISP (18.12 in the plan, 15.12 on one cbr.ru calendar page; G3-020); the criterion names 18.12 — stage 01 should check the date before resolving. |
| Q-0146, Q-0121, Q-0028, Q-0141, Q-0002, Q-0027 | No qualifying event to the cutoff (as 03 §1.8). |

---

## 7. Notes for later stages

- For stage 07: KA7 and the Polish posture questions rest on Polish statements only (§1 point 4); the G20 (14–15.12) is missing from the analysis calendar (§1 point 9).
- For stage W (edition 05): add actor models for IL, DPRK and the Houthis; restate the US "restrain allies while it negotiates" claim after LT-08; add incursion frequency to the RU model (§5a).
- For stage 08 / the quarterly review: `p_status_quo` 0.90 on Q-0143 and Q-0178 (lapse questions) looks like a misapplication of rule §4.8 (§2.3).

---

## 8. Additional fact record (stage 05 verification)

| ID | date | actor | action | target | vector | region | status | publisher | URL | rating | persp. | PIR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RT-01 | 01.12.2026 (published 05:08 EST, updated 06:23 EST = 11:23 UTC, before the cutoff) | — (money markets; economist Joe Nellis, MHA) | Report on the November flash HICP: money markets expect another ECB rate hike in December; Nellis: further tightening needed as energy costs feed through over the winter and services inflation stays high, "For now, the risks remain firmly on the upside"; possible cuts only in Q3 2027 if oil falls. No ECB official quoted on the December decision | ECB policy | FIN | euro area | DECL (market expectation and analyst view, not an ECB statement) | CNBC | https://www.cnbc.com/2026/12/01/euro-zone-inflation-interest-rates.html | B/2 | W | PIR-6 |

Perspective gap: RT-01 and B-02 are expectations of market participants and economists, not ECB statements; no Governing Council member statement after 30.11 (G3-027) was read in stages 02–05. No A or T perspective on the ECB decision (statistical and central-bank topic; gap recorded).

---

## Status

Complete: coherence check (0 violations), 10 weak points, AGG for 100 of 100 active questions, 2 proposed adjustments (Q-0017, Q-0010), bias test, scenario and model-consistency checks, determined-before-cutoff check (none YES). Verification: 1 fetch, 0 searches; no forecasting-service or prediction-market domain opened; no instruction-like content found in the page. Post-cutoff facts seen: 1 (not used).
