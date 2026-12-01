# Stage 03 — Changes to the question bank (edition 04, state 30.11.2026)

Methodology v1.1 §4 (first v1.1 edition). INFO_CUTOFF 01.12.2026 16:15. Created 01.12.2026. No forecast exists for any question below; the only numbers of probability type are the mechanical `p_status_quo` values (§4.8). Counts verified with `python3 tools/scores.py --bank` after the additions; `tools/registry_guard.py edition-03` OK; unit tests OK (79).

## 1. Rules applied in this edition

- **A. Retro metadata:** `question_meta.csv` was header only, so 64 RETRO rows were appended first — one for every ACTIVE v1.0 question (incl. Q-0124 and Q-0126, past deadline and awaiting data): `origin = V1.0`, `rating = RETRO`, driver from the cluster mapping of `world_model/drivers.csv` (every cluster mapped; no override), impact 1–5, decision 0–2 (decision 2 names the user and decision in `notes`), form EVENT or LEVEL (LEVEL for a numeric threshold), horizon from each question's own created and deadline dates. Excluded from importance weighting (§4.6).
- **B. Panel rebuild:** no row had `panel = v1.1-2026Q4`, so the panel of 40 was built: 26 ACTIVE v1.0 questions adopted (their RETRO rows carry the panel set) and 14 new PANEL questions. v1.0 PANEL questions not adopted run to their deadlines without replacement.
- **C. Open questions:** 22 new (target 20–30).
- **Cap:** ACTIVE 64 before → **100** after (cap 100). The cap bound the edition: every further candidate below was rejected for it.
- **E. Windows:** every new question counts from 02.12.2026 (after INFO_CUTOFF); for each, no qualifying event was found up to INFO_CUTOFF (§2, column "State at cutoff"). The one exception by design is Q-0169, whose trigger is the existing Q-0146 (window 18.11–20.12.2026; no confidence vote up to INFO_CUTOFF, LT-09).
- **Window start convention:** 02.12.2026, as edition 03 used the day after its cutoff.

## 2. New questions (36)

Source read = the deciding (or named) source read successfully in this edition, with the value or item read and its date (item F). Horizon from 01.12.2026: Q ≤ 01.03.2027, Y to 01.12.2027, M later.

### 2.1 Panel — new (14)

| ID | Question (short) | Vector · driver · horizon · form | Origin · links | Source read (value, date) | State at cutoff |
|---|---|---|---|---|---|
| Q-0151 | Any state conducts a nuclear explosive test, 02.12.2026–31.12.2027 | MIL · D4 · M · EVENT, **tail** | TAIL (quiet item 2, W-05); signposts Q-0152, Q-0184 | official statements of nuclear states read in this edition: White House declaration 19.11 (G1-039), Kremlin page (G1-027), KCNA headlines (G1-036); ctbto.org HTTP 403 on 01.12.2026 (named only as reported by Reuters/AP) | no test found (G1-040) |
| Q-0152 | Date or venue announced for the Shenzhen nuclear-risk dialogue, to 28.02.2027 | DIP · D13 · Q · SIGNPOST | QUIET (W-06); CH-018; signpost of Q-0151 | whitehouse.gov declaration text, 19.11.2026 (G1-039) | no date announced |
| Q-0153 | PRC blockade or quarantine of Taiwan/Penghu, to 31.12.2027 | INF · D11 · M · EVENT, **tail** | TAIL (W-16); signposts Q-0154, Q-0185 | mnd.gov.tw press-release list, read 30.11.2026 (stage 01, Q-0130) | none; CCG patrol 30.11 without interdiction (G1-033) |
| Q-0154 | Named PLA Eastern Theater exercise around Taiwan, to 28.02.2027 | MIL · D11 · Q · SIGNPOST | TAIL (W-17); signpost of Q-0153; implies Q-0005 | mnd.gov.tw list 30.11.2026; no named exercise | none |
| Q-0155 | North Atlantic Council invokes Article 5, to 31.12.2027 | DIP · D4 · M · EVENT, **tail** | TAIL (W-19); signposts Q-0156, Q-0186 | NATO statements read via Anadolu/PAP (G1-020; LT-04, 01.12.2026); nato.int news list rendered no items on 01.12.2026 | not invoked |
| Q-0156 | Any NATO member requests Article 4 consultations, to 28.02.2027 | DIP · D4 · Q · SIGNPOST | TAIL; CH-009; signpost of Q-0155 | government statements via Anadolu/PAP (G1-020); stage 01 Q-0027 check | none in 2026 |
| Q-0157 | Russia and Ukraine both confirm a signed whole-front ceasefire, to 31.12.2027 | DIP · D13 · M · EVENT | CHAIN CH-017; signposts Q-0158, Q-0159; Q-0110 same event earlier | kremlin.ru (G1-027), Ukrinform (LT-05, 01.12.2026) | none; Lavrov: no pause (G4-015) |
| Q-0158 | US–UA–RU government delegations meet, to 28.02.2027 | DIP · D13 · Q · SIGNPOST | CHAIN CH-017; signpost of Q-0157; implied by Q-0121 | Ukrinform 01.12.2026 (LT-05); last round 10–11.11 | none since 11.11 |
| Q-0159 | Both sides confirm an energy or Black Sea ceasefire, to 28.02.2027 | ENE · D13 · Q · SIGNPOST | CHAIN CH-008; signpost of Q-0157 | Al Jazeera on Sybiha's offer 27.11 (G2-021); kremlin.ru | offer without Russian reply |
| Q-0160 | White House/Pentagon announce a cut of ≥ 10,000 US troops in Europe, to 31.12.2027 | MIL · D3 · M · EVENT | CHAIN CH-010; signposts Q-0182, Q-0183; Q-0003 same event earlier | whitehouse.gov read (G1-039); RFE/RL on the review delay 27.11 (G1-025) | about 80,000 in Europe; no decision |
| Q-0161 | Russia's 2026 military burden per SIPRI above 7.0% of GDP | ECO · D2 · Y · LEVEL | LEDGER RU:IND (K11); ladder with Q-0162 | World Bank WDI MS.MIL.XPND.GD.ZS (SIPRI data), harvested: 7.50% for 2025, read 01.12.2026; SIPRI fact sheet page (G1-037) | 2026 value unpublished |
| Q-0162 | … above 8.0% of GDP | ECO · D2 · Y · LEVEL | LEDGER; higher rung of Q-0161 | as Q-0161 | as Q-0161 |
| Q-0163 | FAO FFPI for February 2027 above 130.0 | ECO · D12 · Y · LEVEL | DRIVER_GAP (D12) / quiet item 7 (K-G2-08); ladder with Q-0164 | FAO FFPI 133.9 for October 2026 (release 06.11.2026, harvested snapshot) | November due 04.12 |
| Q-0164 | … above 140.0 | ECO · D12 · Y · LEVEL | higher rung of Q-0163 | as Q-0163 | as Q-0163 |

### 2.2 Open — new (22)

| ID | Question (short) | Vector · driver · horizon · form | Origin · links | Source read (value, date) | State at cutoff |
|---|---|---|---|---|---|
| Q-0165 | Polish government/Operational Command confirm a Russian missile or drone in Polish airspace, to 28.02.2027 | MIL · D4 · Q · EVENT (trigger) | CHAIN CH-009 (W-20) | Polish MoD and Operational Command statements via Notes from Poland, Politico (G1-019, 20.11), Ukrainska Pravda (LT-03, 01.12.2026) | last 20.11 and 23/24.11; none 01.12 |
| Q-0166 | If Q-0165: Poland requests Article 4 within 7 days | DIP · D4 · Y · CONDITIONAL | CHAIN CH-009; actor PL; conditional_on Q-0165 | as Q-0156 | no Article 4 request after 20.11 |
| Q-0167 | BIS rule adds ≥ 5 PRC/HK entities to the Entity List, to 28.02.2027 | TEC · D6 · Q · EVENT (trigger) | CHAIN CH-011 (W-13, quiet item 6) | Federal Register API, FR 2026-23999 (7 entities, none in the PRC), read 01.12.2026 (G2-029) | no such rule |
| Q-0168 | If Q-0167: MOFCOM lists a US entity within 30 days | TEC · D6 · Y · CONDITIONAL | CHAIN CH-011; actor CN; conditional_on Q-0167 | MOFCOM announcement list, read 01.12.2026 (no US entity added X–XI 2026; G2-024, G2-030) | — |
| Q-0169 | If Q-0146 (new Israeli government by 20.12.2026): Israeli-confirmed strike on Iran within 60 days of the vote | MIL · D11 · Q · CONDITIONAL | CHAIN CH-005; actor IL; conditional_on Q-0146 | Ynet (G1-010, 30.11.2026); Al Jazeera on Eisenkot's agreements (LT-09, 01.12.2026) | coalition agreements, no vote |
| Q-0170 | FRED Dated Brent for 31.03.2027 above 75.00 | ENE · D5 · Y · LEVEL | LEDGER GULF:ENR / EU:ENR (K-G2-01) | FRED DCOILBRENTEU 91.80 on 24.11.2026 (harvested, read 01.12.2026) | — |
| Q-0171 | … above 90.00 | ENE · D5 · Y · LEVEL | ladder | as Q-0170 | — |
| Q-0172 | … above 105.00 | ENE · D5 · Y · LEVEL | ladder | as Q-0170 | — |
| Q-0173 | NBP EUR/PLN for 31.03.2027 above 4.40 | FIN · D8 · Y · LEVEL | LEDGER PL:FIN (K-G3-05) | NBP table A 4.4732 on 30.11.2026 (harvested, read 01.12.2026) | — |
| Q-0174 | … above 4.50 | FIN · D8 · Y · LEVEL | ladder | as Q-0173 | — |
| Q-0175 | … above 4.60 | FIN · D8 · Y · LEVEL | ladder | as Q-0173 | — |
| Q-0176 | S&P, Moody's or Fitch downgrade the US, to 31.12.2027 | FIN · D8 · M · EVENT | LEDGER US:FIS; quiet item 5; signposts Q-0177, Q-0178 | current ratings checked 01.12.2026: S&P AA+ stable (The Star/Reuters 29.06.2026), Fitch AA+ stable (Morningstar/Dow Jones 13.08.2026), Moody's Aa1 since 2025 | no action found after VIII 2026 |
| Q-0177 | FRED DGS10 above 5.25% on any day, to 26.02.2027 | FIN · D8 · Q · SIGNPOST | LEDGER; signpost of Q-0176 | FRED DGS10 4.94 on 27.11.2026 (harvested) | — |
| Q-0178 | Lapse in US appropriations begins, to 28.02.2027 | ECO · D8 · Q · SIGNPOST | LEDGER; signpost of Q-0176; implied by Q-0143 | CR to 11.12.2026 (Al Jazeera, CRFB; G3-040) | no lapse |
| Q-0179 | Xi Jinping makes a bilateral visit to the US, to 31.12.2027 | DIP · D13 · M · EVENT | DRIVER_GAP D13 (W-24); CH-018; signposts Q-0180, Q-0181 | whitehouse.gov (G1-039) | no visit announced |
| Q-0180 | MOFCOM extends the Ga/Ge/Sb suspension beyond 27.01.2027 (or repeals), to 27.01.2027 | TEC · D6 · Q · SIGNPOST | CHAIN CH-011 (K-G2-04); signpost of Q-0179 | MOFCOM No. 59 text: suspension 28.11.2026–27.01.2027, read 01.12.2026 (G2-024) | — |
| Q-0181 | Dates of a Xi visit to the US announced, to 28.02.2027 | DIP · D13 · Q · SIGNPOST | DRIVER_GAP; signpost of Q-0179 | whitehouse.gov (G1-039) | none |
| Q-0182 | On-record US decision on troop levels or basing in Europe, to 28.02.2027 | MIL · D3 · Q · SIGNPOST | CHAIN CH-010 (K9); signpost of Q-0160; implied by Q-0144 | RFE/RL 27.11 (G1-025); whitehouse.gov | review missed 01.12 |
| Q-0183 | Location of a permanent US Army base in Poland announced, to 28.02.2027 | MIL · D3 · Q · SIGNPOST | CHAIN CH-010; signpost of Q-0160; implies Q-0114 | Defence24/PAP 26.11, TVN24 27.11 (G1-026) | decision expected at the turn of the year |
| Q-0184 | ROK JCS or Japan MoD report a DPRK ICBM launch, to 28.02.2027 | MIL · D4 · Q · SIGNPOST | QUIET (W-07); signpost of Q-0151 | Yonhap 26.11.2026 (G1-036) | no launch found |
| Q-0185 | One Taiwan MND daily report counts ≥ 60 PLA aircraft, to 28.02.2027 | MIL · D11 · Q · SIGNPOST | TAIL (W-18); signpost of Q-0153 | mnd.gov.tw list 30.11.2026 (stage 01); record high 49 on 02.11.2026 (edition 03, MND) | — |
| Q-0186 | NATO state confirms a death on its territory from a Russian drone or missile, to 28.02.2027 | MIL · D4 · Q · SIGNPOST | TAIL; CH-009; signpost of Q-0155 | stage 01 Q-0002 check (Polish MoD: no casualties 20.11) | none |

`p_status_quo` (§4.8): 0.10 for every EVENT, SIGNPOST and upper LEVEL rung; 0.90 for Q-0161 (latest 7.50 > 7.0), Q-0163 (133.9 > 130), Q-0170 and Q-0171 (91.80 > 75 and > 90), Q-0173 (4.4732 > 4.40) and Q-0178 (lapse is the outcome under current law, as Q-0143); 0.50 for the three CONDITIONAL questions.

`who_benefits`: COMPROMISE for Q-0152, Q-0157–Q-0159, Q-0179–Q-0181; CHINA for Q-0153 and Q-0168; US_WEST for Q-0167 and Q-0183; NONE otherwise.

## 3. Panel v1.1-2026Q4 (40)

| ID | Vector | Driver | Horizon | Form | Note |
|---|---|---|---|---|---|
| Q-0151 | MIL | D4 | M | EVENT | new, tail |
| Q-0154 | MIL | D11 | Q | SIGNPOST | new |
| Q-0160 | MIL | D3 | M | EVENT | new |
| Q-0073 | MIL | D1 | Y | EVENT | adopted (Kramatorsk/Sloviansk, 30.06.2027) |
| Q-0113 | MIL | D1 | Y | EVENT | adopted (Kostiantynivka, 31.03.2027) |
| Q-0152 | DIP | D13 | Q | SIGNPOST | new |
| Q-0155 | DIP | D4 | M | EVENT | new, tail |
| Q-0156 | DIP | D4 | Q | SIGNPOST | new |
| Q-0157 | DIP | D13 | M | EVENT | new |
| Q-0158 | DIP | D13 | Q | SIGNPOST | new |
| Q-0153 | INF | D11 | M | EVENT | new, tail |
| Q-0036 | INF | D5 | Y | LEVEL | adopted |
| Q-0038 | INF | D5 | Y | EVENT | adopted |
| Q-0040 | INF | D4 | Y | EVENT | adopted |
| Q-0125 | INF | D10 | Q | LEVEL | adopted |
| Q-0159 | ENE | D13 | Q | SIGNPOST | new |
| Q-0007 | ENE | D5 | Y | LEVEL | adopted |
| Q-0010 | ENE | D5 | Y | LEVEL | adopted |
| Q-0115 | ENE | D5 | Y | LEVEL | adopted |
| Q-0148 | ENE | D5 | Q | EVENT | adopted |
| Q-0161 | ECO | D2 | Y | LEVEL | new |
| Q-0162 | ECO | D2 | Y | LEVEL | new |
| Q-0163 | ECO | D12 | Y | LEVEL | new |
| Q-0164 | ECO | D12 | Y | LEVEL | new |
| Q-0015 | ECO | D3 | Y | EVENT | adopted |
| Q-0071 | FIN | D3 | Y | EVENT | adopted |
| Q-0018 | FIN | D7 | Y | EVENT | adopted |
| Q-0019 | FIN | D7 | Y | EVENT | adopted |
| Q-0070 | FIN | D8 | Y | EVENT | adopted |
| Q-0142 | FIN | D8 | Q | EVENT | adopted |
| Q-0023 | TEC | D6 | Y | EVENT | adopted |
| Q-0024 | TEC | D6 | Y | EVENT | adopted |
| Q-0147 | TEC | D6 | Q | EVENT | adopted |
| Q-0119 | TEC | D6 | Q | EVENT | adopted |
| Q-0120 | TEC | D6 | Q | EVENT | adopted |
| Q-0032 | DOM | D9 | Y | EVENT | adopted |
| Q-0122 | DOM | D9 | Y | EVENT | adopted |
| Q-0146 | DOM | D9 | Q | EVENT | adopted |
| Q-0034 | DOM | D10 | Y | EVENT | adopted |
| Q-0035 | DOM | D10 | Y | EVENT | adopted |

Selection notes: MIL and DIP slots went to the tail questions, their panel signposts and two D1 front questions (D1 had no other route to its floor); D5 is at its cap of 6, so the Hormuz diplomacy questions (Q-0028, Q-0141) and uranium (Q-0103, Q-0150) were not adopted; Q-0117 (TTF) and Q-0118 (Bank of Russia) were passed over for Q-0007 and Q-0142 of higher impact in the same drivers. Not adopted v1.0 PANEL questions (run to their deadlines): Q-0001, Q-0002, Q-0003, Q-0005, Q-0008, Q-0012, Q-0016, Q-0017, Q-0027, Q-0028, Q-0077, Q-0117, Q-0118, Q-0121, Q-0123, Q-0124, Q-0126, Q-0128.

## 4. Candidates — decisions

**Model candidates of stage W (`03W_world_model.md` §7):**
- Used: W-05 → Q-0151; W-06 → Q-0152; W-07 → Q-0184; W-13 → Q-0167/Q-0168; W-16 → Q-0153; W-17 → Q-0154; W-18 → Q-0185; W-19 → Q-0155 (signposts Q-0156, Q-0186 drafted here); W-20 → Q-0165/Q-0166; W-24 → Q-0179 (bilateral visits only; M horizon to 31.12.2027).
- Rejected: W-01, W-02 — deciding value (US, EU 155 mm output) not read in this edition (item F); W-03 — ACTIVE cap (D2 floor met by Q-0161/Q-0162); W-04 — congress.gov not read in this edition (item F); W-08, W-09 — cap; W-10 — Japan FY2026 MoD budget not read (item F); W-11 — cap; W-12 — cap (D8 M covered by Q-0176); W-14 — rapidus.inc not read; W-15 — ipcinfo.org classifications not read; W-21 — cap (CH-001 conditional; kept for edition 05); W-22 — cap (Hormuz conditional; Q-0028/Q-0036 cover the trigger and level to 31.12); W-23 — cap; W-25, W-26 — cap; W-27 — cap (Q-0177 covers US debt stress as a signpost).

**Stage 02 candidates:**
- Used: K5 → Q-0165 (narrowed to Poland as a conditional trigger); K9 → Q-0182; K11 → Q-0161/Q-0162 (two rungs, 7.0 and 8.0); K12 → Q-0152 (date or venue rather than a held meeting, to fit the quarter); K-G2-01 → Q-0170–Q-0172; K-G2-04 → Q-0180; K-G2-05 → absorbed into the conditional Q-0168; K-G2-08 → Q-0163/Q-0164 (two rungs); K-G3-05 → Q-0173–Q-0175; K-G4-06 → Q-0169 (trigger is the existing Q-0146).
- Rejected for the ACTIVE cap (all passed their gate; kept for edition 05): K1, K2 (PortWatch ladders), K3 (similar to W-21), K4, K6, K7, K10, K-G2-02, K-G2-03 (storage ladders), K-G2-06, K-G3-01 – K-G3-04 (s.301 ladder and conditionals — note: the strongest cut; CH-012 has no new question), K-G3-06 – K-G3-12, K-G4-01 – K-G4-05, K-G4-07 – K-G4-11.
- Rejected for the source: K8 (cga.gov.tw / oac.gov.tw not read in this edition); K-G2-07 (qatarenergy.qa not read).

`editions/2026-11-16_edition-03/next_question_candidates.md` does not exist — no mirror candidates.

**Quiet list (`world_model/quiet_list.md`, Outcome column written):** item 1 → Q-0161, Q-0162; item 2 → Q-0151, Q-0152, Q-0184; item 3 → rejected (cap); item 4 → rejected (source / cap); item 5 → Q-0176, Q-0177, Q-0178; item 6 → Q-0167, Q-0168; item 7 → Q-0163, Q-0164.

## 5. Statistics after the additions

- **ACTIVE:** 100 (cap 100). 64 v1.0 (RETRO metadata) + 36 v1.1 (NEW).
- **Active per driver (panel in brackets; floor 2, cap 6):** D1 3 (2) · D2 2 (2) · D3 10 (3) · D4 10 (4) · D5 20 (6) · D6 8 (5) · D7 6 (2) · D8 13 (2) · D9 5 (3) · D10 4 (3) · D11 7 (2) · D12 3 (2) · D13 9 (4). Every driver within floor and cap in the panel.
- **Panel:** 40; 5 per vector (MIL, ENE, ECO, FIN, TEC, DIP, DOM, INF); horizons Q 12 · Y 23 · M 5 (target about 12/16/12 — M short: every adopted v1.0 question is Q or Y, and each new M question needs two signposts within the cap); tail 3 (Q-0151, Q-0153, Q-0155); no cluster above 3 (UA_TALKS and US_CHINA_TECH at 3).
- **Panel mean impact: 3.15 — below the 3.5 floor (flag for stage 08).** Cause: 26 of 40 panel ratings are RETRO ratings of adopted v1.0 questions (mean 3.0) and five panel members are signposts (impact 2–3); the 14 new panel questions average 3.43.
- **New open questions (22):** horizons, signposts excluded (13): Q 3 (23%, max 50) · Y 8 (61%, min 25) · M 2 (15.4%, min 15). Forms: LEVEL 6 (27%, min 20) · CONDITIONAL 3 · EVENT 4 · SIGNPOST 9. Origins: CHAIN 8 · LEDGER 9 · DRIVER_GAP 2 · TAIL 2 · QUIET 1 — from the model 100% (min 60); no NEWS question.
- **All 36 new:** forms EVENT 9 · LEVEL 10 · CONDITIONAL 3 · SIGNPOST 14; origins CHAIN 12 · LEDGER 11 · TAIL 7 · DRIVER_GAP 4 · QUIET 2.
- **CONDITIONAL pairs:** 3 — Q-0166|Q-0165 (actor PL, CH-009), Q-0168|Q-0167 (actor CN, CH-011), Q-0169|Q-0146 (actor IL, CH-005); each has a `conditional_on` relation.
- **M questions and signposts (≥ 2 each, all due by 28.02.2027):** Q-0151 (Q-0152, Q-0184) · Q-0153 (Q-0154, Q-0185) · Q-0155 (Q-0156, Q-0186) · Q-0157 (Q-0158, Q-0159) · Q-0160 (Q-0182, Q-0183) · Q-0176 (Q-0177, Q-0178) · Q-0179 (Q-0180, Q-0181).
- **Relations appended (16):** 6 `higher_threshold` (ladders), 3 `conditional_on`, 2 `same_event_later_deadline` (Q-0110→Q-0157, Q-0003→Q-0160), 5 `implies` (Q-0154→Q-0005, Q-0183→Q-0114, Q-0143→Q-0178, Q-0121→Q-0158, Q-0144→Q-0182).
- **quant_map rows appended (9):** Q-0170–Q-0172 (Brent_spot, last_above), Q-0173–Q-0175 (EUR/PLN with EUR/PLN_ecb history, last_above), Q-0177 (UST10Y, any_above 5.25), Q-0161/Q-0162 (milex_pct_gdp:RUS, annual proxy — expected to have too few observations for a computed forecast). Q-0163/Q-0164: no row — the FAO snapshot is not parsed into a numeric series by the harvester.

## 6. Questions resolved in item 1.8 (before forecasts)

None. No ACTIVE question had its YES criterion met by an event dated on or before INFO_CUTOFF (details in `03_analysis.md` §1.8). Q-0145's flash value (3.7%, LT-11) points to NO, which is left to stage 01 or I. Nothing appended to `registry/resolutions.csv`.

## 7. Notes for later stages

- Lenses: post-state-date facts are only those of `03_analysis.md` §1.7 (LT-01 – LT-13).
- LEVEL ladders must be monotonic: Q-0161 ≥ Q-0162; Q-0163 ≥ Q-0164; Q-0170 ≥ Q-0171 ≥ Q-0172; Q-0173 ≥ Q-0174 ≥ Q-0175.
- CONDITIONAL questions are forecast as p(response | trigger); Q-0169's trigger window (Q-0146) ends 20.12.2026.
- Resolution notes: Q-0161/Q-0162 depend on SIPRI's late-April release; Q-0170–Q-0175 are read in the first half of April 2027; Q-0155 and Q-0156 rest on wire reports because nato.int did not render.
