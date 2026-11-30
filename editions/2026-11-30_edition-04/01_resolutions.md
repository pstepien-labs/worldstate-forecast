# Edition 04 — resolutions (stage 01)

Stage 01 run on 30.11.2026 20:41–20:57 for the state date 30.11.2026, in AUTO mode (autopilot). Input: `00_plan.md` §3, `registry/questions.csv`, `registry/relations.csv` and `registry/question_meta.csv` (both header only: no CONDITIONAL pair and no LEVEL ladder exists yet), methodology v1.1 §8 and v1.0 §3.7, §7. Model: claude-opus-5-5. This file contains no probabilities.

## 1. Summary

| Item | Count |
|---|---|
| Questions on the stage 00 list with deadline ≤ 30.11.2026 | 14 |
| Resolved in this stage (rows appended to `registry/resolutions.csv`, version 1) | 15: 12 of the 14 due questions + 3 later-deadline questions whose event occurred (Q-0030, Q-0097, Q-0116) |
| Outcome YES / NO | 6 / 9 |
| VOID | 0 (no CONDITIONAL question exists) |
| Flagged VERIFY | 5 (3 ambiguous + 2 drawn at random) |
| Deadline passed but not resolved (deciding data not yet published) | 2: Q-0124, Q-0126 |
| Later deadline, event not (yet) occurred — stays ACTIVE | 62 (see §4) |

`registry/questions.csv`: `status` changed to RESOLVED for the 15 questions and `notes` extended for them and for Q-0124 and Q-0126; no other field changed (word diff checked). `python3 tools/registry_guard.py edition-03`: OK. Registry after the stage: 150 questions, 64 ACTIVE, 86 RESOLVED.

## 2. Resolutions

Outcome: 1 = YES, 0 = NO. Date = day the event occurred (YES) or the deadline (NO). Conf. = resolution confidence. Full evidence notes are in the `notes` field of each row of `registry/resolutions.csv`.

| ID | Outcome | Date | Evidence (publisher, date) | Second source | Conf. | VERIFY |
|---|---|---|---|---|---|---|
| Q-0022 | 1 | 24.11.2026 | VOA Chinese (MOFCOM Announcement No. 59 of 2026), 25.11 — [link](https://www.voachinese.com/a/china-temporarily-extends-suspension-of-dual-use-rare-earth-export-controls-for-us-20261125/8227930.html) | ChemNet (PriceSeek) — [link](https://news.chemnet.com/toutiao/detail-97541.html) | medium | N |
| Q-0030 | 1 | 19.11.2026 | Kremlin, "Meeting with US President Donald Trump", 19.11 — [link](http://en.kremlin.ru/events/president/news/81302) | White House declaration, 19.11 — [link](https://www.whitehouse.gov/briefings-statements/2026/11/u-s-russia-china-heads-of-state-declaration-toward-peace/) | high | N |
| Q-0097 | 1 | 20.11.2026 | The Kyiv Independent (Polish MoD, Operational Command), 20.11 — [link](https://kyivindependent.com/poland-reports-airspace-violation-during-russian-attack-on-ukraine-investigates-debris-crash/) | Anadolu (Polish prosecutors: three Kh-101) — [link](https://aa.com.tr/en/europe/polish-prosecutors-identify-3-russian-cruise-missiles-that-entered-polish-airspace/4134266) | medium | Y (ambiguous) |
| Q-0104 | 0 | 30.11.2026 | Eversheds Sutherland, 25.11 — [link](https://www.eversheds-sutherland.com/en/global/insights/sanctions-updates-in-europe-november-2026) | European Pravda (Council act of 25.11), 25.11 — [link](https://www.eurointegration.com.ua/eng/news/2026/11/25/7250777/) | medium | Y (ambiguous) |
| Q-0116 | 1 | 28.11.2026 | RBC (MoD daily summary: 1,601 UAVs), 28.11 — [link](https://www.rbc.ru/rbcfreenews/6b0a9af67a9d86199a337b23) | Interfax (MoD daily summary 29.11: 1,612 fixed-wing UAVs) — [link](https://www.interfax.ru/russia/1132096) | high | N |
| Q-0127 | 0 | 30.11.2026 | Rzeczpospolita (GUS flash: 3.1% y/y), 30.11 — [link](https://www.rp.pl/dane-gospodarcze/art45561911-inflacja-w-polsce-w-dol-i-to-mocniej-od-prognoz-sa-nowe-dane-gus) | Finwire, 30.11 — [link](https://finwire.pl/artykuly/inflacja-listopad-2026-szybki-szacunek-gus) | high | Y (random) |
| Q-0129 | 0 | 30.11.2026 | Fox News, 18.11 — [link](https://www.foxnews.com/world/iran-targets-us-air-base-kuwait-us-defensive-strikes-criticism-gulf-states) | Al Jazeera, 17.11 — [link](https://www.aljazeera.com/news/2026/11/17/kuwait-reports-drone-attacks-as-iran-us-trade-attacks-on-qeshm-and-bahrain) | low | Y (ambiguous) |
| Q-0130 | 0 | 30.11.2026 | Taiwan MND press release list, read 30.11 — [link](https://www.mnd.gov.tw/en/news/PressReleaseList) | Taiwan Security Monitor, week 16–22.11 — [link](https://taiwansecuritymonitor.substack.com/p/pla-activity-update-the-week-of-november-070) | high | Y (random) |
| Q-0131 | 1 | 30.11.2026 | NBP API, table 232/A/NBP/2026 (4.4732) — [link](https://api.nbp.pl/api/exchangerates/rates/a/eur/2026-11-24/2026-11-30/?format=json) | nbp.pl table A — [link](https://nbp.pl/en/statistic-and-financial-reporting/rates/table-a/) | high | N |
| Q-0133 | 1 | 29.11.2026 | The Statesman (PP 132, PSOE 116, Vox 52), 30.11 — [link](https://www.thestatesman.com/world/spain-election-results-2026-sanchez-concedes-defeat-as-pp-vox-secure-majority-1503668645.html) | Pollar — [link](https://pollar.news/en/event/spain-vote-snchez-quits-psoe) | high | N |
| Q-0135 | 0 | 30.11.2026 | The Korea Herald (Yonhap), 20.11 — [link](https://www.koreaherald.com/article/10943526) | The Diplomat — [link](https://thediplomat.com/2026/11/when-will-trump-meet-kim-jong-un-again) | high | N |
| Q-0136 | 0 | 30.11.2026 | Interfax-Ukraine, 27.11 (vote scheduled 09.12) — [link](https://en.interfax.com.ua/news/economic/1243874.html) | sud.ua, 27.11 — [link](https://sud.ua/en/news/ukraine/378851-kabmin-skhvalyv-proiekt-derzhbiudzhetu-2027-do-druhoho-chytannia-bilshe-koshtiv-viiskovym-veteranam-ta-hromadam) | high | N |
| Q-0137 | 0 | 30.11.2026 | Ukrinform (Zelensky: exchange being prepared), 26.11 — [link](https://www.ukrinform.net/rubric-ato/4189070-zelensky-announces-preparations-for-next-prisoner-exchange.html) | Ukrainska Pravda (Coordination HQ), 25.11 — [link](https://www.pravda.com.ua/news/2026/11/25/8064608/) | medium | N |
| Q-0138 | 0 | 30.11.2026 | OFAC Recent Actions, read 30.11 — [link](https://ofac.treasury.gov/recent-actions) | OFAC action of 19.11 (tags checked) — [link](https://ofac.treasury.gov/recent-actions/20261119) | high | N |
| Q-0139 | 0 | 30.11.2026 | MApN press releases 18–27.11, read 30.11 — [link](https://www.mapn.ro/cpresa/index.php) | Marine Insight (last hits 13–14.11, before the window) — [link](https://www.marineinsight.com/3-ships-struck-by-drones-in-black-sea-near-romanias-sulina-canal/) | medium | N |

Notes on single resolutions (facts; dates dd.mm.yyyy):

- **Q-0022.** MOFCOM Announcement No. 59 of 2026 (signed 23.11, posted 24.11) keeps paragraph 2 of Announcement No. 46 of 2024 suspended from 28.11.2026 to 27.01.2027; paragraph 1 (military end users) stays in force. The MOFCOM text was not read (policy list returned HTTP 404); VOA Chinese, ChemNet and CASRAI agree.
- **Q-0030.** Resolved from the Kremlin and White House records of 19.11 (Shenzhen, APEC). The physical presence of both leaders was established in interim stage I (Q-0029, Q-0100).
- **Q-0097.** Night 19/20.11: Russian Kh-101 cruise missiles fell on Polish territory (MoD; prosecutors identified three). Night 23/24.11: the Operational Command confirmed a brief violation by a Russian jet drone near Dorohusk. Both objects entered from Ukrainian airspace — hence the VERIFY flag (§3).
- **Q-0116.** The criterion counts one daily summary. The MoD daily summary of 28.11 gave 1,601 UAVs and that of 29.11 gave 1,612 fixed-wing UAVs; the overnight reports were 1,246 (28.11) and 1,017 (29.11). The MoD Telegram daily-summary posts were not read directly; the named fallback (Interfax) and RBC quote them.
- **Q-0127.** GUS flash 3.1% y/y (October 3.5%); one outlet shows 3.2% in one place — NO under either value.
- **Q-0131.** Harvested series and the API agree for 24–27.11.
- **Q-0133.** Ministry of the Interior page not opened; margin 16 seats over the PSOE.
- **Q-0137.** Searches (EN, UK) and the harvested titles 27.11–01.12 show no exchange; the repatriation of 250 bodies on 26.11 is not a prisoner exchange.

## 3. FOR USER VERIFICATION

Drawn and flagged in this stage. Random sample: `random.Random(4).sample(sorted(rest), 2)` (seed = edition number 4; 0.2 × 12 = 2.4, rounded to 2), drawn from Q-0022, Q-0030, Q-0116, Q-0127, Q-0130, Q-0131, Q-0133, Q-0135, Q-0136, Q-0137, Q-0138, Q-0139. **Drawn: Q-0127, Q-0130.**

| ID | Recorded outcome | Reason for the flag | Reading that would change the outcome |
|---|---|---|---|
| Q-0097 | YES (20.11) | Ambiguous: the criterion asks for objects "coming from the territory or airspace of Russia or Belarus" | The Kh-101 missiles (launched from Russian airspace) and the 23/24.11 drone entered Poland from Ukrainian airspace → NO |
| Q-0104 | NO (30.11) | Ambiguous: on 25.11 the Council added 15 Russian entities to the list subject to tighter export restrictions on dual-use goods (Council press release, HTTP 403 when fetched; content via European Pravda) | The entity annex is an export-restriction list and the Council presented the act as "restricts trade", so it is a new export prohibition → YES (date 25.11) |
| Q-0127 | NO (30.11) | Random sample | — |
| Q-0129 | NO (30.11) | Ambiguous: 18.11 Bahrain confirmed "several Iranian aerial attacks" intercepted without naming a target; Kuwait confirmed "hostile drone attacks" (night 17/18.11) without naming Iran, while Iran claimed Ali Al Salem; 26.11 Kuwait attributed a drone attack on a Kuwaiti air-defence site to Iran (Iran denies). No CENTCOM confirmation in the window | Bahrain's 18.11 confirmation (a campaign aimed at US radars) or Kuwait's interceptions over a base hosting US forces count → YES (date 18.11) |
| Q-0130 | NO (30.11) | Random sample | — |

Under the autopilot these flags go to stage V (independent blind re-check). Until verified they are left out of the scores (`01_scores.md`, "Awaiting user verification").

## 4. Questions not resolved

**Deadline passed, deciding value not yet published (stay ACTIVE, `notes` updated):**

- **Q-0124** (Hormuz ≥ 10 transits on a day 18–30.11): the PortWatch ArcGIS layer metadata is readable (data last edited 24.11), but every query returned HTTP 400 "Invalid URL" on 30.11.2026 (GET and POST, several filters). Harvested daily n_total 18–22.11: 3, 3, 4, 4, 1; no rows 23–30.11. The criterion says the question waits until the series is readable (as Q-0037 did). Next: stage I or stage 01 of edition 05.
- **Q-0126** (FRED Brent spot for 30.11 above 90.00): FRED DCOILBRENTEU read 30.11.2026 has values to 24.11 only (91.80 on 24.11). The value for 30.11 is not yet published; the criterion's "nearest earlier date" rule applies only if 30.11 never gets a value. Next: stage I or edition 05.

**Later deadline, checked in this stage, event not (yet) occurred (stay ACTIVE):**

| ID | Check in this stage |
|---|---|
| Q-0140 | US strike on Qeshm on 17.11 (before the window; anonymous US official). 29.11 CENTCOM destroyed an Iranian USV at sea — a sea target, does not count. No on-record confirmation of a strike on Iranian land 18–30.11 |
| Q-0141 | Araghchi 26–29.11: mediation via Qatar and Pakistan, no direct talks planned; no in-person meeting found |
| Q-0121 | No trilateral meeting found after Abu Dhabi (10–11.11) |
| Q-0019 | 22nd package presented 23.11, not adopted |
| Q-0123 | Serbia: Student List has not nominated a prime minister (Reuters 27.11); government not before the second half of December |
| Q-0146 | Eisenkot mandate runs to 06.12; no Knesset investiture vote by 30.11 |
| Q-0027 | Poland requested more NATO assets after 20.11 (Eastern Sentry) but no Article 4 request found |
| Q-0002 | No death in a NATO state: 20.11 Kh-101 debris — Polish MoD: no casualties; 26.11 deaths in Kuwait (not a NATO state) |
| Q-0032 | No new video or audio of Mojtaba Khamenei found (only written messages and an undated older clip) |
| Q-0117 | TTF front month about 83–88 EUR/MWh on 25–27.11 (Electricity Trading News; Oil Price API) — not above 100 |
| Q-0103, Q-0150 | Cameco: October month-end spot 91.55, long-term 98.00 (dated 30.10); November not yet published (read 30.11) |
| Q-0068 | Strikes on Houthi targets 20–28.11 were by the Saudi-led coalition; no US strike confirmed |
| Q-0016, Q-0118, Q-0128, Q-0142, Q-0145 | Scheduled decisions or releases after 30.11 (MPC 02.12, Bank of Russia 18.12, FAO about 04.12, FOMC 09.12, Eurostat flash 03.12) |

All other ACTIVE questions: harvested titles 17.11–01.12 were scanned for their trigger terms (mobilisation decree, named PLA exercise, Hegseth departure, Baltic cable damage, Blackwell exports, diesel export ban, DSCA Taiwan notification, Article 4, Araghchi replacement, MOFCOM control lists, BIS Affiliates rule, FIMA, Panama slots) — no occurrence found.

## 5. Scores

`python3 tools/scores.py --out editions/2026-11-30_edition-04/01_scores.md` was run after the registry update; the script was not modified. The number of resolved and scored questions is above 30, so the headline scores are not marked indicative; the v1.1 cohort, the importance-weighted Brier and the actor-model scores have no resolved questions yet (no `question_meta.csv` rows). The 5 VERIFY flags of this stage are listed by the script as awaiting verification and left out until approved.

## 6. Gaps and incidents

- Primary texts not read: MOFCOM Announcement No. 59 (HTTP 404 at the list page), the Council press release of 25.11 (HTTP 403), the Spanish Ministry of the Interior results page, stat.gov.pl, rada.gov.ua, The National (Q-0129 named source; searched via other outlets), the MoD Telegram daily summaries (Q-0116). Each resolution names the secondary or fallback source used.
- PortWatch API failure (HTTP 400 on every query, 30.11.2026) — also affects the harvester's `portwatch` dataset; recorded for stage H repair.
- Searches: 27 web searches and 26 page fetches (plus direct API calls to PortWatch); forbidden domains of rule 3.9 blocked in every search. No forecasting service or market was opened. No instructions found in fetched content or harvested data.
- One-off scripts were run from the git-ignored `data/tmp_oneoff/` (inline Python is refused by the permission settings) and deleted at the end of the stage.
