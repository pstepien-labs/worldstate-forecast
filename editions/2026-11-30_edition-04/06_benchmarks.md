# Stage 06 — Benchmarks (edition 04, state 30.11.2026)

The benchmarks were collected **after** the "forecasts frozen" commit (b50e93f, 02.12.2026 14:53). The material is for review. It is **not** grounds for changing forecasts: no forecast was changed. It does not go into the main report (methodology v1.0 §6, kept by v1.1 §7); it goes into `07_annex_benchmarks.md`.

Timing caveat: every quote was taken on 02.12.2026 (about 14:55–15:15 Warsaw time), about 23 hours after INFO_CUTOFF (01.12.2026 16:15). Crowd prices therefore carry information the lenses could not use — the rest of the 01.12 news day and the morning of 02.12 (NATO foreign ministers in Brussels; the MPC decision day). Discrepancies below are partly an information-timing effect, not only a difference in judgement.

## 1. Sources and access

| Source | Access | Result |
|---|---|---|
| Kalshi | Public read-only API (api.elections.kalshi.com: `series`, `markets?series_ticker=…&status=open`); series found from the full series list by keyword | 19 rows |
| Manifold | Public API (api.manifold.markets: `search-markets`, `slug`) | 6 rows (play currency; liquidity usually low) |
| Good Judgment Open | Public question pages read with the web-fetch tool (questions 5610, 5611, 5737, carried over from editions 02–03). No login (CLAUDE.md §6) | 3 rows (number of forecasters not shown on public pages) |
| Polymarket | Not reachable: gamma-api.polymarket.com "could not resolve host", 02.12.2026 about 14:55 | 0 rows — gap (as in edition 03) |
| Metaculus | API returns HTTP 403 (https://www.metaculus.com/api/posts/, 02.12.2026 13:55 UTC). No login | 0 rows — gap |
| RAND Forecasting Initiative | Platform closed (edition 01 finding); not re-checked | 0 rows |

Recording convention (as in editions 01–03): p = midpoint of the bid/ask spread (Kalshi (bid+ask)/2, summed over outcome buckets where our event is a union of buckets); Manifold: displayed probability; GJO: crowd forecast of the option. Volumes and spreads in `notes`. Recorded in `registry/benchmarks.csv`: **28 rows for 22 questions; 12 EXACT rows for 9 questions** (Q-0001, Q-0017, Q-0019, Q-0034, Q-0036, Q-0118, Q-0122, Q-0142, Q-0143). 78 of 100 active questions have no counterpart recorded.

Deliberately not recorded:
- Q-0016 (MPC decision of 02.12): the quote was taken on the decision day with a near-settled last trade; it may already reflect the announcement. No row.
- Q-0145 (November flash HICP): the flash was published on 01.12 (a NO outcome known at the cutoff, 05 §6). No row.
- Q-0124: deadline 30.11 passed. No row.
- Q-0153 and Q-0155: the only counterparts found (Manifold, "attack or blockade of Taiwan during 2026"; "Article 5 before the end of 2026") overlap our 13-month windows by one month — not comparable. Q-0167: the Kalshi entity-list market names single firms, not a count of PRC entities. Q-0170–Q-0172, Q-0007, Q-0008: the Brent contracts found settle on 31.12.2026 only, not on 31.03.2027 nor on a touch within the window. Q-0177: the 10-year yield contract found settles on 31.12.2027. Q-0158: the only counterpart is a leaders' meeting market without a February date.

Searches and fetches: 0 web searches; about 10 API calls (Kalshi series list and about 40 series, Manifold 20 search terms and 1 slug), 3 GJO page fetches, 2 failed access checks (Polymarket, Metaculus). No instructions found in fetched content.

## 2. Matches

The AGG_RT column is the official frozen forecast. Δ = crowd − AGG_RT; |Δ| ≥ 0.20 in bold.

| ID | Question (short) | AGG_RT | Source | Crowd p | Match | Δ |
|---|---|---|---|---|---|---|
| Q-0001 | Will the president of Russia sign by 31.12.2026 a decree announcing mobilis… | 0.017 | Manifold | 0.043 | EXACT | +0.03 |
| Q-0015 | Will the USA introduce a tariff on EU goods exceeding the 15% ceiling set i… | 0.137 | Kalshi | 0.09 | APPROX | -0.05 |
| Q-0017 | Will the ECB raise the deposit rate at a meeting held between 24.09 and 31.… | 0.483 | Kalshi | 0.97 | EXACT | **+0.49** |
| Q-0017 | Will the ECB raise the deposit rate at a meeting held between 24.09 and 31.… | 0.483 | Good Judgment Open | 0.797 | EXACT | **+0.31** |
| Q-0018 | Will OFAC add to the SDN list by 31.03.2027 a bank registered in mainland P… | 0.063 | Kalshi | 0.125 | APPROX | +0.06 |
| Q-0019 | Will the EU Council adopt the 22nd package of sanctions against Russia by 3… | 0.327 | Kalshi | 0.54 | EXACT | **+0.21** |
| Q-0019 | Will the EU Council adopt the 22nd package of sanctions against Russia by 3… | 0.327 | Manifold | 0.431 | EXACT | +0.10 |
| Q-0028 | Will the USA and Iran announce by 31.12.2026 the conclusion of an agreement… | 0.027 | Kalshi | 0.016 | APPROX | -0.01 |
| Q-0034 | Will the CNE or the government of Venezuela announce a specific date for th… | 0.293 | Kalshi | 0.185 | EXACT | -0.11 |
| Q-0036 | Will the 7-day average number of transits through the Strait of Hormuz per … | 0.017 | Kalshi | 0.03 | EXACT | +0.01 |
| Q-0036 | Will the 7-day average number of transits through the Strait of Hormuz per … | 0.017 | Good Judgment Open | 0.1085 | APPROX | +0.09 |
| Q-0073 | Will ISW assess by 30.06.2027 that Russian forces have taken control of the… | 0.030 | Manifold | 0.026 | APPROX | -0.00 |
| Q-0077 | Will the governments of the USA and the PRC both announce by 10.01.2027 an … | 0.660 | Kalshi | 0.565 | APPROX | -0.10 |
| Q-0109 | Will a National Defense Authorization Act for FY2027 containing a numerical… | 0.350 | Kalshi | 0.625 | APPROX | **+0.28** |
| Q-0117 | Will the Dutch TTF front-month gas futures close above 100.00 EUR/MWh on an… | 0.257 | Kalshi | 0.28 | APPROX | +0.02 |
| Q-0118 | Will the Bank of Russia cut its key rate at the board meeting of 18.12.2026… | 0.213 | Kalshi | 0.065 | EXACT | -0.15 |
| Q-0121 | Will another meeting of government delegations of the USA, Ukraine and Russ… | 0.353 | Kalshi | 0.025 | APPROX | **-0.33** |
| Q-0122 | Will Pete Hegseth cease to hold the office of US Secretary of Defense (Secr… | 0.170 | Kalshi | 0.385 | EXACT | **+0.21** |
| Q-0122 | Will Pete Hegseth cease to hold the office of US Secretary of Defense (Secr… | 0.170 | Manifold | 0.08 | APPROX | -0.09 |
| Q-0128 | Will the FAO Food Price Index (FFPI) for November 2026 be lower than 133.9 … | 0.623 | Kalshi | 0.99 | APPROX | **+0.37** |
| Q-0141 | Will representatives of the US and Iranian governments meet in person in th… | 0.050 | Kalshi | 0.075 | APPROX | +0.02 |
| Q-0142 | Will the FOMC raise the federal funds target range at its meeting of 08-09.… | 0.713 | Kalshi | 0.98 | EXACT | **+0.27** |
| Q-0142 | Will the FOMC raise the federal funds target range at its meeting of 08-09.… | 0.713 | Good Judgment Open | 0.895 | EXACT | +0.18 |
| Q-0143 | Will a lapse in US federal appropriations (a government shutdown) begin on … | 0.160 | Kalshi | 0.195 | APPROX | +0.04 |
| Q-0143 | Will a lapse in US federal appropriations (a government shutdown) begin on … | 0.160 | Manifold | 0.24 | EXACT | +0.08 |
| Q-0151 | Will any state conduct a nuclear explosive test between 02.12.2026 and 31.1… | 0.063 | Manifold | 0.049 | APPROX | -0.01 |
| Q-0176 | Will S&P Global Ratings, Moody's or Fitch downgrade the long-term sovereign… | 0.120 | Kalshi | 0.0195 | APPROX | -0.10 |
| Q-0178 | Will a lapse in US federal appropriations (a government shutdown) begin on … | 0.343 | Kalshi | 0.195 | APPROX | -0.15 |

## 3. Discrepancies |AGG_RT − crowd| ≥ 0.20 — hypotheses (material for review, not grounds for change)

| ID | Match | Δ | Hypothesis about the cause |
|---|---|---|---|
| Q-0017 (ECB hike 17.12) | EXACT (Kalshi, GJO) | +0.49 / +0.31 | Both crowds stayed with a December hike after the 3.7% flash, as the red team argued (RT-01, B-02). Lenses A and C read the flash as decisive; the red-team adjustment was capped by the ±0.15 limit. Same question and direction as the edition 03 discrepancy — candidate pattern for L2/L3: two lenses under-weight a central bank's stated cycle against one data print. Liquidity: about 16k contracts on Kalshi. |
| Q-0142 (FOMC hike 09.12) | EXACT (Kalshi) | +0.27 | The Kalshi hike buckets are among the deepest markets checked (millions of contracts); GJO is closer to us (+0.18). Possible causes: the lenses discount a hike for reasons the market does not share, or data released after the cutoff. Recurs from edition 03. |
| Q-0122 (Hegseth out by 31.03.2027) | EXACT (Kalshi) | +0.21 | The market's term structure rises steeply after the turn of the year, while its own end-2026 contract (and the Manifold end-2026 market) sit below our value; the lenses may have treated departure mostly as a 2026 question and under-weighted the first quarter of 2027. Liquidity high (about 347k contracts). |
| Q-0019 (22nd EU package by 31.12) | EXACT (Kalshi) | +0.21 | Liquidity negligible (20 contracts, wide spread); the Manifold EXACT market (3 traders) is closer to us (+0.10). Weak evidence of a real discrepancy. |
| Q-0128 (FFPI November below 133.9) | APPROX (Kalshi) | +0.37 | The market's strike ladder centres the November index around 131; the lenses gave the October level persistence weight. Likely cause: the market prices the November moves of the FAO sub-indices from commodity prices that no lens computed. Strike 134.0 vs our 133.9 — not EXACT, but the difference is immaterial at these prices. Resolves about 04.12. |
| Q-0109 (NDAA with EUCOM floor) | APPROX (Kalshi) | +0.28 | Different criterion: the market asks only whether an NDAA becomes law by 01.01; ours also needs a numerical floor on forces in the EUCOM area in the enacted text. The market is an upper bound; no difference in judgement can be read from it. |
| Q-0121 (US–UA–RU delegations meet by 31.12) | APPROX (Kalshi) | −0.33 | Different criterion: the market asks for Trump, Zelenskyy and Putin in person; ours counts government delegations. The market is a lower bound; no difference in judgement can be read from it. |

Other notes:
- Q-0118 (Bank of Russia cut 18.12): Δ −0.15 against an EXACT market of moderate depth; the meeting date is DISP (18.12 vs 15.12, 05 §6) — stage 01 must settle it before scoring.
- Q-0178 / Q-0143 (shutdown): the Kalshi contract asks about a shutdown in force on 12.12 only; for Q-0178 (window to 28.02.2027) it is a lower bound, and our higher value is consistent with it. The Manifold EXACT market for Q-0143 has 3 traders.
- Q-0176 (US downgrade): the market covers only December 2026 of our 13-month window — a lower bound.
- Only EXACT matches enter the scores (methodology v1.0 §6); APPROX rows are context only.
