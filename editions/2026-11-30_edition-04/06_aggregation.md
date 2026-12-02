# Stage 06 — Aggregation (edition 04, state 30.11.2026)

Input: `registry/questions.csv` (100 ACTIVE questions), `registry/forecasts.csv` (runs A, B, C of edition 04), `05_red_team.md` §2–§3, evidence records cited there (B-02 in `04_forecasts_B.md`; RT-01 in `05_red_team.md` §8; G3-027 in `02_facts/G3.md`; G2-007 in `02_facts/G2.md`). Stage run on 02.12.2026 from 14:50 (CET), AUTO mode (autopilot), model claude-opus-5-5. Methodology v1.1 (§6 = v1.0 §5).

Completeness check: all 100 active questions have a forecast from each of the three lenses (A, B, C), all dated 2026-12-01; no lens row for a non-active question; no edition 04 AGG or AGG_RT row existed before this stage — aggregation permitted. The AGG values recomputed here match table 05 §2.1 for all 100 questions (0 differences). Shadow runs B2 and QNT are not part of AGG or AGG_RT.

Recording convention (as in editions 01–03): AGG = arithmetic mean of A, B, C, recorded to 0.001 (no additional rounding). AGG_RT = AGG + accepted adjustment (exact, 0.001), clipped to 0.01–0.99; without an adjustment AGG_RT = AGG. The AGG_RT values in table 05 §3 are presentational roundings of the same numbers. Analytic confidence of AGG and AGG_RT = median of the three lenses' confidence. Key indicator = the question's `key_indicator` in `questions.csv`. Registry date of the AGG/AGG_RT rows: 2026-12-01 (date of INFO_CUTOFF 01.12.2026 16:15, the same as the lens rows).

## 1. Red-team adjustments — decisions

Acceptance criteria (methodology v1.0 §5, kept by v1.1 §6; prompt 06 step 1.2): |adjustment| ≤ 0.15 and specific evidence or an identified logical error.

| ID | AGG | adjustment | AGG_RT | type (05) | decision | basis |
|---|---|---|---|---|---|---|
| Q-0017 | 0.333 | +0.15 | 0.483 | evidence | ACCEPTED | ECB mid-cycle: +25 bp in June and September, hold in October, deposit 2.50%; 17.12 is a projection meeting (G3-027). Reuters poll of 10–12.11: all 71 economists expect a December hike (B-02). After the 3.7% flash of 01.12, money markets still expected a December hike (RT-01, CNBC 01.12, before the cutoff). Lens C's "open a hiking cycle" contradicts G3-027 (a factual error). Adjustment equals the limit, does not exceed it |
| Q-0010 | 0.817 | +0.05 | 0.867 | evidence | ACCEPTED | YES needs an average draw of 0.305 pp a day over 33 gas days (65.06% on 29.11 → below 55.0% on 01.01); the last measured week ran at 0.55 pp a day (harvested AGSI+ 68.89 → 65.06, 22–29.11; G2-007); the lowest past-December pace cited by the lenses is 0.35 pp a day. Within the limit |

**Rejected adjustments: none.** Neither proposal exceeds ±0.15 and each cites identified evidence records, all dated on or before INFO_CUTOFF. Questions the red team considered and itself left unadjusted (Q-0165, Q-0109, Q-0148, Q-0169, Q-0182, Q-0183, Q-0142) have AGG_RT = AGG.

Notes on the record:
- Accepting an adjustment does not mean the evidence was re-verified in stage 06 — the stage checks the formal requirements (limit, presence of evidence or an error) and that the cited records exist in the edition files (all four do: B-02, RT-01, G3-027, G2-007).
- Q-0017: the ±0.15 limit, not the evidence, determines the size (05 §2.4, §3), and the same question received the same +0.15 in edition 03. A repeated limit-sized correction of the same lenses on one question is material for learning steps L2/L3 and the quarterly review. Methodology v1.1 is frozen — no deviation.
- Q-0017 is the only question with a lens spread above 0.30 (05 §2.4).
- Net sum of accepted adjustments: +0.20; the mean over 100 questions shifts from 0.259 (AGG) to 0.261 (AGG_RT). Questions with AGG_RT ≠ AGG: 2. No clipping was needed (no value outside 0.01–0.99).

## 2. Triviality test (methodology v1.0 §3.8, kept by v1.1 §4.9)

Rule: at most 20% of active questions may have AGG_RT below 0.05 or above 0.95.

Result: **18 of 100 (18.0%) — rule met**, close to the limit. All 18 are below 0.05; none is above 0.95.

| below 0.05 | IDs |
|---|---|
| PANEL (12) | Q-0001, Q-0002, Q-0007, Q-0012, Q-0024, Q-0027, Q-0028, Q-0036, Q-0038, Q-0124, Q-0153, Q-0155 |
| OPEN (6) | Q-0069, Q-0073, Q-0096, Q-0106, Q-0112, Q-0145 |

ASSESSMENT: the share rose from 8.4% in edition 03 to 18.0%. Two thirds (12 of 18) are panel questions, many on the HORMUZ, EASTERN_FLANK and OIL_PRICE clusters with a deadline of 31.12.2026, which drift toward NO as their window runs out; Q-0145 is a NO outcome known at the cutoff (05 §6). 14 of the 18 leave the bank at their deadlines by 31.12.2026 (Q-0124 deadline 30.11, Q-0145 deadline 03.12); Q-0073, Q-0112, Q-0153 and Q-0155 run into 2027. For stage 03 of edition 05: the margin to the rule is 2 questions — new questions should favour uncertain outcomes (rule §3.8: "add harder questions" applies only if exceeded; not exceeded here).

## 3. Shadow run QNT (framework 1.9, WP-10)

`python3 tools/quant.py forecast --edition 04 --cutoff 2026-12-01 --append`: **10 QNT rows** appended (Q-0007, Q-0008, Q-0115, Q-0170, Q-0171, Q-0172, Q-0173, Q-0174, Q-0175, Q-0177); 2 mapped questions skipped (Q-0161, Q-0162: annual series `milex_pct_gdp:RUS` has 1 change, 120 needed). QNT never enters AGG or AGG_RT; it is frozen with the rest in step 2.

Note for stage 01 / stage 08 (no forecast changed): for Q-0007 the QNT tool reports the condition as "already met in the window" because its proxy, the FRED Brent spot series, reads 120.92 USD/bbl on 24.09.2026 (harvested `fred_brent`). The question resolves on the ICE front-month **settlement** price, not on the spot proxy; whether the front month settled above 120.00 on any day from 24.09 must be checked against ICE or the named fallbacks by stage 01/I. If it did, the question was determined before the cutoff and none of stages 03–05 caught it (05 §6 lists no YES). The proxy mapping in `registry/quant_map.csv` is a known approximation (its note says so).

## 4. Table of AGG and AGG_RT (100 questions)

| ID | vector | cluster | A | B | C | spread | AGG | RT adjustment | AGG_RT | confidence |
|---|---|---|---|---|---|---|---|---|---|---|
| Q-0001 | MIL | RU_MOBILIZATION | 0.01 | 0.02 | 0.02 | 0.01 | 0.017 | — | **0.017** | medium |
| Q-0002 | MIL | EASTERN_FLANK | 0.04 | 0.04 | 0.05 | 0.01 | 0.043 | — | **0.043** | medium |
| Q-0003 | MIL | US_EUROPE | 0.06 | 0.08 | 0.07 | 0.02 | 0.070 | — | **0.070** | medium |
| Q-0005 | MIL | TAIWAN | 0.25 | 0.23 | 0.28 | 0.05 | 0.253 | — | **0.253** | low |
| Q-0007 | ENE | OIL_PRICE | 0.02 | 0.04 | 0.02 | 0.02 | 0.027 | — | **0.027** | medium |
| Q-0008 | ENE | OIL_PRICE | 0.11 | 0.30 | 0.20 | 0.19 | 0.203 | — | **0.203** | low |
| Q-0010 | ENE | EU_ENERGY | 0.85 | 0.85 | 0.75 | 0.10 | 0.817 | +0.05 | **0.867** | medium |
| Q-0012 | ECO | RU_SANCTIONS_US | 0.02 | 0.02 | 0.02 | 0.00 | 0.020 | — | **0.020** | high |
| Q-0015 | ECO | US_EU_TRADE | 0.13 | 0.14 | 0.14 | 0.01 | 0.137 | — | **0.137** | low |
| Q-0016 | FIN | RATES_PL | 0.07 | 0.12 | 0.07 | 0.05 | 0.087 | — | **0.087** | medium |
| Q-0017 | FIN | RATES_ECB | 0.12 | 0.78 | 0.10 | 0.68 | 0.333 | +0.15 | **0.483** | medium |
| Q-0018 | FIN | CN_SECONDARY_SANCTIONS | 0.07 | 0.05 | 0.07 | 0.02 | 0.063 | — | **0.063** | medium |
| Q-0019 | FIN | RU_SANCTIONS_EU | 0.33 | 0.40 | 0.25 | 0.15 | 0.327 | — | **0.327** | low |
| Q-0023 | TEC | US_CHINA_TECH | 0.08 | 0.12 | 0.10 | 0.04 | 0.100 | — | **0.100** | medium |
| Q-0024 | TEC | US_CHINA_TECH | 0.02 | 0.03 | 0.03 | 0.01 | 0.027 | — | **0.027** | medium |
| Q-0027 | DIP | EASTERN_FLANK | 0.04 | 0.05 | 0.05 | 0.01 | 0.047 | — | **0.047** | medium |
| Q-0028 | DIP | HORMUZ | 0.03 | 0.02 | 0.03 | 0.01 | 0.027 | — | **0.027** | medium |
| Q-0032 | DOM | IRAN_LEADERSHIP | 0.07 | 0.03 | 0.06 | 0.04 | 0.053 | — | **0.053** | medium |
| Q-0034 | DOM | VENEZUELA | 0.30 | 0.30 | 0.28 | 0.02 | 0.293 | — | **0.293** | low |
| Q-0035 | DOM | SAHEL | 0.05 | 0.04 | 0.06 | 0.02 | 0.050 | — | **0.050** | low |
| Q-0036 | INF | HORMUZ | 0.02 | 0.02 | 0.01 | 0.01 | 0.017 | — | **0.017** | high |
| Q-0038 | INF | HORMUZ | 0.03 | 0.03 | 0.03 | 0.00 | 0.030 | — | **0.030** | medium |
| Q-0040 | INF | BALTIC_INFRA | 0.47 | 0.62 | 0.60 | 0.15 | 0.563 | — | **0.563** | low |
| Q-0068 | MIL | BAB_EL_MANDAB | 0.07 | 0.05 | 0.06 | 0.02 | 0.060 | — | **0.060** | medium |
| Q-0069 | MIL | TAIWAN | 0.04 | 0.06 | 0.04 | 0.02 | 0.047 | — | **0.047** | medium |
| Q-0070 | FIN | PL_FINANCE | 0.37 | 0.33 | 0.35 | 0.04 | 0.350 | — | **0.350** | low |
| Q-0071 | FIN | UA_FUNDING | 0.17 | 0.05 | 0.08 | 0.12 | 0.100 | — | **0.100** | medium |
| Q-0072 | DIP | CAUCASUS | 0.13 | 0.10 | 0.12 | 0.03 | 0.117 | — | **0.117** | medium |
| Q-0073 | MIL | UA_FRONT | 0.03 | 0.03 | 0.03 | 0.00 | 0.030 | — | **0.030** | medium |
| Q-0077 | ECO | US_CHINA_TRADE | 0.68 | 0.65 | 0.65 | 0.03 | 0.660 | — | **0.660** | medium |
| Q-0096 | DOM | IRAN_LEADERSHIP | 0.03 | 0.03 | 0.03 | 0.00 | 0.030 | — | **0.030** | medium |
| Q-0103 | TEC | URANIUM | 0.10 | 0.12 | 0.11 | 0.02 | 0.110 | — | **0.110** | low |
| Q-0106 | ENE | OIL_PRICE | 0.02 | 0.02 | 0.02 | 0.00 | 0.020 | — | **0.020** | high |
| Q-0107 | ENE | PL_FUELS | 0.05 | 0.06 | 0.06 | 0.01 | 0.057 | — | **0.057** | medium |
| Q-0108 | ECO | US_CHINA_TRADE | 0.06 | 0.06 | 0.08 | 0.02 | 0.067 | — | **0.067** | medium |
| Q-0109 | DOM | US_EUROPE | 0.30 | 0.50 | 0.25 | 0.25 | 0.350 | — | **0.350** | low |
| Q-0110 | DIP | UA_TALKS | 0.09 | 0.07 | 0.10 | 0.03 | 0.087 | — | **0.087** | medium |
| Q-0111 | DIP | GREENLAND | 0.90 | 0.85 | 0.88 | 0.05 | 0.877 | — | **0.877** | medium |
| Q-0112 | FIN | US_CHINA_FIN | 0.02 | 0.02 | 0.03 | 0.01 | 0.023 | — | **0.023** | medium |
| Q-0113 | MIL | UA_FRONT | 0.15 | 0.13 | 0.10 | 0.05 | 0.127 | — | **0.127** | low |
| Q-0114 | MIL | US_EUROPE | 0.34 | 0.38 | 0.35 | 0.04 | 0.357 | — | **0.357** | low |
| Q-0115 | ENE | OIL_PRICE | 0.23 | 0.37 | 0.28 | 0.14 | 0.293 | — | **0.293** | low |
| Q-0117 | ENE | EU_ENERGY | 0.24 | 0.25 | 0.28 | 0.04 | 0.257 | — | **0.257** | low |
| Q-0118 | FIN | RATES_RU | 0.17 | 0.25 | 0.22 | 0.08 | 0.213 | — | **0.213** | medium |
| Q-0119 | TEC | CN_RARE_EARTHS | 0.72 | 0.75 | 0.70 | 0.05 | 0.723 | — | **0.723** | medium |
| Q-0120 | TEC | CN_RARE_EARTHS | 0.05 | 0.05 | 0.06 | 0.01 | 0.053 | — | **0.053** | medium |
| Q-0121 | DIP | UA_TALKS | 0.35 | 0.38 | 0.33 | 0.05 | 0.353 | — | **0.353** | low |
| Q-0122 | DOM | US_ELECTIONS | 0.14 | 0.12 | 0.25 | 0.13 | 0.170 | — | **0.170** | low |
| Q-0123 | DOM | RS_GOVERNMENT | 0.15 | 0.15 | 0.15 | 0.00 | 0.150 | — | **0.150** | low |
| Q-0124 | INF | HORMUZ | 0.04 | 0.03 | 0.05 | 0.02 | 0.040 | — | **0.040** | medium |
| Q-0125 | INF | PANAMA | 0.40 | 0.35 | 0.33 | 0.07 | 0.360 | — | **0.360** | low |
| Q-0126 | ENE | OIL_PRICE | 0.88 | 0.85 | 0.80 | 0.08 | 0.843 | — | **0.843** | medium |
| Q-0128 | ECO | FOOD | 0.65 | 0.60 | 0.62 | 0.05 | 0.623 | — | **0.623** | low |
| Q-0140 | MIL | IRAN_WAR | 0.38 | 0.40 | 0.35 | 0.05 | 0.377 | — | **0.377** | low |
| Q-0141 | DIP | HORMUZ | 0.05 | 0.06 | 0.04 | 0.02 | 0.050 | — | **0.050** | medium |
| Q-0142 | FIN | RATES_FED | 0.70 | 0.82 | 0.62 | 0.20 | 0.713 | — | **0.713** | medium |
| Q-0143 | ECO | US_FISCAL | 0.13 | 0.20 | 0.15 | 0.07 | 0.160 | — | **0.160** | low |
| Q-0144 | MIL | US_EUROPE | 0.07 | 0.10 | 0.05 | 0.05 | 0.073 | — | **0.073** | medium |
| Q-0145 | ECO | RATES_ECB | 0.01 | 0.01 | 0.01 | 0.00 | 0.010 | — | **0.010** | high |
| Q-0146 | DOM | IL_GOVERNMENT | 0.62 | 0.72 | 0.60 | 0.12 | 0.647 | — | **0.647** | medium |
| Q-0147 | TEC | US_CHINA_TECH | 0.62 | 0.68 | 0.63 | 0.06 | 0.643 | — | **0.643** | medium |
| Q-0148 | ENE | PL_FUELS | 0.38 | 0.50 | 0.55 | 0.17 | 0.477 | — | **0.477** | low |
| Q-0149 | DIP | UA_TALKS | 0.13 | 0.10 | 0.15 | 0.05 | 0.127 | — | **0.127** | low |
| Q-0150 | TEC | URANIUM | 0.55 | 0.55 | 0.58 | 0.03 | 0.560 | — | **0.560** | low |
| Q-0151 | MIL | ARMS_CONTROL | 0.06 | 0.07 | 0.06 | 0.01 | 0.063 | — | **0.063** | low |
| Q-0152 | DIP | ARMS_CONTROL | 0.22 | 0.35 | 0.30 | 0.13 | 0.290 | — | **0.290** | low |
| Q-0153 | INF | TAIWAN | 0.03 | 0.04 | 0.04 | 0.01 | 0.037 | — | **0.037** | low |
| Q-0154 | MIL | TAIWAN | 0.17 | 0.18 | 0.22 | 0.05 | 0.190 | — | **0.190** | low |
| Q-0155 | DIP | EASTERN_FLANK | 0.02 | 0.03 | 0.02 | 0.01 | 0.023 | — | **0.023** | medium |
| Q-0156 | DIP | EASTERN_FLANK | 0.12 | 0.12 | 0.11 | 0.01 | 0.117 | — | **0.117** | low |
| Q-0157 | DIP | UA_TALKS | 0.20 | 0.13 | 0.20 | 0.07 | 0.177 | — | **0.177** | low |
| Q-0158 | DIP | UA_TALKS | 0.65 | 0.65 | 0.60 | 0.05 | 0.633 | — | **0.633** | low |
| Q-0159 | ENE | UA_TALKS | 0.20 | 0.12 | 0.22 | 0.10 | 0.180 | — | **0.180** | low |
| Q-0160 | MIL | US_EUROPE | 0.15 | 0.15 | 0.22 | 0.07 | 0.173 | — | **0.173** | low |
| Q-0161 | ECO | DEFENCE_SPENDING | 0.68 | 0.55 | 0.52 | 0.16 | 0.583 | — | **0.583** | low |
| Q-0162 | ECO | DEFENCE_SPENDING | 0.08 | 0.06 | 0.08 | 0.02 | 0.073 | — | **0.073** | low |
| Q-0163 | ECO | FOOD | 0.65 | 0.62 | 0.62 | 0.03 | 0.630 | — | **0.630** | low |
| Q-0164 | ECO | FOOD | 0.07 | 0.14 | 0.05 | 0.09 | 0.087 | — | **0.087** | low |
| Q-0165 | MIL | EASTERN_FLANK | 0.70 | 0.68 | 0.65 | 0.05 | 0.677 | — | **0.677** | medium |
| Q-0166 | DIP | EASTERN_FLANK | 0.08 | 0.10 | 0.10 | 0.02 | 0.093 | — | **0.093** | medium |
| Q-0167 | TEC | US_CHINA_TECH | 0.30 | 0.33 | 0.25 | 0.08 | 0.293 | — | **0.293** | low |
| Q-0168 | TEC | US_CHINA_TECH | 0.45 | 0.50 | 0.50 | 0.05 | 0.483 | — | **0.483** | low |
| Q-0169 | MIL | IRAN_WAR | 0.35 | 0.28 | 0.22 | 0.13 | 0.283 | — | **0.283** | low |
| Q-0170 | ENE | OIL_PRICE | 0.80 | 0.74 | 0.73 | 0.07 | 0.757 | — | **0.757** | low |
| Q-0171 | ENE | OIL_PRICE | 0.42 | 0.47 | 0.43 | 0.05 | 0.440 | — | **0.440** | low |
| Q-0172 | ENE | OIL_PRICE | 0.13 | 0.22 | 0.19 | 0.09 | 0.180 | — | **0.180** | low |
| Q-0173 | FIN | PLN | 0.69 | 0.68 | 0.68 | 0.01 | 0.683 | — | **0.683** | low |
| Q-0174 | FIN | PLN | 0.45 | 0.37 | 0.42 | 0.08 | 0.413 | — | **0.413** | low |
| Q-0175 | FIN | PLN | 0.20 | 0.12 | 0.18 | 0.08 | 0.167 | — | **0.167** | low |
| Q-0176 | FIN | US_FISCAL | 0.12 | 0.12 | 0.12 | 0.00 | 0.120 | — | **0.120** | low |
| Q-0177 | FIN | US_FISCAL | 0.38 | 0.45 | 0.40 | 0.07 | 0.410 | — | **0.410** | low |
| Q-0178 | ECO | US_FISCAL | 0.33 | 0.32 | 0.38 | 0.06 | 0.343 | — | **0.343** | low |
| Q-0179 | DIP | US_CHINA_SUMMITS | 0.35 | 0.35 | 0.33 | 0.02 | 0.343 | — | **0.343** | low |
| Q-0180 | TEC | CN_RARE_EARTHS | 0.65 | 0.70 | 0.65 | 0.05 | 0.667 | — | **0.667** | medium |
| Q-0181 | DIP | US_CHINA_SUMMITS | 0.12 | 0.12 | 0.08 | 0.04 | 0.107 | — | **0.107** | low |
| Q-0182 | MIL | US_EUROPE | 0.50 | 0.60 | 0.50 | 0.10 | 0.533 | — | **0.533** | low |
| Q-0183 | MIL | US_EUROPE | 0.28 | 0.30 | 0.28 | 0.02 | 0.287 | — | **0.287** | low |
| Q-0184 | MIL | KOREA | 0.12 | 0.10 | 0.10 | 0.02 | 0.107 | — | **0.107** | low |
| Q-0185 | MIL | TAIWAN | 0.18 | 0.20 | 0.24 | 0.06 | 0.207 | — | **0.207** | low |
| Q-0186 | MIL | EASTERN_FLANK | 0.10 | 0.10 | 0.09 | 0.01 | 0.097 | — | **0.097** | low |

Rows appended to `registry/forecasts.csv`: 100 AGG + 100 AGG_RT (via `pipeline.py append-forecasts`, validated), plus 10 QNT rows; existing rows unchanged (`git diff --numstat`: 210 insertions, 0 deletions).
