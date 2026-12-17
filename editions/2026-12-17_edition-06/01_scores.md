# Accuracy scores

Resolved and scored questions: **94** (of which auto-verified: 21) · awaiting verification: 0 · void: 0

## Runs

| Run | N forecasts | Brier | Brier SQ (same set) | BSS vs SQ | Mean Brier per question |
|---|---|---|---|---|---|
| A | 124 | 0.192 | 0.429 | 0.551 | 0.180 |
| B | 124 | 0.179 | 0.429 | 0.582 | 0.174 |
| C | 124 | 0.195 | 0.429 | 0.545 | 0.179 |
| AGG | 124 | 0.185 | 0.429 | 0.568 | 0.175 |
| AGG_RT | 124 | 0.183 | 0.429 | 0.573 | 0.174 |

## AGG_RT vs crowd (EXACT matches only)

N pairs: 25 · Brier AGG_RT: 0.153 · Brier crowd: 0.136 · BSS vs crowd: -0.131

## AGG_RT calibration

| Bin | N | Mean p | YES frequency |
|---|---|---|---|
| 0–10% | 8 | 0.06 | 0.00 |
| 10–20% | 18 | 0.13 | 0.06 |
| 20–30% | 15 | 0.26 | 0.33 |
| 30–40% | 18 | 0.34 | 0.67 |
| 40–50% | 21 | 0.45 | 0.81 |
| 50–60% | 17 | 0.54 | 0.76 |
| 60–70% | 12 | 0.65 | 0.75 |
| 70–80% | 6 | 0.74 | 1.00 |
| 80–90% | 4 | 0.84 | 1.00 |
| 90–100% | 5 | 0.93 | 1.00 |

## AGG_RT directional bias (mean p − outcome; neutral ≈ 0)

| who_benefits | N | Mean signed error |
|---|---|---|
| US_WEST | 0 | n/a |
| EU | 7 | -0.288 |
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
| FOOD | 4 | 0.208 |
| HORMUZ | 6 | 0.103 |
| IL_ELECTIONS | 1 | 0.284 |
| IL_GOVERNMENT | 2 | 0.253 |
| IRAN_WAR | 5 | 0.316 |
| KOREA | 2 | 0.154 |
| LATVIA_ELECTIONS | 1 | 0.033 |
| OIL_PRICE | 3 | 0.241 |
| OPEC | 1 | 0.080 |
| PANAMA | 2 | 0.367 |
| PLN | 3 | 0.198 |
| PL_FINANCE | 1 | 0.453 |
| PL_FUELS | 2 | 0.079 |
| PL_INFLATION | 3 | 0.180 |
| RATES_ECB | 6 | 0.188 |
| RATES_FED | 4 | 0.100 |
| RATES_RU | 3 | 0.030 |
| RU_DOMESTIC | 1 | 0.004 |
| RU_FINANCE | 1 | 0.260 |
| RU_SANCTIONS_EU | 7 | 0.210 |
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

Brier AGG_RT with a weight of 1 per cluster: **0.172**

## Vectors

| Group | N | Brier AGG_RT |
|---|---|---|
| DIP | 19 | 0.191 |
| DOM | 13 | 0.147 |
| ECO | 13 | 0.150 |
| ENE | 13 | 0.236 |
| FIN | 28 | 0.163 |
| INF | 12 | 0.212 |
| MIL | 17 | 0.238 |
| TEC | 9 | 0.110 |

## Editions (forecast made in)

| Group | N | Brier AGG_RT |
|---|---|---|
| 01 | 46 | 0.200 |
| 02 | 45 | 0.171 |
| 03 | 27 | 0.176 |
| 04 | 6 | 0.178 |

## Framework versions (registry/editions.csv)

| Group | N | Brier AGG_RT |
|---|---|---|
| 1.0.0 | 46 | 0.200 |
| 1.4.0 | 45 | 0.171 |
| 1.8.0 | 27 | 0.176 |
| 2.0.1 | 6 | 0.178 |

## Horizons (from forecast date to deadline)

| Group | N | Brier AGG_RT |
|---|---|---|
| >100 days | 3 | 0.336 |
| ≤100 days | 58 | 0.223 |
| ≤14 days | 63 | 0.139 |

## Auto-verified (independent automatic re-check, not reviewed by the user)

Q-0019, Q-0025, Q-0029, Q-0039, Q-0042, Q-0049, Q-0065, Q-0083, Q-0084, Q-0087, Q-0088, Q-0094, Q-0095, Q-0097, Q-0102, Q-0104, Q-0105, Q-0127, Q-0129, Q-0130, Q-0142

## Left out: forecast on or after the resolution date

Q-0037 (edition 02), Q-0049 (edition 02), Q-0080 (edition 02), Q-0124 (edition 04), Q-0126 (edition 04)

## Diagnostics (not the official measure)

Methodology §1 keeps BSS vs status quo and vs the crowd as the official measures. These lines show how hard those baselines are and how independent the lenses are.

### YES rate by p_status_quo (scored questions)

| p_status_quo | N questions | YES rate |
|---|---|---|
| 0.10 | 76 | 0.47 |
| 0.50 | 10 | 0.80 |
| 0.90 | 7 | 0.57 |

### AGG_RT against other reference baselines

| Reference | N forecasts | Brier AGG_RT | Brier reference | BSS |
|---|---|---|---|---|
| status quo (official) | 124 | 0.183 | 0.429 | 0.573 |
| constant 0.50 | 124 | 0.183 | 0.250 | 0.268 |
| YES rate of earlier resolutions (≥ 10) | 78 | 0.173 | 0.250 | 0.308 |
| previous edition's AGG_RT | 31 | 0.179 | 0.241 | 0.257 |

### Lens diversity by edition (all forecasts, resolved or not)

| Edition | N questions | corr A–B | corr A–C | corr B–C | median spread | spread > 0.30 |
|---|---|---|---|---|---|---|
| 01 | 73 | 0.91 | 0.94 | 0.92 | 0.06 | 1 |
| 02 | 88 | 0.93 | 0.95 | 0.90 | 0.06 | 2 |
| 03 | 83 | 0.91 | 0.96 | 0.94 | 0.05 | 4 |
| 04 | 100 | 0.94 | 0.98 | 0.94 | 0.04 | 1 |

### Closed cohort (questions whose deadline has passed)

A YES resolves on the day the event happens and a NO only at the deadline, so the set of resolved questions over-represents YES while many deadlines are still open. The closed cohort counts only questions with a deadline before 17.12.2026.

| Set | N questions | YES rate | Brier AGG_RT | Brier SQ | BSS vs SQ |
|---|---|---|---|---|---|
| all resolved | 93 | 0.52 | 0.183 | 0.429 | 0.573 |
| closed cohort | 81 | 0.47 | 0.155 | 0.332 | 0.533 |

Active questions past their deadline and not yet resolved: 0 · awaiting verification: 0

### Runs with 90% intervals (cluster bootstrap, 2000 resamples, fixed seed)

| Run | N | Brier | 90% interval | BSS vs SQ | 90% interval |
|---|---|---|---|---|---|
| A | 124 | 0.192 | [0.165, 0.219] | 0.551 | [0.463, 0.624] |
| B | 124 | 0.179 | [0.154, 0.205] | 0.582 | [0.485, 0.657] |
| C | 124 | 0.195 | [0.168, 0.222] | 0.545 | [0.466, 0.612] |
| AGG | 124 | 0.185 | [0.160, 0.210] | 0.568 | [0.484, 0.639] |
| AGG_RT | 124 | 0.183 | [0.158, 0.209] | 0.573 | [0.487, 0.644] |
| B2 | 6 | 0.400 | [0.297, 0.502] | 0.507 | [0.380, 0.633] |
| derived:logodds | 124 | 0.185 | [0.160, 0.211] | 0.568 | [0.485, 0.639] |
| derived:logodds^1.5 | 124 | 0.192 | [0.158, 0.225] | 0.553 | [0.456, 0.637] |
| derived:median | 124 | 0.193 | [0.166, 0.219] | 0.551 | [0.466, 0.621] |

### Paired difference against AGG_RT (same question and edition)

Negative = the run was more accurate than the official forecast. An interval containing 0 = no evidence of a difference.

| Run | N pairs | Mean Brier difference | 90% interval | closer than AGG_RT / further |
|---|---|---|---|---|
| A | 124 | 0.009 | [-0.001, 0.021] | 47 / 70 |
| B | 124 | -0.004 | [-0.012, 0.006] | 68 / 46 |
| C | 124 | 0.012 | [0.001, 0.025] | 52 / 61 |
| AGG | 124 | 0.002 | [-0.001, 0.006] | 4 / 10 |
| B2 | 6 | 0.221 | [0.144, 0.279] | 0 / 6 |
| derived:logodds | 124 | 0.002 | [-0.001, 0.007] | 72 / 45 |
| derived:logodds^1.5 | 124 | 0.009 | [-0.001, 0.018] | 79 / 44 |
| derived:median | 124 | 0.009 | [0.002, 0.020] | 50 / 58 |

### Mean forecast against YES rate (AGG_RT)

| Group | N | Mean p | YES rate | Difference |
|---|---|---|---|---|
| all | 124 | 0.42 | 0.58 | -0.16 |
| closed cohort | 99 | 0.42 | 0.51 | -0.09 |
| horizon <=14 days | 63 | 0.38 | 0.43 | -0.04 |
| horizon <=100 days | 58 | 0.45 | 0.72 | -0.28 |
| horizon >100 days | 3 | 0.50 | 1.00 | -0.50 |
| vector DIP | 19 | 0.43 | 0.63 | -0.21 |
| vector DOM | 13 | 0.44 | 0.62 | -0.17 |
| vector ECO | 13 | 0.47 | 0.46 | 0.01 |
| vector ENE | 13 | 0.37 | 0.54 | -0.17 |
| vector FIN | 28 | 0.38 | 0.57 | -0.19 |
| vector INF | 12 | 0.40 | 0.50 | -0.10 |
| vector MIL | 17 | 0.34 | 0.53 | -0.19 |
| vector TEC | 9 | 0.61 | 0.89 | -0.28 |

## Methodology v1.1 measures (auxiliary, §1)

Indicative below about 30 resolved questions per group. Cohort v1.1 = questions with a NEW metadata row; v1.0 = the rest.

Cohort v1.0: N 124 · Brier AGG_RT 0.183 · BSS vs SQ 0.573 · without the tail group: N 124, BSS vs SQ 0.573

Cohort v1.1: no resolved questions yet.

## Drivers

| Group | N v1.0 | Brier v1.0 | N v1.1 | Brier v1.1 |
|---|---|---|---|---|
| D1 | 3 | 0.112 | 0 | n/a |
| D3 | 4 | 0.118 | 0 | n/a |
| D4 | 6 | 0.181 | 0 | n/a |
| D5 | 25 | 0.220 | 0 | n/a |
| D6 | 9 | 0.110 | 0 | n/a |
| D7 | 15 | 0.143 | 0 | n/a |
| D8 | 21 | 0.165 | 0 | n/a |
| D9 | 13 | 0.147 | 0 | n/a |
| D10 | 2 | 0.367 | 0 | n/a |
| D11 | 8 | 0.276 | 0 | n/a |
| D12 | 4 | 0.208 | 0 | n/a |
| D13 | 14 | 0.217 | 0 | n/a |

## Forms

| Group | N v1.0 | Brier v1.0 | N v1.1 | Brier v1.1 |
|---|---|---|---|---|
| EVENT | 12 | 0.254 | 0 | n/a |
| LEVEL | 6 | 0.125 | 0 | n/a |
| EVENT (no metadata) | 106 | 0.178 | 0 | n/a |

## Horizon classes (creation to deadline: Q ≤90 days, Y 91–365, M >365)

| Group | N v1.0 | Brier v1.0 | N v1.1 | Brier v1.1 |
|---|---|---|---|---|
| Q | 107 | 0.164 | 0 | n/a |
| Y | 17 | 0.304 | 0 | n/a |

## Origins

| Group | N v1.0 | Brier v1.0 | N v1.1 | Brier v1.1 |
|---|---|---|---|---|
| V1.0 | 124 | 0.183 | 0 | n/a |

## Importance-weighted Brier (AGG_RT; NEW metadata only; weight = impact)

No resolved questions with a NEW importance rating yet.

## Actor models (CONDITIONAL questions by responding actor, AGG_RT)

No resolved CONDITIONAL questions yet.
