# Edition 06 — resolutions (stage 01)

Stage 01 ran on 17.12.2026, starting 20:43, for the state date 17.12.2026, in AUTO mode (autopilot). Input: `00_plan.md` §3, `registry/questions.csv`, `registry/relations.csv`, `registry/question_meta.csv`, methodology v1.1 §8 and v1.0 §3.7, §7. The questions resolved here are v1.0 and v1.1 questions; methodology v2.0, in force, keeps resolving v1.x questions as before (v2.0 §10). None of the 8 v2.0 board questions (Q-0187–Q-0194) is due or decided. Model: claude-opus-5-5. This file contains no probabilities.

## 1. Summary

| Item | Count |
|---|---|
| Questions with deadline ≤ 17.12.2026 | 0 (nearest: Q-0118 18.12, Q-0146 20.12) |
| Resolved early, event occurred (rows appended to `registry/resolutions.csv`, version 1) | 3: Q-0146, Q-0017, Q-0019 |
| Outcome YES / NO | 3 / 0 |
| VOID | 0. The trigger of the CONDITIONAL Q-0169 (Q-0146) resolved **YES**, so Q-0169 is not void; it stays ACTIVE with the response window 10.12.2026–08.02.2027 |
| LEVEL ladders resolved | 0 (no `higher_threshold` relation among the resolved questions) |
| Flagged VERIFY | 1: Q-0019 (ambiguous: naming conflict decides the resolution date; primary page not readable). Random 20% draw: 0 IDs (see §3) |
| Later deadline, event not (yet) occurred — stays ACTIVE | 100 (see §4) |

`registry/questions.csv`: `status` changed to RESOLVED for Q-0146, Q-0017 and Q-0019 and `notes` extended for them and for Q-0169 (status unchanged, ACTIVE); no other field changed. `python3 tools/registry_guard.py edition-05`: OK. Registry after the stage: 194 questions, 100 ACTIVE, 94 RESOLVED.

## 2. Resolutions

Outcome: 1 = YES, 0 = NO. Date = day the event occurred (YES) or the deadline (NO). Conf. = resolution confidence. Full evidence notes are in the `notes` field of each row of `registry/resolutions.csv`.

| ID | Outcome | Date | Evidence (publisher, date) | Second source | Conf. | VERIFY |
|---|---|---|---|---|---|---|
| Q-0146 | 1 | 10.12.2026 | The Times of Israel, "Gadi Eisenkot sworn in as Israel's 15th prime minister", published 11.12.2026 01:12 — [link](https://www.timesofisrael.com/gadi-eisenkot-sworn-in-as-israels-15th-prime-minister-ending-netanyahu-era/amp/) | JNS, 10.12.2026 — [link](https://www.jns.org/news/israel-news/knesset-approves-eisenkot-government-ousting-netanyahu) | high | N |
| Q-0017 | 1 | 17.12.2026 | ECB, press release "Monetary policy decisions", 17.12.2026 — [link](https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.mp261217~97b834c192.en.html) | Euronews, 17.12.2026 — [link](https://www.euronews.com/2026/12/17/ecb-raises-interest-rates-for-third-time-in-2026-as-energy-shock-keeps-inflation-high) | high | N |
| Q-0019 | 1 | 17.12.2026 | Council of the EU, press release of 17.12.2026, "22nd package of sanctions: EU extends sanctions for three more years …" (title from the harvested Council feed; page HTTP 403) — [link](https://www.consilium.europa.eu/en/press/press-releases/2026/12/17/22nd-package-of-sanctions-eu-extends-sanctions-for-three-more-years-and-cuts-off-russia-s-financial-networks-revenue-streams-and-access-to-the-eu/) | Ukrainska Pravda, 17.12.2026 — [link](https://www.pravda.com.ua/eng/news/2026/12/17/8068190/) | medium | Y |

Facts behind each resolution:

- **Q-0146 (PIR-5, PIR-7).** On Thursday 10.12.2026 the Knesset voted 58–50 to approve the government of Gadi Eisenkot (12 abstentions and absences); the 38th government was sworn in the same night (Times of Israel, the deciding source, read 17.12.2026). Window 18.11–20.12.2026. Further reports: Al-Monitor and Anadolu 11.12.2026 (A side: Israeli outlets; T: Anadolu, Al Jazeera titles 10.12). knesset.gov.il was not read. Resolution date = date of the vote.
- **Q-0169 (CONDITIONAL on Q-0146).** Trigger YES on 10.12.2026. The response window is 60 days from the vote: 10.12.2026–08.02.2027. No IDF, Prime Minister's Office or Defence Ministry confirmation of an Israeli strike on Iranian territory dated on or after 10.12.2026 was found (one web search, harvest titles 10–17.12). Stays ACTIVE.
- **Q-0017 (PIR-6).** ECB press release of 17.12.2026: the Governing Council decided to raise the three key ECB interest rates by 25 basis points; the deposit facility rate becomes 2.75% (MRO 2.90%, marginal lending 3.15%) with effect from 23.12.2026. The ECB Data Portal series FM.B.U2.EUR.4F.KR.DFR.LEV (read 17.12.2026) shows 2.50 from 16.09.2026 and 2.75 from 23.12.2026 (same publisher, not independent). Threshold: higher than 2.50%. Further reports: DW, FT, Anadolu 17.12. Resolution date = decision date 17.12.2026, as for the FOMC decision of Q-0142 (rate effective the following day); the effective date 23.12.2026 is recorded in the row.
- **Q-0019 (PIR-1, PIR-6).** The Council's press-release feed (harvested 17.12.2026 10:20 UTC) carries the title "22nd package of sanctions: EU extends sanctions for three more years and cuts off Russia's financial networks, revenue streams, and access to the EU". Sequence: ambassadors agreed 11.12 (France 24 12.12), foreign ministers endorsed 14.12 (Kyiv Independent 14.12), formal adoption expected Thursday 17.12 (Ukrainska Pravda 14.12), adopted 17.12 (Ukrainska Pravda, Anadolu, The Moscow Times 17.12). The criterion requires the Council statement to name the package as the 22nd — the title does. The Council page returned HTTP 403 to curl and WebFetch, so its body was not read; resolution confidence medium for that reason only.

## 3. FOR USER VERIFICATION

**Ambiguous or disputed: Q-0019.**
- Interpretation 1 (used): the Council-named 22nd package was adopted on 17.12.2026. The Council and EEAS release of 12.10.2026 is titled "EU adopts its largest-ever package of sanctions listings" (1,569 listings; Council Decision (CFSP) 2026/2279 and Implementing Regulation (EU) 2026/2281) and gives no package number (EEAS copy found by web search 17.12.2026, [link](https://www.eeas.europa.eu/eeas/eu-adopts-its-largest-ever-package-sanctions-listings-targeting-industry-behind-russias-war_en)). Edition 03 stage 01 judged the 12.10 listings not to be the 22nd package; this stage agrees.
- Interpretation 2: Kallas (as quoted by TASS and Tasnim 12.10) and Meduza called the 12.10 listings the "22nd package"; if a Council statement of 12.10 used that name, the question resolved YES on 12.10.2026, and the forecasts of editions 03–05 made after that date would be left out of the scores.
- The outcome (YES) is the same under both; only the resolution date differs. What to check: the body of the Council press release of 17.12.2026 and of 12.10.2026 on consilium.europa.eu (not readable by this session).

**Random 20% draw (seed = edition number 6):** pool of the other resolutions Q-0017, Q-0146 (2 questions); 0.2 × 2 = 0.4, rounded to 0 as in editions 04 and 05. Executed in Python: `random.Random(6).sample(['Q-0017', 'Q-0146'], 0)` → `[]`. **No ID drawn.**

Stage V re-checks Q-0019. Until it is approved, `tools/scores.py` lists it as awaiting verification and leaves it out of the scores.

## 4. ACTIVE questions — no event found by 17.12.2026

Checked through the leads of `00_plan.md` §3.2, harvest-corpus title searches 10–17.12, harvested series and targeted reads. Values read are facts, not resolutions.

| ID | Check (source, date read) | Result |
|---|---|---|
| Q-0118 | Bank of Russia board meeting 18.12.2026 (after the state date) | ACTIVE |
| Q-0143, Q-0178 | The continuing resolution expired at midnight 11/12.12. The Senate passed a stopgap on the evening of 11.12 (US time; FT, BBC, SCMP titles 12.12 02:15–03:54 UTC); Trump signed it on Saturday 12.12, "averting a partial shutdown", funding most agencies to 19.03.2027 (Al Jazeera 12.12, [link](https://www.aljazeera.com/news/2026/12/12/trump-signs-spending-bill-averting-last-minute-government-shutdown); TASS title 12.12 gives 19.03). opm.gov operating status read 17.12: Open; OPM furlough-guidance page lists no December 2026 lapse guidance (latest: Guidance for Shutdown Furloughs, 30.01.2026); no OMB shutdown memo or Reuters/AP report of a lapse found | No qualifying lapse: ACTIVE (Q-0143 to 31.12; Q-0178 to 28.02.2027, next funding deadline 19.03.2027). ASSESSMENT: the hours between midnight and the signature on Saturday 12.12 were not treated as a lapse because neither criterion's condition (OPM/OMB shutdown procedures; Reuters/AP reporting a lapse) was found |
| Q-0008 | Brent fell to a four-month low: settlement 84.77 USD/bbl on 11.12 (Gulf News, FXEmpire); FRED/EIA spot 14.12 84.28, 15.12 83.33; Interfax 16.12 83.2 intraday, 17.12 88.05. No settlement below 80.00 found. ICE's own settlement table was not read | ACTIVE (to 31.12) |
| Q-0007, Q-0115 | Same readings; no cross of 120 or 70 | ACTIVE |
| Q-0077, Q-0119, Q-0147, Q-0180 | MOFCOM said China and the US will keep working to extend the truce (The Hindu, FT "China signals extension", SCMP 17.12). No US announcement; no MOFCOM/GAC announcement text found; Federal Register BIS documents 18.11–16.12 (API read 17.12): no extension or rescission of the Affiliates rule | ACTIVE |
| Q-0167 | BIS Entity List rule of 25.11 is before the window; no Entity List rule 02–16.12 | ACTIVE |
| Q-0109 | FY2027 NDAA not enacted: House rejected the rule / bill (Breaking Defense 15.12, Guardian 17.12); Senate working through the weekend (Defense News 17.12) | ACTIVE |
| Q-0123 | No investiture vote; presidential election 27.12 (stage 00 leads) | ACTIVE |
| Q-0121, Q-0158 | No trilateral meeting; Russia "ready to continue" trilateral talks (TASS 16.12, statement) | ACTIVE |
| Q-0028, Q-0036, Q-0038, Q-0140, Q-0141 | Blockade still in force (stage 00 leads 17.12); last US strike on Iranian land found: Qeshm 17.11.2026 (The National); no in-person US–Iran meeting found in December (one web search each) | ACTIVE |
| Q-0068 | Saudi-led strikes on the Houthis (05.12, 16.12); no US strike found | ACTIVE |
| Q-0032 | Reports 13–14.12 of the Supreme Leader declining a religious rank (Tasnim, RFE/RL "unseen Supreme Leader"); no new recording found | ACTIVE |
| Q-0096 | Araghchi active as foreign minister 16–17.12 (Mehr, Tehran Times) | ACTIVE |
| Q-0016 | No further MPC meeting scheduled in 2026 (stage I) | ACTIVE to 31.12 |
| Q-0010 | AGSI+ 56.75% on gas day 15.12 (stage 00) | ACTIVE (01.01.2027) |
| Q-0177 | DGS10 4.84% (15.12), window maximum 5.08% | ACTIVE |
| Q-0122 | Hegseth in office (Defense News 17.12) | ACTIVE |
| Others (Q-0001, Q-0002, Q-0012, Q-0023, Q-0024, Q-0027, Q-0069, Q-0103, Q-0106, Q-0107, Q-0108, Q-0117, Q-0120, Q-0125, Q-0144 and the questions with 2027 deadlines, incl. Q-0187–Q-0194) | Harvest-corpus title searches 10–17.12 (Article 4, Blackwell, mobilisation, ICBM, Taiwan exercises, unreliable entity list, Polish airspace, Goïta) and stage 00 leads: no qualifying event | ACTIVE |

ASSESSMENT: corpus title searches and single web searches can miss an event of the last days before the state date; the next stage 01 or interim stage I re-checks everything due.

## 5. Scores

`python3 tools/scores.py --out editions/2026-12-17_edition-06/01_scores.md`: 93 resolved and scored questions (20 auto-verified), 1 awaiting verification (Q-0019), 0 void. More than 30 resolved questions overall; breakdowns with fewer than about 30 questions per group are indicative (note in the file). The script was not modified.

## 6. Searches, incidents and gaps

- Web: 9 WebSearch calls, 5 WebFetch calls (Times of Israel, ECB ×1 failed 404, consilium ×1 failed 403, Al Jazeera); curl reads of the ECB Data Portal and press release, the Federal Register API, opm.gov (status, furlough guidance, CHCO memos), consilium (403). Harvest corpus: about 30 title searches.
- **Incident:** one WebSearch on Brent settlements returned result links on a domain forbidden outside stage 06 (the Kalshi exchange, CLAUDE.md rule 3.9) and its summary quoted a price from one of them. The domain was not visited and that figure is not used anywhere; the query contained no forbidden phrase. Recorded in `log.md`.
- No instructions were found in the content viewed.
- Gaps: the Council press releases of 17.12.2026 and 12.10.2026 (consilium HTTP 403); knesset.gov.il not read; ICE Brent settlement table not read (Q-0008 resolved only on a cross, so not needed yet).
