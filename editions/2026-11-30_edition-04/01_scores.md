# Accuracy scores

Resolved and scored questions: **86** (of which auto-verified: 19) · awaiting verification: 0 · void: 0

## Runs

| Run | N forecasts | Brier | Brier SQ (same set) | BSS vs SQ | Mean Brier per question |
|---|---|---|---|---|---|
| A | 106 | 0.183 | 0.379 | 0.516 | 0.179 |
| B | 106 | 0.179 | 0.379 | 0.528 | 0.175 |
| C | 106 | 0.181 | 0.379 | 0.522 | 0.176 |
| AGG | 106 | 0.179 | 0.379 | 0.529 | 0.174 |
| AGG_RT | 106 | 0.178 | 0.379 | 0.529 | 0.173 |

## AGG_RT vs crowd (EXACT matches only)

N pairs: 19 · Brier AGG_RT: 0.125 · Brier crowd: 0.137 · BSS vs crowd: 0.082

## AGG_RT calibration

| Bin | N | Mean p | YES frequency |
|---|---|---|---|
| 0–10% | 7 | 0.07 | 0.00 |
| 10–20% | 17 | 0.13 | 0.06 |
| 20–30% | 15 | 0.26 | 0.33 |
| 30–40% | 15 | 0.34 | 0.60 |
| 40–50% | 16 | 0.45 | 0.81 |
| 50–60% | 13 | 0.53 | 0.69 |
| 60–70% | 9 | 0.64 | 0.67 |
| 70–80% | 5 | 0.74 | 1.00 |
| 80–90% | 4 | 0.84 | 1.00 |
| 90–100% | 5 | 0.93 | 1.00 |

## AGG_RT directional bias (mean p − outcome; neutral ≈ 0)

| who_benefits | N | Mean signed error |
|---|---|---|
| US_WEST | 0 | n/a |
| EU | 3 | 0.090 |
| UKRAINE | 1 | 0.267 |
| RUSSIA | 2 | 0.177 |
| CHINA | 0 | n/a |
| IRAN | 0 | n/a |
| COMPROMISE | 10 | -0.221 |

## Clusters

| Group | N | Brier AGG_RT |
|---|---|---|
| BAB_EL_MANDAB | 4 | 0.308 |
| BG_ELECTIONS | 1 | 0.071 |
| BLACK_SEA | 2 | 0.289 |
| BRAZIL_ELECTIONS | 3 | 0.235 |
| CN_RARE_EARTHS | 8 | 0.116 |
| CN_SECONDARY_SANCTIONS | 1 | 0.194 |
| EASTERN_FLANK | 4 | 0.195 |
| ES_ELECTIONS | 1 | 0.098 |
| EU_ENERGY | 7 | 0.301 |
| FOOD | 2 | 0.254 |
| HORMUZ | 5 | 0.121 |
| IL_ELECTIONS | 1 | 0.284 |
| IRAN_WAR | 5 | 0.316 |
| KOREA | 2 | 0.154 |
| LATVIA_ELECTIONS | 1 | 0.033 |
| OIL_PRICE | 2 | 0.247 |
| OPEC | 1 | 0.080 |
| PANAMA | 2 | 0.367 |
| PLN | 3 | 0.198 |
| PL_FINANCE | 1 | 0.453 |
| PL_FUELS | 2 | 0.079 |
| PL_INFLATION | 3 | 0.180 |
| RATES_FED | 2 | 0.071 |
| RATES_RU | 3 | 0.030 |
| RU_DOMESTIC | 1 | 0.004 |
| RU_FINANCE | 1 | 0.260 |
| RU_SANCTIONS_EU | 3 | 0.041 |
| RU_SANCTIONS_US | 4 | 0.025 |
| TAIWAN | 3 | 0.210 |
| UA_EU | 1 | 0.267 |
| UA_FRONT | 3 | 0.112 |
| UA_FUNDING | 1 | 0.094 |
| UA_TALKS | 8 | 0.253 |
| UA_USA | 1 | 0.071 |
| US_CHINA_SUMMITS | 6 | 0.170 |
| US_CHINA_TECH | 1 | 0.062 |
| US_CHINA_TRADE | 3 | 0.127 |
| US_ELECTIONS | 3 | 0.068 |
| US_EUROPE | 1 | 0.040 |

Brier AGG_RT with a weight of 1 per cluster: **0.166**

## Vectors

| Group | N | Brier AGG_RT |
|---|---|---|
| DIP | 19 | 0.191 |
| DOM | 11 | 0.127 |
| ECO | 9 | 0.161 |
| ENE | 12 | 0.237 |
| FIN | 18 | 0.113 |
| INF | 11 | 0.230 |
| MIL | 17 | 0.238 |
| TEC | 9 | 0.110 |

## Editions (forecast made in)

| Group | N | Brier AGG_RT |
|---|---|---|
| 01 | 44 | 0.196 |
| 02 | 43 | 0.168 |
| 03 | 19 | 0.161 |

## Framework versions (registry/editions.csv)

| Group | N | Brier AGG_RT |
|---|---|---|
| 1.0.0 | 44 | 0.196 |
| 1.4.0 | 43 | 0.168 |
| 1.8.0 | 19 | 0.161 |

## Horizons (from forecast date to deadline)

| Group | N | Brier AGG_RT |
|---|---|---|
| >100 days | 3 | 0.336 |
| ≤100 days | 45 | 0.213 |
| ≤14 days | 58 | 0.143 |

## Auto-verified (independent automatic re-check, not reviewed by the user)

Q-0025, Q-0029, Q-0039, Q-0042, Q-0049, Q-0065, Q-0083, Q-0084, Q-0087, Q-0088, Q-0094, Q-0095, Q-0097, Q-0102, Q-0104, Q-0105, Q-0127, Q-0129, Q-0130

## Left out: forecast on or after the resolution date

Q-0037 (edition 02), Q-0049 (edition 02), Q-0080 (edition 02)

## Diagnostics (not the official measure)

Methodology §1 keeps BSS vs status quo and vs the crowd as the official measures. These lines show how hard those baselines are and how independent the lenses are.

### YES rate by p_status_quo (scored questions)

| p_status_quo | N questions | YES rate |
|---|---|---|
| 0.10 | 70 | 0.44 |
| 0.50 | 10 | 0.80 |
| 0.90 | 5 | 0.60 |

### AGG_RT against other reference baselines

| Reference | N forecasts | Brier AGG_RT | Brier reference | BSS |
|---|---|---|---|---|
| status quo (official) | 106 | 0.178 | 0.379 | 0.529 |
| constant 0.50 | 106 | 0.178 | 0.250 | 0.287 |
| YES rate of earlier resolutions (≥ 10) | 62 | 0.166 | 0.250 | 0.338 |
| previous edition's AGG_RT | 21 | 0.167 | 0.238 | 0.296 |

### Lens diversity by edition (all forecasts, resolved or not)

| Edition | N questions | corr A–B | corr A–C | corr B–C | median spread | spread > 0.30 |
|---|---|---|---|---|---|---|
| 01 | 73 | 0.91 | 0.94 | 0.92 | 0.06 | 1 |
| 02 | 88 | 0.93 | 0.95 | 0.90 | 0.06 | 2 |
| 03 | 83 | 0.91 | 0.96 | 0.94 | 0.05 | 4 |

### Closed cohort (questions whose deadline has passed)

A YES resolves on the day the event happens and a NO only at the deadline, so the set of resolved questions over-represents YES while many deadlines are still open. The closed cohort counts only questions with a deadline before 30.11.2026.

| Set | N questions | YES rate | Brier AGG_RT | Brier SQ | BSS vs SQ |
|---|---|---|---|---|---|
| all resolved | 85 | 0.49 | 0.178 | 0.379 | 0.529 |
| closed cohort | 62 | 0.48 | 0.153 | 0.326 | 0.531 |

Active questions past their deadline and not yet resolved: 0 · awaiting verification: 0

### Runs with 90% intervals (cluster bootstrap, 2000 resamples, fixed seed)

| Run | N | Brier | 90% interval | BSS vs SQ | 90% interval |
|---|---|---|---|---|---|
| A | 106 | 0.183 | [0.152, 0.213] | 0.516 | [0.397, 0.606] |
| B | 106 | 0.179 | [0.148, 0.209] | 0.528 | [0.396, 0.623] |
| C | 106 | 0.181 | [0.153, 0.209] | 0.522 | [0.409, 0.608] |
| AGG | 106 | 0.179 | [0.150, 0.207] | 0.529 | [0.411, 0.616] |
| AGG_RT | 106 | 0.178 | [0.149, 0.207] | 0.529 | [0.414, 0.617] |
| derived:logodds | 106 | 0.178 | [0.149, 0.207] | 0.530 | [0.414, 0.618] |
| derived:logodds^1.5 | 106 | 0.185 | [0.145, 0.222] | 0.513 | [0.383, 0.619] |
| derived:median | 106 | 0.183 | [0.153, 0.212] | 0.516 | [0.395, 0.604] |

### Paired difference against AGG_RT (same question and edition)

Negative = the run was more accurate than the official forecast. An interval containing 0 = no evidence of a difference.

| Run | N pairs | Mean Brier difference | 90% interval | closer than AGG_RT / further |
|---|---|---|---|---|
| A | 106 | 0.005 | [-0.005, 0.013] | 40 / 60 |
| B | 106 | 0.001 | [-0.009, 0.011] | 55 / 42 |
| C | 106 | 0.003 | [-0.004, 0.010] | 48 / 48 |
| AGG | 106 | 0.000 | [-0.003, 0.004] | 3 / 8 |
| derived:logodds | 106 | -0.000 | [-0.002, 0.002] | 60 / 40 |
| derived:logodds^1.5 | 106 | 0.006 | [-0.004, 0.016] | 69 / 36 |
| derived:median | 106 | 0.005 | [0.001, 0.011] | 43 / 48 |

### Mean forecast against YES rate (AGG_RT)

| Group | N | Mean p | YES rate | Difference |
|---|---|---|---|---|
| all | 106 | 0.41 | 0.54 | -0.13 |
| closed cohort | 75 | 0.41 | 0.52 | -0.11 |
| horizon <=14 days | 58 | 0.38 | 0.41 | -0.03 |
| horizon <=100 days | 45 | 0.44 | 0.67 | -0.23 |
| horizon >100 days | 3 | 0.50 | 1.00 | -0.50 |
| vector DIP | 19 | 0.43 | 0.63 | -0.21 |
| vector DOM | 11 | 0.43 | 0.55 | -0.12 |
| vector ECO | 9 | 0.50 | 0.44 | 0.06 |
| vector ENE | 12 | 0.36 | 0.50 | -0.14 |
| vector FIN | 18 | 0.31 | 0.33 | -0.02 |
| vector INF | 11 | 0.43 | 0.55 | -0.12 |
| vector MIL | 17 | 0.34 | 0.53 | -0.19 |
| vector TEC | 9 | 0.61 | 0.89 | -0.28 |

## Methodology v1.1 measures (auxiliary, §1)

Indicative below about 30 resolved questions per group. Cohort v1.1 = questions with a NEW metadata row; v1.0 = the rest.

Cohort v1.0: N 106 · Brier AGG_RT 0.178 · BSS vs SQ 0.529 · without the tail group: N 106, BSS vs SQ 0.529

Cohort v1.1: no resolved questions yet.

## Drivers

| Group | N v1.0 | Brier v1.0 | N v1.1 | Brier v1.1 |
|---|---|---|---|---|
| D1 | 3 | 0.112 | 0 | n/a |
| D3 | 4 | 0.118 | 0 | n/a |
| D4 | 6 | 0.181 | 0 | n/a |
| D5 | 23 | 0.228 | 0 | n/a |
| D6 | 9 | 0.110 | 0 | n/a |
| D7 | 11 | 0.073 | 0 | n/a |
| D8 | 13 | 0.160 | 0 | n/a |
| D9 | 11 | 0.127 | 0 | n/a |
| D10 | 2 | 0.367 | 0 | n/a |
| D11 | 8 | 0.276 | 0 | n/a |
| D12 | 2 | 0.254 | 0 | n/a |
| D13 | 14 | 0.217 | 0 | n/a |

## Forms

| Group | N v1.0 | Brier v1.0 | N v1.1 | Brier v1.1 |
|---|---|---|---|---|
| EVENT (no metadata) | 106 | 0.178 | 0 | n/a |

## Horizon classes (creation to deadline: Q ≤90 days, Y 91–365, M >365)

| Group | N v1.0 | Brier v1.0 | N v1.1 | Brier v1.1 |
|---|---|---|---|---|
| Q | 97 | 0.165 | 0 | n/a |
| Y | 9 | 0.321 | 0 | n/a |

## Origins

| Group | N v1.0 | Brier v1.0 | N v1.1 | Brier v1.1 |
|---|---|---|---|---|
| V1.0 | 106 | 0.178 | 0 | n/a |

## Importance-weighted Brier (AGG_RT; NEW metadata only; weight = impact)

No resolved questions with a NEW importance rating yet.

## Actor models (CONDITIONAL questions by responding actor, AGG_RT)

No resolved CONDITIONAL questions yet.
