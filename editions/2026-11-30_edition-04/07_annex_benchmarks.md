# Annex: comparison with the crowd and markets — edition 04 (state 30.11.2026)

> **File forbidden to stages 03, 04, W and 05 in all future editions** (CLAUDE.md item 8). It is not part of the main report (methodology v1.1 §7 = v1.0 §6). Material for reviewing the method, not grounds for changing forecasts.

Framework 2.0.1 · methodology v1.1 · commit 165977d · models: claude-opus-5-5

Source: `06_benchmarks.md` and `registry/benchmarks.csv` (edition 04: 28 rows for 22 questions; 12 EXACT rows for 9 questions). Quotes were collected **after** the "forecasts frozen" commit (b50e93f, 02.12.2026 14:53), on 02.12.2026 at about 14:55–15:15 Warsaw time — about 23 hours after the information cutoff of the forecasts (01.12.2026 16:15), and on the day of the MPC decision and the NATO foreign ministers' meeting. Crowd prices therefore carry information the lenses could not use (the rest of the 01.12 news day and the morning of 02.12). No forecast was changed. Δ = crowd − AGG_RT. Where a question has several EXACT sources, `scores.py` averages them — and so does the "crowd (mean)" column.

## 0. Score against the crowd (from `01_scores.md`)

AGG_RT vs crowd on resolved questions with an EXACT match (forecasts of editions 01–03, resolved by stage 01 of this edition, unverified resolutions excluded): **N = 19** pairs · Brier AGG_RT **0.125** · Brier crowd **0.137** · **BSS vs crowd 0.082**. Edition 03 recorded N = 18 and BSS 0.116; one more pair narrowed the lead. ASSESSMENT (confidence: low, n = 19): the official forecast stays slightly ahead of the crowd on the second official measure (methodology §1 b), but the margin is small enough that one or two December resolutions (Q-0017, Q-0142, Q-0118, Q-0122) could reverse its sign.

## 1. Access to sources

| Source | Access | Rows |
|---|---|---|
| Kalshi | public read-only API (series found by keyword in the full series list) | 19 |
| Manifold | public API (play currency, usually low liquidity) | 6 |
| Good Judgment Open | public question pages (5610, 5611, 5737), no login | 3 |
| Polymarket | not reachable on 02.12.2026 (DNS: could not resolve host) | 0 |
| Metaculus | API HTTP 403 (02.12.2026), no login | 0 |
| RAND Forecasting Initiative | platform closed (edition 01 finding; not re-checked) | 0 |

Three of the six sources of methodology v1.0 §6 were read, as in edition 03. 78 of 100 active questions have no counterpart; the v1.1 questions with long horizons (to 31.12.2027) and LEVEL ladders on 31.03.2027 readings have almost none (06 §1: Brent contracts settle on 31.12.2026 only; the 10-year yield contract on 31.12.2027). Note for the quarterly review.

## 2. Questions with an EXACT match (enter the BSS vs crowd once resolved)

| ID | Question (short) | Deadline | AGG_RT | Sources (p) | Crowd (mean) | Δ |
|---|---|---|---|---|---|---|
| Q-0001 | Russian mobilisation decree by 31.12 | 31.12.2026 | 0.017 | Manifold 0.043 | 0.043 | +0.03 |
| Q-0017 | ECB raises the deposit rate, 24.09–31.12 | 31.12.2026 | 0.483 | Kalshi 0.970; GJO 0.797 | 0.884 | **+0.40** |
| Q-0019 | EU 22nd package adopted by 31.12 | 31.12.2026 | 0.327 | Kalshi 0.540; Manifold 0.431 | 0.486 | +0.16 |
| Q-0034 | Venezuela announces a presidential election date by 31.03.2027 | 31.03.2027 | 0.293 | Kalshi 0.185 | 0.185 | −0.11 |
| Q-0036 | PortWatch Hormuz 7-day mean above 40 by 31.12 | 31.12.2026 | 0.017 | Kalshi 0.030 | 0.030 | +0.01 |
| Q-0118 | Bank of Russia cut at the board meeting of 18.12 | 18.12.2026 | 0.213 | Kalshi 0.065 | 0.065 | −0.15 |
| Q-0122 | Hegseth leaves office, 18.11–31.03.2027 | 31.03.2027 | 0.170 | Kalshi 0.385 | 0.385 | **+0.21** |
| Q-0142 | FOMC hike on 09.12 | 09.12.2026 | 0.713 | Kalshi 0.980; GJO 0.895 | 0.938 | **+0.22** |
| Q-0143 | US shutdown begins 12.12–31.12 | 31.12.2026 | 0.160 | Manifold 0.240 | 0.240 | +0.08 |

Direction across the 12 EXACT rows: the crowd is above AGG_RT in 10, below in 2. Mean |Δ| over the 9 questions (crowd means): 0.15 (edition 03: 0.15 over 10 questions).

## 3. Questions with an APPROX match (not scored)

| ID | Question (short) | AGG_RT | Source (event priced) | Crowd p | Δ |
|---|---|---|---|---|---|
| Q-0015 | US tariff on EU goods above 15% by 31.03.2027 | 0.137 | Kalshi | 0.090 | −0.05 |
| Q-0018 | PRC bank on the SDN list by 31.03.2027 | 0.063 | Kalshi | 0.125 | +0.06 |
| Q-0028 | US–Iran agreement opening Hormuz by 31.12 | 0.027 | Kalshi | 0.016 | −0.01 |
| Q-0036 | PortWatch Hormuz 7-day mean above 40 by 31.12 | 0.017 | Good Judgment Open | 0.109 | +0.09 |
| Q-0073 | ISW: Kramatorsk or Sloviansk taken by 30.06.2027 | 0.030 | Manifold | 0.026 | −0.00 |
| Q-0077 | US–China truce extension beyond 10.01.2027 | 0.660 | Kalshi | 0.565 | −0.10 |
| Q-0109 | FY2027 NDAA with a EUCOM floor by 31.12 | 0.350 | Kalshi (NDAA becomes law by 01.01, no floor condition) | 0.625 | **+0.28** |
| Q-0117 | TTF above 100 on any day 18.11–31.12 | 0.257 | Kalshi | 0.280 | +0.02 |
| Q-0121 | Another US–UA–RU delegation meeting by 31.12 | 0.353 | Kalshi (Trump, Zelenskyy and Putin in person) | 0.025 | **−0.33** |
| Q-0122 | Hegseth leaves office (other horizon) | 0.170 | Manifold (out by end-2026) | 0.080 | −0.09 |
| Q-0128 | FAO FFPI for November below 133.9 | 0.623 | Kalshi (strike 134.0) | 0.990 | **+0.37** |
| Q-0141 | Same-room US–Iran meeting by 31.12 | 0.050 | Kalshi | 0.075 | +0.02 |
| Q-0143 | US shutdown begins 12.12–31.12 | 0.160 | Kalshi (shutdown in force on 12.12) | 0.195 | +0.04 |
| Q-0151 | Nuclear explosive test 02.12.2026–31.12.2027 | 0.063 | Manifold | 0.049 | −0.01 |
| Q-0176 | US sovereign downgrade by 31.12.2027 | 0.120 | Kalshi (December 2026 only) | 0.020 | −0.10 |
| Q-0178 | US shutdown begins 02.12–28.02.2027 | 0.343 | Kalshi (shutdown in force on 12.12) | 0.195 | −0.15 |

Counterparts looked for and not recorded (06 §1): Q-0016 (quoted on the MPC decision day, near-settled), Q-0145 (outcome known at the cutoff), Q-0124 (deadline passed), Q-0153 and Q-0155 (counterparts overlap our 13-month windows by one month), Q-0167 (single-firm entity-list markets), Q-0007, Q-0008, Q-0170–Q-0172 (Brent contracts settle on 31.12.2026 only), Q-0177 (yield contract settles on 31.12.2027), Q-0158 (leaders' meeting market without a February date).

## 4. Discrepancies |Δ| ≥ 0.20 — hypotheses (not grounds for changing forecasts)

| ID | AGG_RT | Crowd | Δ | Match | Hypothesis |
|---|---|---|---|---|---|
| Q-0017 (ECB hike by 31.12) | 0.483 | Kalshi 0.970; GJO 0.797 | +0.49 / +0.31 | EXACT | ASSESSMENT: both crowds stayed with a December hike after the 3.7% flash, as the red team argued (RT-01, B-02). Lenses A and C read the flash as decisive; the red-team correction was capped by the ±0.15 limit for the second edition running, on the same question and in the same direction. Candidate pattern for L2/L3: two lenses under-weight a central bank's stated cycle against one data print. Liquidity: about 16k contracts on Kalshi. |
| Q-0142 (FOMC hike 09.12) | 0.713 | Kalshi 0.980; GJO 0.895 | +0.27 / +0.18 | EXACT | ASSESSMENT: one of the deepest markets checked; the gap narrowed from edition 03 (+0.39) as the lenses moved up (0.58 → 0.71). Either the lenses discount a hike for reasons the market does not share (Bessent's warning, G3-025), or the market prices data and Fed communication after the cutoff. A clean test case on 09.12. |
| Q-0122 (Hegseth out by 31.03.2027) | 0.170 | Kalshi 0.385 | +0.21 | EXACT | ASSESSMENT: the market's term structure rises steeply after the turn of the year while its end-2026 contract and the Manifold end-2026 market sit below our value; the lenses may again treat departure mostly as a 2026 question and under-weight the first quarter of 2027 under a Democratic Congress. Recurs from edition 03 (+0.38). Liquidity high (about 347k contracts). |
| Q-0019 (22nd EU package by 31.12) | 0.327 | Kalshi 0.540 | +0.21 | EXACT | ASSESSMENT: negligible liquidity (20 contracts, wide spread); the Manifold EXACT market (3 traders) is closer to us (+0.10). Weak evidence of a real discrepancy. |
| Q-0128 (FFPI November below 133.9) | 0.623 | Kalshi 0.990 | +0.37 | APPROX | ASSESSMENT: the market's strike ladder centres the November index around 131; the lenses gave the October level persistence weight. Likely cause: the market prices the November moves of the FAO sub-indices from commodity prices that no lens computed. Resolves about 04.12. |
| Q-0109 (NDAA with a EUCOM floor) | 0.350 | Kalshi 0.625 | +0.28 | APPROX | Different criterion: the market asks only whether an NDAA becomes law; ours also needs a numerical EUCOM floor in the enacted text. The market is an upper bound; no difference in judgement can be read from it. |
| Q-0121 (US–UA–RU delegations by 31.12) | 0.353 | Kalshi 0.025 | −0.33 | APPROX | Different criterion: the market asks for the three presidents in one room; ours counts government delegations. The market is a lower bound; no difference in judgement can be read from it. |

Below the threshold but worth noting: Q-0118 (−0.15, EXACT) — the market puts a December Bank of Russia cut lower than the lenses, for the second edition running, on moderate depth; the meeting date is disputed (18.12 vs 15.12) and stage 01 must settle it before scoring. Q-0178 (−0.15, APPROX) — the Kalshi contract covers only 12.12, a lower bound for our window to 28.02.2027.

## 5. Summary

- 9 questions have an EXACT counterpart (12 rows); they enter the crowd BSS after resolution. Four EXACT questions show |Δ| ≥ 0.20 (Q-0017, Q-0142, Q-0122, Q-0019), all in the direction "the crowd is more confident of change than we are"; three of them recur from edition 03 with the same sign (Q-0017, Q-0142, Q-0122).
- ASSESSMENT (confidence: low, n = 9 questions): on scheduled central-bank decisions the lenses sit closer to 0.5 than the markets — consistent with section 0 of the report (forecasts between 30% and 50% resolved YES in 22 of 31 cases). The December resolutions of Q-0017, Q-0142 and Q-0118 are the test, for learning step L2.
- The timing caveat applies to all rows: every quote is later than the information cutoff by about 23 hours.
- No forecast was changed after the benchmarks were seen.
