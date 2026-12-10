# Edition 05 — interim resolutions (stage I)

Stage I ran on 10.12.2026, starting 20:50 Warsaw time, in AUTO mode, 7 days after the state date 03.12.2026. Model: claude-opus-5-5. Edition 05 is closed (`status --json`: `edition_closed: true`). This stage makes no forecasts and adds no questions, and this file contains no probabilities.

## 1. Summary

| Item | Count |
|---|---|
| ACTIVE questions before the stage | 106 |
| Deadline before 10.12.2026 | 3 (Q-0124, Q-0128, Q-0142) |
| Resolved (rows appended to `registry/resolutions.csv`, version 1) | 3 |
| Outcome YES / NO / VOID | 2 / 1 / 0 |
| Flagged VERIFY | 1 (Q-0142, random draw); re-checked by stage V in this session: AGREE (version 2, `user_approved` = A) |
| Questions checked for an early YES event (one web search each) | 15, none resolved |
| ACTIVE after the stage | 103 |

`registry/questions.csv`: `status` changed to RESOLVED for Q-0124, Q-0128 and Q-0142, and `notes` extended for those three. No other field changed. `python3 tools/registry_guard.py edition-04`: OK.

## 2. Resolutions

Outcome: 1 = YES, 0 = NO. The date is the day the event occurred (YES) or the deadline (NO).

| ID | Outcome | Date | Evidence (publisher, date) | Second source | Conf. | VERIFY |
|---|---|---|---|---|---|---|
| Q-0124 | 0 | 30.11.2026 | IMF PortWatch Daily_Chokepoints_Data, Strait of Hormuz, read 10.12.2026 — [link](https://services9.arcgis.com/weJ1QsnbMYJlCHdG/arcgis/rest/services/Daily_Chokepoints_Data/FeatureServer/0/query?where=portname%3D%27Strait%20of%20Hormuz%27&outFields=date,portname,n_total,n_tanker&orderByFields=date+DESC&resultRecordCount=20&f=json) | PortWatch Hormuz page (same series, not independent) — [link](https://portwatch.imf.org/) | high | N |
| Q-0128 | 1 | 04.12.2026 | FAO Food Price Index release of 04.12.2026 — [link](https://www.fao.org/worldfoodsituation/foodpricesindex/en/) | Reuters via StreetInsider, 04.12.2026 — [link](https://www.streetinsider.com/Reuters/World+food+prices+extend+monthly+fall+in+November/27436657.html) | high | N |
| Q-0142 | 1 | 09.12.2026 | Federal Reserve, FOMC statement 09.12.2026 — [link](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm) | Business Upturn, 09.12.2026 — [link](https://businessupturn.com/finance/economy/fed-raises-rates-by-25-basis-points-to-4-00-to-4-25-in-unanimous-12-0-vote-saying-inflation-remains-elevated/) | high | Y (random) |

Facts behind each resolution:

- **Q-0124.** The 30.11 row, missing at stage 01 on 03.12, is now published. Daily n_total for 18–30.11.2026 was 3, 3, 4, 4, 1, 1, 0, 1, 2, 3, 2, 3, 7. The maximum was 7 (30.11) against a threshold of 10, so NO, by a margin of 3. The values for 18–29.11 match the stage 01 reading. No independent publisher of this AIS count exists, the same situation as Q-0037. This closes the carry-over from editions 04 and 05.
- **Q-0128.** The FFPI for November 2026 was 132.0 points, down 1.7 points (1.3%) from the revised October level. The threshold is the October value as first published, 133.9. YES, by a margin of 1.9 points. The FAO newsroom and ukragroconsult report the same figure.
- **Q-0142.** The FOMC statement of 09.12.2026 raised the target range by 1/4 point to 4 to 4-1/4 percent, by a 12–0 vote. The implementation note gives the effective date as 10.12.2026. The upper bound of 4.25 is above 4.00, so YES. The harvested FRED DFEDTARU series runs to 09.12 only (4.00). The new range starts on 10.12, and the criterion reads the statement, using FRED only if the statement is unreadable. Two web searches turned up no Reuters or AP item, probably because of index lag. The second sources are Business Upturn and Seeking Alpha. The Federal Reserve's own open-market table confirmed the result in stage V (see `V_autoverify.md`).

## 3. FOR USER VERIFICATION

**Ambiguous or disputed:** none.

**Random 20% draw (seed = 5 × 100 + 10 = 510):** the pool is Q-0124, Q-0128 and Q-0142. 0.2 × 3 = 0.6, which rounds to 1 (edition 04 rounded 2.4 to 2 and edition 05 rounded 0.4 to 0). `random.Random(510).sample(['Q-0124','Q-0128','Q-0142'], 1)` drew **Q-0142**.

**Stage V:** Q-0142 AGREE, so version 2 was appended with `user_approved` = A. The re-check ran in the same session as the resolution, so it was not strictly blind; it used a different Federal Reserve source (see `V_autoverify.md`). Nothing waits for the user.

## 4. Early-YES checks (one search each, nearest deadlines first)

| ID | Check (source, date) | Result |
|---|---|---|
| Q-0146 (and Q-0169) | Eisenkot told the President he had formed a government on 06–07.12. The Knesset vote is due by 14.12 and expected on 10.12 at the earliest (Times of Israel, Al Jazeera, The National 07.12; JNS). No vote reported by 10.12 | ACTIVE |
| Q-0016 | MPC meeting 01–02.12.2026: rates unchanged, reference rate 3.75% (bank.pl, RMF24, comparic.pl). The official NBP statement was not opened. This was the last scheduled meeting of 2026 | ACTIVE until 31.12 (no further scheduled meeting) |
| Q-0019 | The Commission's package of 23.11 (called "22nd package" by Ukrinform and ERR) was still held up on 08–10.12 by Bulgaria and Denmark (harvested: TASS quoting Reuters 08.12, Euronews 10.12). **Naming conflict:** Kallas (TASS, Tasnim) and Meduza, Novaya Gazeta and political.org called the Council listings of 12.10.2026 the "22nd package". Edition 03 stage 01 judged those listings not to be the Council-named 22nd package. This stage did not read the Council press release of 12.10. See §5 | ACTIVE |
| Q-0121, Q-0158 | No trilateral US–Ukraine–Russia meeting reported in December. The latest item is Witkoff after the Kremlin meeting in November: another round will take place, no date | ACTIVE |
| Q-0123 | Assembly constituted 17.11 (90-day deadline about 15.02.2027). No investiture vote reported | ACTIVE |
| Q-0141 | No in-person US–Iran meeting reported in December | ACTIVE |
| Q-0068 | No confirmed US strike on Houthi targets in December 2026. An Iraqi News item dated 01.12.2026 quotes the Houthis blaming a strike on the US, but its text refers to a campaign that began 15.03, so the date is doubtful. Not used | ACTIVE |
| Q-0027, Q-0156 | No Article 4 request found in December 2026 | ACTIVE |
| Q-0069 | No DSCA or State Department notification for Taiwan found in December 2026. Notices have been posted on state.gov since EO 14383 of 06.02.2026 | ACTIVE |
| Q-0024 | No permission for Blackwell exports to the PRC found; the January 2026 rule covers H200-class chips only | ACTIVE |
| Q-0023 | No MOFCOM listing of a US entity found in December 2026 | ACTIVE |
| Q-0125 | Daily slots at 34 since the advisory of 09.11. Advisory A-37-2026 (2027 long-term slot allocation) found; no increase above 34 found | ACTIVE |
| Q-0140 | No confirmed US strike on Iranian territory found in December 2026 | ACTIVE |
| Q-0143, Q-0178 | The continuing resolution runs to 11.12.2026. On 08.12 House Republicans were resisting the Senate package (WJLA, IBTimes, Bloomberg Government). A lapse would begin 12.12 if nothing passes | ACTIVE. The next stage 01 must check 12.12 first |
| Q-0002, Q-0186 | No death on NATO territory from a Russian drone or missile found in December 2026 | ACTIVE |

Checked from harvested series, outside the 15-search limit (values read 10.12.2026):

- **Q-0007, Q-0008, Q-0115.** EIA/FRED Brent spot 18.11–08.12 ranged 91.20–101.36. No lead of a cross of 120, 80 or 70. The ICE settlements were not read.
- **Q-0177.** FRED DGS10 maximum 5.08 (to 08.12), below 5.25.
- **Q-0036.** PortWatch Hormuz daily maximum 7 (18.11–06.12), so a 7-day average above 40 is impossible.
- **Q-0010.** AGSI+ EU storage 59.39% on 08.12 (deadline 01.01.2027).

ASSESSMENT: there was one search per question, and search indexes lag by a few days. An event of 07–10.12 may have been missed; the next stage 01 (state date 17.12) re-checks everything due.

## 5. Notes for the next stage 01 and the owner

- **Q-0019 naming conflict.** The criterion requires a package "named in the Council statement as the 22nd package". Several outlets quoted Kallas calling the 12.10.2026 listings the 22nd package, while the Commission's proposal of 23.11 carries the same number in Ukrinform and ERR. Edition 03 stage 01 settled this as not adopted, and this stage leaves it ACTIVE. If the Council's press release of 12.10 does use that name, the question resolved YES on 12.10. The next stage 01 should read that press release (consilium.europa.eu, which was not readable by curl in this stage).
- **Q-0146.** The confidence vote is due by 14.12, inside the window (deadline 20.12). Its outcome also decides whether the CONDITIONAL Q-0169 goes VOID.
- **Q-0143 and Q-0178.** These turn on whether a lapse begins 12.12.

## 6. Scores, site, searches and incidents

- `python3 tools/scores.py --out editions/2026-12-03_edition-05/01_scores_interim.md`: 91 resolved and scored questions (20 auto-verified), 0 awaiting verification, 0 void. `01_scores.md` of the edition is unchanged.
- `python3 tools/site.py`: docs/ rebuilt (91 resolved).
- Reads: PortWatch ArcGIS API, the FAO FFPI page, FOMC statement and implementation note, Fed open-market table, FRED DFEDTARU/DFEDTARL CSV (curl). 20 WebSearch calls in all: 15 early-YES checks, 4 for second sources (Q-0128 one, Q-0142 three) and 1 more for Q-0019. Harvest corpus title search on sanctions packages.
- Incidents: none. No forbidden domain visited, no forbidden phrase searched, and no instructions found in the content viewed. consilium.europa.eu press-release index returned no parsable content by curl.
