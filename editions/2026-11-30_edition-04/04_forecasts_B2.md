# Edition 04 — Stage 04 B2 "base rates only" (shadow run; never enters AGG or AGG_RT)

- Model: claude-opus-5-5 · run date 02.12.2026 · INFO_CUTOFF date 01.12.2026 (`pipeline.py cutoff`); every row carries date 2026-12-01.
- Input used, and nothing else: `registry/questions.csv` (100 ACTIVE questions), `pipeline.py cutoff`, `04_base_rates.csv` (built 02.12.2026 with `tools/scores.py --base-rates`, 77 closed questions), and the `higher_threshold` rows of `registry/relations.csv` (ladder membership only, needed for step 5). No web, no facts, no analysis, no forecasts. The own-rows check (pipeline lens-rows) for B2 printed the header only: this is the first B2 run, so every row is a first B2 forecast (no change to report).
- Family rule: vector × horizon band (days from creation to deadline: ≤14, ≤100, >100) × `p_status_quo`. Every family row in the base-rates file has n < 10, so no question uses the family level. The file has no row for the >100 band (no closed question had such a window yet), so >100 questions fall to the `sq` level. `sq 0.90` has n = 3, so `p_status_quo` 0.90 questions fall to `all`.
- Step 3 (time scaling p = 1 − (1 − r)^(days left / full window days), days left counted from the cutoff date) is applied to questions whose YES needs an event within a window. Not scaled, and named in the line: single readings on a fixed date; `p_status_quo` 0.90 questions (YES is the status-quo path); CONDITIONAL questions (`p_status_quo` 0.50; the response window starts at the trigger); a single scheduled decision date still ahead (Q-0118, Q-0142); a window that ended before the cutoff with the outcome not visible to B2 (Q-0124).
- Step 5 (LEVEL ladders, owner decision 02.12.2026): ladders checked; one non-monotonic ladder (Q-0163/Q-0164) set to the common mean of the violating rungs.
- Analytic confidence: low for every question. Key indicator: the question's resolution source.

## Forecasts

| ID | vector | window days (full/left) | band | level used (n) | r | step 3 | p | confidence |
|---|---|---|---|---|---|---|---|---|
| Q-0001 | MIL | 99/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/99)=0.201 | 0.20 | low |
| Q-0002 | MIL | 99/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/99)=0.201 | 0.20 | low |
| Q-0003 | MIL | 189/120 | >100 | sq 0.10 (64) | 0.394 | event needed in window, scaled 1-(1-0.394)^(120/189)=0.272 | 0.27 | low |
| Q-0005 | MIL | 189/120 | >100 | sq 0.10 (64) | 0.394 | event needed in window, scaled 1-(1-0.394)^(120/189)=0.272 | 0.27 | low |
| Q-0007 | ENE | 99/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/99)=0.201 | 0.20 | low |
| Q-0008 | ENE | 99/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/99)=0.201 | 0.20 | low |
| Q-0010 | ENE | 100/31 | <=100 | band_sq <=100/0.10 (19) | 0.524 | single reading on a fixed date, no time scaling | 0.52 | low |
| Q-0012 | ECO | 99/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/99)=0.201 | 0.20 | low |
| Q-0015 | ECO | 189/120 | >100 | sq 0.10 (64) | 0.394 | event needed in window, scaled 1-(1-0.394)^(120/189)=0.272 | 0.27 | low |
| Q-0016 | FIN | 99/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/99)=0.201 | 0.20 | low |
| Q-0017 | FIN | 99/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/99)=0.201 | 0.20 | low |
| Q-0018 | FIN | 189/120 | >100 | sq 0.10 (64) | 0.394 | event needed in window, scaled 1-(1-0.394)^(120/189)=0.272 | 0.27 | low |
| Q-0019 | FIN | 99/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/99)=0.201 | 0.20 | low |
| Q-0023 | TEC | 99/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/99)=0.201 | 0.20 | low |
| Q-0024 | TEC | 99/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/99)=0.201 | 0.20 | low |
| Q-0027 | DIP | 99/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/99)=0.201 | 0.20 | low |
| Q-0028 | DIP | 99/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/99)=0.201 | 0.20 | low |
| Q-0032 | DOM | 99/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/99)=0.201 | 0.20 | low |
| Q-0034 | DOM | 189/120 | >100 | sq 0.10 (64) | 0.394 | event needed in window, scaled 1-(1-0.394)^(120/189)=0.272 | 0.27 | low |
| Q-0035 | DOM | 189/120 | >100 | sq 0.10 (64) | 0.394 | event needed in window, scaled 1-(1-0.394)^(120/189)=0.272 | 0.27 | low |
| Q-0036 | INF | 99/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/99)=0.201 | 0.20 | low |
| Q-0038 | INF | 99/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/99)=0.201 | 0.20 | low |
| Q-0040 | INF | 189/120 | >100 | sq 0.10 (64) | 0.394 | event needed in window, scaled 1-(1-0.394)^(120/189)=0.272 | 0.27 | low |
| Q-0068 | MIL | 99/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/99)=0.201 | 0.20 | low |
| Q-0069 | MIL | 99/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/99)=0.201 | 0.20 | low |
| Q-0070 | FIN | 189/120 | >100 | sq 0.10 (64) | 0.394 | event needed in window, scaled 1-(1-0.394)^(120/189)=0.272 | 0.27 | low |
| Q-0071 | FIN | 280/211 | >100 | sq 0.10 (64) | 0.394 | event needed in window, scaled 1-(1-0.394)^(211/280)=0.314 | 0.31 | low |
| Q-0072 | DIP | 280/211 | >100 | sq 0.10 (64) | 0.394 | event needed in window, scaled 1-(1-0.394)^(211/280)=0.314 | 0.31 | low |
| Q-0073 | MIL | 280/211 | >100 | sq 0.10 (64) | 0.394 | event needed in window, scaled 1-(1-0.394)^(211/280)=0.314 | 0.31 | low |
| Q-0077 | ECO | 95/40 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(40/95)=0.268 | 0.27 | low |
| Q-0096 | DOM | 85/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/85)=0.230 | 0.23 | low |
| Q-0103 | TEC | 85/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/85)=0.230 | 0.23 | low |
| Q-0106 | ENE | 85/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/85)=0.230 | 0.23 | low |
| Q-0107 | ENE | 85/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/85)=0.230 | 0.23 | low |
| Q-0108 | ECO | 85/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/85)=0.230 | 0.23 | low |
| Q-0109 | DOM | 85/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/85)=0.230 | 0.23 | low |
| Q-0110 | DIP | 266/211 | >100 | sq 0.10 (64) | 0.394 | event needed in window, scaled 1-(1-0.394)^(211/266)=0.328 | 0.33 | low |
| Q-0111 | DIP | 266/211 | >100 | sq 0.10 (64) | 0.394 | event needed in window, scaled 1-(1-0.394)^(211/266)=0.328 | 0.33 | low |
| Q-0112 | FIN | 175/120 | >100 | sq 0.10 (64) | 0.394 | event needed in window, scaled 1-(1-0.394)^(120/175)=0.291 | 0.29 | low |
| Q-0113 | MIL | 175/120 | >100 | sq 0.10 (64) | 0.394 | event needed in window, scaled 1-(1-0.394)^(120/175)=0.291 | 0.29 | low |
| Q-0114 | MIL | 175/120 | >100 | sq 0.10 (64) | 0.394 | event needed in window, scaled 1-(1-0.394)^(120/175)=0.291 | 0.29 | low |
| Q-0115 | ENE | 266/211 | >100 | sq 0.10 (64) | 0.394 | event needed in window, scaled 1-(1-0.394)^(211/266)=0.328 | 0.33 | low |
| Q-0117 | ENE | 45/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/45)=0.390 | 0.39 | low |
| Q-0118 | FIN | 32/17 | <=100 | band_sq <=100/0.10 (19) | 0.524 | single scheduled decision date still ahead, whole opportunity remains, no time scaling | 0.52 | low |
| Q-0119 | TEC | 55/40 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(40/55)=0.417 | 0.42 | low |
| Q-0120 | TEC | 45/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/45)=0.390 | 0.39 | low |
| Q-0121 | DIP | 45/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/45)=0.390 | 0.39 | low |
| Q-0122 | DOM | 135/120 | >100 | sq 0.10 (64) | 0.394 | event needed in window, scaled 1-(1-0.394)^(120/135)=0.359 | 0.36 | low |
| Q-0123 | DOM | 45/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/45)=0.390 | 0.39 | low |
| Q-0124 | INF | 14/-1 | <=14 | band_sq <=14/0.10 (45) | 0.34 | window ended before cutoff and the outcome is not visible to B2, no time scaling | 0.34 | low |
| Q-0125 | INF | 45/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/45)=0.390 | 0.39 | low |
| Q-0126 | ENE | 14/-1 | <=14 | all (77) | 0.468 | YES is the status-quo path (p_status_quo 0.90), no time scaling | 0.47 | low |
| Q-0128 | ECO | 21/6 | <=100 | band_sq <=100/0.10 (19) | 0.524 | single reading on a fixed date, no time scaling | 0.52 | low |
| Q-0140 | MIL | 45/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/45)=0.390 | 0.39 | low |
| Q-0141 | DIP | 45/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/45)=0.390 | 0.39 | low |
| Q-0142 | FIN | 23/8 | <=100 | band_sq <=100/0.10 (19) | 0.524 | single scheduled decision date still ahead, whole opportunity remains, no time scaling | 0.52 | low |
| Q-0143 | ECO | 45/30 | <=100 | all (77) | 0.468 | YES is the status-quo path (p_status_quo 0.90), no time scaling | 0.47 | low |
| Q-0144 | MIL | 45/30 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(30/45)=0.390 | 0.39 | low |
| Q-0145 | ECO | 17/2 | <=100 | all (77) | 0.468 | YES is the status-quo path (p_status_quo 0.90), no time scaling | 0.47 | low |
| Q-0146 | DOM | 34/19 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(19/34)=0.340 | 0.34 | low |
| Q-0147 | TEC | 55/40 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(40/55)=0.417 | 0.42 | low |
| Q-0148 | ENE | 76/61 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, scaled 1-(1-0.524)^(61/76)=0.449 | 0.45 | low |
| Q-0149 | DIP | 135/120 | >100 | sq 0.10 (64) | 0.394 | event needed in window, scaled 1-(1-0.394)^(120/135)=0.359 | 0.36 | low |
| Q-0150 | TEC | 135/120 | >100 | sq 0.10 (64) | 0.394 | event needed in window, scaled 1-(1-0.394)^(120/135)=0.359 | 0.36 | low |
| Q-0151 | MIL | 395/395 | >100 | sq 0.10 (64) | 0.394 | event needed in window, 395 of 395 days left, factor 1 | 0.39 | low |
| Q-0152 | DIP | 89/89 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, 89 of 89 days left, factor 1 | 0.52 | low |
| Q-0153 | INF | 395/395 | >100 | sq 0.10 (64) | 0.394 | event needed in window, 395 of 395 days left, factor 1 | 0.39 | low |
| Q-0154 | MIL | 89/89 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, 89 of 89 days left, factor 1 | 0.52 | low |
| Q-0155 | DIP | 395/395 | >100 | sq 0.10 (64) | 0.394 | event needed in window, 395 of 395 days left, factor 1 | 0.39 | low |
| Q-0156 | DIP | 89/89 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, 89 of 89 days left, factor 1 | 0.52 | low |
| Q-0157 | DIP | 395/395 | >100 | sq 0.10 (64) | 0.394 | event needed in window, 395 of 395 days left, factor 1 | 0.39 | low |
| Q-0158 | DIP | 89/89 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, 89 of 89 days left, factor 1 | 0.52 | low |
| Q-0159 | ENE | 89/89 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, 89 of 89 days left, factor 1 | 0.52 | low |
| Q-0160 | MIL | 395/395 | >100 | sq 0.10 (64) | 0.394 | event needed in window, 395 of 395 days left, factor 1 | 0.39 | low |
| Q-0161 | ECO | 181/181 | >100 | all (77) | 0.468 | YES is the status-quo path (p_status_quo 0.90), no time scaling; ladder Q-0161/Q-0162 checked: monotonic, no adjustment | 0.47 | low |
| Q-0162 | ECO | 181/181 | >100 | sq 0.10 (64) | 0.394 | single reading on a fixed date, no time scaling; ladder Q-0161/Q-0162 checked: monotonic, no adjustment | 0.39 | low |
| Q-0163 | ECO | 95/95 | <=100 | all (77) | 0.468 | YES is the status-quo path (p_status_quo 0.90), no time scaling; ladder Q-0163/Q-0164 not monotonic under the rule; violating rungs Q-0163+Q-0164 set to their common mean 0.496 | 0.50 | low |
| Q-0164 | ECO | 95/95 | <=100 | band_sq <=100/0.10 (19) | 0.524 | single reading on a fixed date, no time scaling; ladder Q-0163/Q-0164 not monotonic under the rule; violating rungs Q-0163+Q-0164 set to their common mean 0.496 | 0.50 | low |
| Q-0165 | MIL | 89/89 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, 89 of 89 days left, factor 1 | 0.52 | low |
| Q-0166 | DIP | 96/96 | <=100 | sq 0.50 (10) | 0.75 | conditional: response window starts at the trigger, no time scaling | 0.75 | low |
| Q-0167 | TEC | 89/89 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, 89 of 89 days left, factor 1 | 0.52 | low |
| Q-0168 | TEC | 119/119 | >100 | sq 0.50 (10) | 0.75 | conditional: response window starts at the trigger, no time scaling | 0.75 | low |
| Q-0169 | MIL | 79/79 | <=100 | sq 0.50 (10) | 0.75 | conditional: response window starts at the trigger, no time scaling | 0.75 | low |
| Q-0170 | ENE | 120/120 | >100 | all (77) | 0.468 | YES is the status-quo path (p_status_quo 0.90), no time scaling; ladder Q-0170/Q-0171/Q-0172 checked: monotonic, no adjustment | 0.47 | low |
| Q-0171 | ENE | 120/120 | >100 | all (77) | 0.468 | YES is the status-quo path (p_status_quo 0.90), no time scaling; ladder Q-0170/Q-0171/Q-0172 checked: monotonic, no adjustment | 0.47 | low |
| Q-0172 | ENE | 120/120 | >100 | sq 0.10 (64) | 0.394 | single reading on a fixed date, no time scaling; ladder Q-0170/Q-0171/Q-0172 checked: monotonic, no adjustment | 0.39 | low |
| Q-0173 | FIN | 120/120 | >100 | all (77) | 0.468 | YES is the status-quo path (p_status_quo 0.90), no time scaling; ladder Q-0173/Q-0174/Q-0175 checked: monotonic, no adjustment | 0.47 | low |
| Q-0174 | FIN | 120/120 | >100 | sq 0.10 (64) | 0.394 | single reading on a fixed date, no time scaling; ladder Q-0173/Q-0174/Q-0175 checked: monotonic, no adjustment | 0.39 | low |
| Q-0175 | FIN | 120/120 | >100 | sq 0.10 (64) | 0.394 | single reading on a fixed date, no time scaling; ladder Q-0173/Q-0174/Q-0175 checked: monotonic, no adjustment | 0.39 | low |
| Q-0176 | FIN | 395/395 | >100 | sq 0.10 (64) | 0.394 | event needed in window, 395 of 395 days left, factor 1 | 0.39 | low |
| Q-0177 | FIN | 87/87 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, 87 of 87 days left, factor 1 | 0.52 | low |
| Q-0178 | ECO | 89/89 | <=100 | all (77) | 0.468 | YES is the status-quo path (p_status_quo 0.90), no time scaling | 0.47 | low |
| Q-0179 | DIP | 395/395 | >100 | sq 0.10 (64) | 0.394 | event needed in window, 395 of 395 days left, factor 1 | 0.39 | low |
| Q-0180 | TEC | 57/57 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, 57 of 57 days left, factor 1 | 0.52 | low |
| Q-0181 | DIP | 89/89 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, 89 of 89 days left, factor 1 | 0.52 | low |
| Q-0182 | MIL | 89/89 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, 89 of 89 days left, factor 1 | 0.52 | low |
| Q-0183 | MIL | 89/89 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, 89 of 89 days left, factor 1 | 0.52 | low |
| Q-0184 | MIL | 89/89 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, 89 of 89 days left, factor 1 | 0.52 | low |
| Q-0185 | MIL | 89/89 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, 89 of 89 days left, factor 1 | 0.52 | low |
| Q-0186 | MIL | 89/89 | <=100 | band_sq <=100/0.10 (19) | 0.524 | event needed in window, 89 of 89 days left, factor 1 | 0.52 | low |
