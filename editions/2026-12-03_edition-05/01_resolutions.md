# Edition 05 — resolutions (stage 01)

Stage 01 started on 03.12.2026 17:18 (interrupted, no output saved) and resumed 03.12.2026 21:18 for the state date 03.12.2026, in AUTO mode (autopilot). Input: `00_plan.md` §3, `registry/questions.csv`, `registry/relations.csv`, `registry/question_meta.csv`, methodology v1.1 §8 and v1.0 §3.7, §7 (the questions resolved here are v1.0 questions; methodology v2.0, in force from this edition, keeps resolving v1.x questions as before, v2.0 §10). Model: claude-opus-5-5. This file contains no probabilities.

## 1. Summary

| Item | Count |
|---|---|
| Questions on the stage 00 list with deadline ≤ 03.12.2026 | 3 (Q-0124, Q-0126, Q-0145) |
| Resolved in this stage (rows appended to `registry/resolutions.csv`, version 1) | 2: Q-0126, Q-0145 |
| Outcome YES / NO | 1 / 1 |
| VOID | 0 (no CONDITIONAL trigger was resolved; Q-0146, the trigger of Q-0169, is still ACTIVE) |
| LEVEL ladders resolved | 0 (`relations.csv` has no `higher_threshold` relation for these questions) |
| Flagged VERIFY | 0 (no ambiguous resolution; random draw of 20% of 2 rounds to 0) |
| Deadline passed but not resolved (deciding data not yet published) | 1: Q-0124 |
| Later deadline, event not (yet) occurred — stays ACTIVE | 97 (see §4) |

`registry/questions.csv`: `status` changed to RESOLVED for Q-0126 and Q-0145 and `notes` extended for them and for Q-0124; no other field changed. `python3 tools/registry_guard.py edition-04`: OK. Registry after the stage: 186 questions, 98 ACTIVE, 88 RESOLVED.

## 2. Resolutions

Outcome: 1 = YES, 0 = NO. Date = day the event occurred (YES) or the deadline (NO). Conf. = resolution confidence. Full evidence notes are in the `notes` field of each row of `registry/resolutions.csv`.

| ID | Outcome | Date | Evidence (publisher, date) | Second source | Conf. | VERIFY |
|---|---|---|---|---|---|---|
| Q-0126 | 1 | 30.11.2026 | FRED DCOILBRENTEU (EIA data), value for 30.11.2026 = 99.13 USD/bbl, read 03.12.2026 — [link](https://fred.stlouisfed.org/data/DCOILBRENTEU.txt) | EIA RBRTED, release 02.12.2026 (same value) — [link](https://www.eia.gov/dnav/pet/hist/RBRTED.htm) | high | N |
| Q-0145 | 0 | 03.12.2026 | Eurostat PRC_HICP_FPD flash, release 01.12.2026 11:00: November 2026 = 3.7% — [link](https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/PRC_HICP_FPD/M.RCH_A.TOTAL.FLS.EA?format=SDMX-CSV&lastNObservations=3) | DH / Belga wire, 01.12.2026 — [link](https://www.dhnet.be/dernieres-depeches/2026/12/01/zone-euro-linflation-ralentit-a-37-en-novembre-LDMVHWD5FBCXPCFAJLCZG3WDWY/) | high | N |

Notes on single resolutions (facts; dates dd.mm.yyyy):

- **Q-0126.** Carried over from edition 04 (FRED had values to 24.11 only on 30.11). The harvester first read the 30.11 value from FRED's fredgraph CSV on 02.12.2026 22:35 UTC (99.13); the FRED text file read on 03.12.2026 shows the same value (27.11: 99.91; 01.12: 98.28). The criterion ("the value as first available on FRED decides") is met by the harvested first reading. Margin above 90.00: 9.13 USD. The EIA page is the named fallback and the originator of the FRED series, so it is not a fully independent second source; no other publisher of the EIA spot value was found. Direct `curl` to fred.stlouisfed.org timed out (HTTP/2 stream error, then timeout); the text file was read with WebFetch.
- **Q-0145.** The deciding dataset was read through the Eurostat SDMX API (the harvester's configured URL): 2026-09 3.8, 2026-10 4.0, 2026-11 3.7 (flag e, last update 01.12.2026 11:00). Further outlets with 3.7%: gmk.center (01.12), investingLive (3.7% vs 3.9% expected). The euro-indicators release page was not opened. Margin below 4.0%: 0.3 pp. The resolution date is the deadline (03.12.2026), as for every NO.

### 2.1 Deadline passed, not resolved

| ID | Deadline | Status of the deciding source | What is missing |
|---|---|---|---|
| Q-0124 | 30.11.2026 (window 18–30.11) | PortWatch ArcGIS API read 03.12.2026: rows to 29.11 only. n_total 18–29.11: 3, 3, 4, 4, 1, 1, 0, 1, 2, 3, 2, 3 (maximum 4; threshold 10) — [link](https://services9.arcgis.com/weJ1QsnbMYJlCHdG/arcgis/rest/services/Daily_Chokepoints_Data/FeatureServer/0/query?where=portname%3D%27Strait%20of%20Hormuz%27&outFields=date,portname,n_total,n_tanker&orderByFields=date+DESC&resultRecordCount=12&f=json) | The 30.11 row (PortWatch publishes about 5 days late). Stays ACTIVE; to be resolved in interim stage I or the next stage 01 once the row is readable |

## 3. FOR USER VERIFICATION

**Ambiguous or disputed:** none. Both resolutions read a single published value well away from the threshold (Q-0126 margin 9.13 USD; Q-0145 margin 0.3 pp).

**Random 20% draw (seed = edition number 5):** the pool is Q-0126, Q-0145 (2 questions); 0.2 × 2 = 0.4, rounded to 0 as in edition 04 (0.2 × 12 = 2.4 → 2). `random.Random(5).sample(sorted(rest), 0)` returns an empty list for any seed, so **no ID is drawn**. The draw was not executed in Python in this stage: inline Python is refused by the session's permission settings (also noted in stage 00), and a sample of size 0 needs no draw.

No resolution of this edition awaits verification. Stage V has nothing to re-check from this stage.

## 4. ACTIVE questions — no event found by 03.12.2026

Edition 04 stage 01 checked the ACTIVE questions up to 30.11.2026. This stage checked the window 30.11–03.12.2026 through the leads of `00_plan.md` §3.2, the harvested series and corpus title searches, and a few targeted reads. No question with a later deadline had its event occur. Values read (facts, not resolutions):

| ID | Check (source, date read) | Result |
|---|---|---|
| Q-0103 | Cameco month-end spot U3O8: 30.10.2026 91.55, 30.11.2026 89.78 USD/lb (cameco.com, read 03.12.2026) | not above 95.00; December month-end pending — ACTIVE |
| Q-0150 | Cameco month-end long-term price: 30.11.2026 98.50 USD/lb (same page) | below 100.00 — ACTIVE |
| Q-0177 | FRED DGS10: 30.11 4.93%, 01.12 5.06% (FRED text file, read 03.12.2026) | not above 5.25% — ACTIVE |
| Q-0117 | Dutch TTF front month about 85.60 EUR/MWh in early trading 01.12.2026 (Tradingpedia, 01.12) | no close above 100 found — ACTIVE |
| Q-0007, Q-0008, Q-0115 | FRED Brent spot 98.28 (01.12); the ICE settlements were not read | no lead of a cross of 120, 80 or 70 — ACTIVE |
| Q-0010 | AGSI+ EU storage 63.31% on gas day 02.12.2026 (harvested) | deadline 01.01.2027 — ACTIVE |
| Q-0142 | Fed target range 3.75–4.00% on 02.12.2026 (FRED, harvested); FOMC meets 08–09.12 | ACTIVE |
| Q-0146, Q-0169 | Coalition deals concluded 01.12 (FT, Le Monde, The National, Al Jazeera live blog 01.12); no confidence vote found by 03.12 | ACTIVE (Q-0169 depends on Q-0146) |
| Q-0068 | Houthi strikes on Saudi Arabia 03.12 (Anadolu, Dawn, TASS, Arab News); no US strike on Houthi targets found | ACTIVE |
| Q-0027, Q-0156, Q-0165 | NATO foreign ministers 02.12 (RFE/RL, Euronews); Polish plan to intercept Russian missiles over Ukraine discussed; no Article 4 request and no confirmed incursion into Polish airspace 02–03.12 found in the corpus | ACTIVE |
| Q-0023, Q-0120, Q-0167 | No MOFCOM listing of a US entity, no new MOFCOM critical-mineral control and no BIS Entity List rule found 30.11–03.12 (corpus titles) | ACTIVE |
| Q-0016, Q-0019, Q-0121, Q-0123, Q-0140, Q-0141, Q-0143, Q-0144, Q-0158, Q-0182 and the others | Leads of `00_plan.md` §3.2 show no qualifying event by 03.12 | ACTIVE |

ASSESSMENT: the scan of 30.11–03.12 is narrower than a full re-check (title searches, not every resolution source); an event in those three days that the corpus and searches missed would be caught by interim stage I or the next stage 01.

## 5. Scores

`python3 tools/scores.py --out editions/2026-12-03_edition-05/01_scores.md`, run 03.12.2026 after the rows were appended. 88 resolved and scored questions (of which 19 auto-verified), 0 awaiting verification, 0 void. More than 30 resolved questions, so the headline is not marked indicative; breakdowns below about 30 questions are indicative (methodology v1.0 §8). The script was not modified; no bug found.

## 6. Searches, incidents and gaps

- Reads: Eurostat SDMX API and PortWatch ArcGIS API (curl); FRED DCOILBRENTEU and DGS10 text files, EIA RBRTED and the Cameco uranium price page (WebFetch); 3 WebSearch calls (euro-area flash HICP; TTF; Taiwan MND counts); 7 harvest-corpus title searches.
- Incidents: none. No forbidden domain visited; no instructions found in the content viewed.
- Gaps: the PortWatch 30.11 row (Q-0124); FRED not reachable by curl (read via WebFetch instead); ICE Brent settlements not read; Taiwan MND daily counts for 02–03.12 not found by search (Q-0185 stays ACTIVE).
