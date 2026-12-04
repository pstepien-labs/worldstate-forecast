# Stage BF — Board forecasts, edition 05 (state date 03.12.2026)

Methodology v2.0 §7 and §14. One forecasting session, run on 04.12.2026, recorded as run `AGG_RT` (the official forecast). Rows: `BF_rows.csv`, appended to `registry/forecasts.csv` with `python3 tools/pipeline.py append-forecasts … --run AGG_RT`. Inputs: `BU_board.md`, `world_board/board.csv` (snapshot 05), `world_board/moves.csv`, `world_board/curated/security_ties.csv`, `registry/questions.csv`, `registry/question_meta.csv`, plus web checks of the current status of each instrument (sources below). No benchmark, market or forecasting site was opened; earlier forecasts were read only through `pipeline.py lens-rows AGG_RT`.

## 1. Scope

- **Active board questions before this edition:** none. Edition 05 is the first World Board edition, so every forecast below is a new one and there is no previous forecast to compare with.
- **v1.x questions:** not re-forecast (methodology v2.0 §14); they keep their last official forecast until resolved.
- **Base rate:** the board has one snapshot, so there is no history of shifts per firmness level yet. Each forecast starts from the persistence baseline (`p_status_quo` = 0.10, since every question needs a change for YES) and adjusts with the documented timing of comparable instruments where one exists (the Fiji and Vanuatu treaties for Q-0187).

## 2. New questions (8)

All questions: type `BOARD`, origin `BOARD`, rating `NEW`, created 04.12.2026, `p_status_quo` 0.10. Full criteria in `registry/questions.csv`.

| ID | Form | Tile(s), dimension | Question | Deadline | Horizon | Driver | Impact / decision |
|---|---|---|---|---|---|---|---|
| Q-0187 | BOARD_MOVE | SLB, security | Australia–Solomon Islands Treaty (signed 25.11.2026) in force | 30.06.2027 | Y | D10 | 2 / 0 |
| Q-0188 | BOARD_MOVE | SAU, PAK, TUR, security | Mecca Joint Defence Agreement in force | 30.06.2027 | Y | D10 | 4 / 1 |
| Q-0189 | BOARD_MOVE | ARM, security | Armenia formally notifies withdrawal from the CSTO | 31.12.2027 | M | D10 | 3 / 1 |
| Q-0190 | BOARD_MOVE | SDN, security | Russian naval logistics facility in Sudan in force or staffed | 31.12.2027 | M | D10 | 3 / 0 |
| Q-0191 | BOARD_MOVE | SRB, economic (energy) | Sale of Gazprom Neft's controlling stake in NIS completed | 30.06.2027 | Y | D5 | 2 / 0 |
| Q-0192 | BOARD_MOVE | UKR, security | Formed European unit (≥100) or force HQ deployed in Ukraine under a multinational force | 31.12.2027 | M | D3 | 5 / 2 |
| Q-0193 | BOARD_PATRON | MLI, security | Mali's direct security patron stops being Russia through moves | 31.12.2027 | M | D10 | 3 / 0 |
| Q-0194 | BOARD_MOVE | AZE, security | US–Azerbaijan contract for, or delivery of, major defence articles | 31.12.2027 | M | D10 | 2 / 0 |

**What each move does to the board** (rules of methodology v2.0 §3, as stated in each criterion):
- Q-0187: adds an AUS security-partnership tie on SLB, which has no security patron today.
- Q-0188: adds mutual-defence treaty ties among SAU, PAK and TUR. On the TUR tile, the SAU and PAK ties equal the NATO tie (40 points each).
- Q-0189: ends the RUS alliance tie on ARM. The treaty indicator is not counted today: BB G1 left a rule decision on frozen membership open.
- Q-0190: a base by invitation is a decisive move and would make RUS the security patron of SDN.
- Q-0191: ends Russian control of Serbia's only refinery (concession or asset, energy channel). RUS is the second economic tie on SRB.
- Q-0192: troops by invitation are a decisive presence move and add a bases tie for the sending state on UKR, whose only patron tie today is US arms.
- Q-0193: MLI's only security tie is the Russian presence, so a withdrawal, a regime change that ends it, or a decisive move by another player changes the patron.
- Q-0194: adds a USA arms tie on AZE (security: TUR direct patron, US camp).

**Decisions on the mix (AUTO mode, no user):**
- No `BOARD_SHARE` question and no `BOARD_FIRMNESS` question this edition. The first snapshot has 101 tiles with no security data, a one-row power-projection table and 2023 trade flows (BU_board.md §6). Camp shares and firmness levels will move mostly through curation and data rebuilds, not through moves, so such questions would score the data work, not the forecast.
- The one `BOARD_PATRON` question (Q-0193) counts only changes caused by moves dated on or after 05.12.2026. Curation and rule changes are excluded.
- No question about persons, statements or headlines.
- `pir` is left empty, because v2.0 has no PIRs. `type` is `BOARD`.

## 3. Facts used (status of each instrument, checked 04.12.2026)

| Date | Fact | Publisher | URL |
|---|---|---|---|
| 25.11.2026 | Australia and Solomon Islands sign a treaty in Canberra; PM Wale asked about the 2022 China pact says talks with China are "ongoing"; China does not confirm it is ended (DONE: signature) | Al Jazeera | https://aljazeera.com/news/2026/11/25/solomon-islands-signs-security-deal-with-australia |
| 25.11.2026 | PM Wale says he has his parliament's support to ratify (DECL) | NIT (search summary) | https://nit.com.au/25-11-2026/27702/those-days-are-done-historic-solomons-treaty-signed |
| 26.11.2026 / 27.11.2026 | Fiji–Australia Veitacini Treaty (signed 06.07.2026) and Vanuatu–Australia Nakamal Agreement (signed 29.06.2026) enter into force (DONE) | Australian PM | https://www.pm.gov.au/media/entry-force-fiji-australia-vuvale-union-and-ocean-peace-alliance-veitacini-treaty · https://www.pm.gov.au/media/entry-force-landmark-vanuatu-australia-nakamal-agreement |
| 07.08.2026 | Mecca Joint Defence Agreement signed (SAU, PAK, TUR); in force when the last instrument of ratification is deposited with its secretariat (DONE: signature) | Al Jazeera; search summary of reports | https://www.aljazeera.com/news/2026/8/7/turkiye-saudi-arabi-pakistan-sign-joint-defence-agreement-whats-in-it |
| 23.10.2026 | Pakistan's Foreign Office announces completed ratification and says Saudi Arabia has completed its own (DECL) | Hürriyet Daily News | https://www.hurriyetdailynews.com/pakistan-ratifies-defense-pact-with-turkiye-saudi-arabia-228538 |
| 27.11.2026 | Türkiye's presidential ratification published in the Official Gazette (DONE) | Hürriyet Daily News; The Defense Post | https://www.hurriyetdailynews.com/erdogan-signs-mecca-pact-completes-turkiyes-approval-229912 · https://thedefensepost.com/2026/11/28/turkey-mecca-defense-pact/ |
| 11.11.2026 | CSTO Collective Security Council strips Armenia of voting rights; no formal withdrawal notice from Yerevan (DONE) | Economist.kg | https://economist.kg/en/armenia-stripped-of-voting-rights-in-csto/ |
| 05.06.2026 | Armenian prime minister: "we'll decide and we'll leave" (DECL) | Meduza | https://meduza.io/amp/en/news/2026/06/05/we-ll-decide-and-we-ll-leave-armenian-leader-says-of-russian-led-defense-bloc |
| 04.11.2026 | Russia–Sudan 2020 naval base agreement still unratified; 30.10.2026 Moscow talks offered a free economic zone, no base mentioned (DISP: the Moscow Times pages returned by search carry inconsistent dates and were not used) | Rio Times | https://www.riotimesonline.com/sudan-russia-port-sudan-naval-base-unratified-red-sea-zone-2026/ |
| 09.08.2026 | Syria–Russia memorandum turns Hmeimim and Tartus into joint training centres (DONE: memorandum; Russian presence unclear) | Al-Monitor; The National | https://www.al-monitor.com/originals/2026/08/syria-says-reached-deal-moscow-fate-russian-bases · https://thenationalnews.com/news/mena/2026/08/09/syria-and-russia-agree-to-transform-military-bases-into-joint-training-centres |
| 19.01.2026 | MOL signs binding heads of agreement for Gazprom Neft's 56.15% of NIS; SPA planned by 31.03.2026; completion needs OFAC and Serbian approvals (DONE: HoA) | N1; Oil & Gas Journal | https://n1info.rs/english/news/hungarian-mol-signs-framework-agreement-to-buy-majority-stake-in-nis/ · https://ogj.com/general-interest/news/55344522/mol-agrees-to-acquire-majority-ownership-of-serbian-nis-as-pancevo-refinery-begins-start-up-activities |
| 05.11.2026 | OFAC licenses preparatory transactions for the NIS share purchase, valid to 28.02.2027; completion needs a separate authorisation (DONE) | Interfax (search summary) | https://interfax.com/newsroom/top-stories/119809/ |
| 06.01.2026 | UK, France and Ukraine sign a declaration of intent on a Multinational Force to deploy after a ceasefire (DECL) | Al Jazeera; Kyiv Independent | https://www.aljazeera.com/news/2026/1/6/ukraine-talks-in-paris-yield-significant-progress-on-security-pledges · https://kyivindependent.com/zelensky-uk-france-sign-declaration-on-multinational-force-deployment-in-ukraine-post-war |
| 24.10.2026 | Ukraine and Russia signal willingness to resume US-brokered talks; no ceasefire (DECL) | Boston Globe (AP) | https://www.bostonglobe.com/2026/10/24/world/ukraine-russia-peace-talks-melania-trump-obstacles/ |
| late 04.2026 | Africa Corps confirms withdrawal from Kidal together with Malian forces (DONE) | Al Jazeera; NV | https://www.aljazeera.com/amp/news/2026/4/29/what-role-has-russia-played-in-malis-security-and-the-sahel-region · https://english.nv.ua/nation/russian-mercenaries-abandon-a-key-malian-city-50603421.html |
| 01.12.2026 | US Section 907 determination for Azerbaijan; Strategic Partnership Charter signed (DONE / DECL) | Euronews; RFE/RL (move MV-05-G1-02) | https://www.euronews.com/2026/12/01/trump-and-aliyev-sign-strategic-charter-as-us-ends-34-year-restrictions-on-azerbaijan |

Gaps: no source found for the date of deposit of the Mecca pact instruments; the Solomon Islands ratification timetable (BU_board.md mentions January–February 2027) was not confirmed by a source in this stage; no November–December 2026 source on Mali or on the state of Ukraine–Russia talks; whether the NIS sale and purchase agreement has been signed is not confirmed.

## 4. Forecasts (official, run AGG_RT, dated 04.12.2026)

Change from the previous forecast: none possible, all questions are new.

| ID | p | Confidence | Reasoning |
|---|---|---|---|
| Q-0187 | 0.60 | medium | SLB has no security tie on the board. Entry into force would give AUS a partnership tie and put SLB in the US camp. The two sister Pacific treaties each took about five months from signature to entry into force (Fiji 06.07 to 26.11.2026, Vanuatu 29.06 to 27.11.2026), and PM Wale says he has parliament's support, so 7 months fits that base rate. Risks: Honiara's record of no-confidence votes, Chinese pressure (Beijing has not confirmed that the 2022 pact is ended) and the Australian treaty-committee timetable could push the date past June. |
| Q-0188 | 0.78 | medium | All three parties report completed domestic ratification (Pakistan on 23.10, Saudi Arabia per Pakistan's Foreign Office, Türkiye on 27.11.2026). Only the deposit with the secretariat remains, a step the parties control. The main risk is evidence: the secretariat may not publish a date, and the criterion needs a government statement or two sources from different sides. No sign of a late political hold was found. In force, the pact puts SAU and PAK treaty ties equal to the NATO tie on the TUR tile. |
| Q-0189 | 0.22 | low | The freeze (2024), the loss of voting rights (11.11.2026) and the prime minister's statements are signals; the formal notice has been withheld for nearly three years. Yerevan stays in the Eurasian Economic Union, Russia is its economic patron on the board (aligned) and keeps the Gyumri base, so a formal exit costs something and gains little while the bloc's obligations are dormant. The TRIPP works (MV-05-G1-01) and the peace process lower the security cost of leaving. Formal exits by members already frozen out are rare (Uzbekistan 2012). |
| Q-0190 | 0.08 | medium | The 2020 agreement has stayed unratified for six years despite repeated announcements of an understanding, and no ratification was found as of 04.11.2026. The 30.10.2026 talks reportedly offered an economic zone, not a base. Sudan's army-led government is at war with the RSF, has no legislature and balances Russia against Gulf, Egyptian and US pressure. Russia's motive has grown since its Syrian bases became joint training centres (09.08.2026), which keeps the forecast only slightly below the persistence baseline. |
| Q-0191 | 0.35 | low | Binding heads of agreement were signed in January 2026 and an SPA was planned by 31.03.2026. By 05.11.2026 OFAC had licensed only preparatory transactions (to 28.02.2027). Completion still needs a further OFAC authorisation, Russian government consent and Serbian approvals. All four sides say they want the deal, but three governments can each delay it, and about 8 months have already slipped against the plan. |
| Q-0192 | 0.12 | low | The force is tied to the day after a ceasefire (Paris declaration, 06.01.2026), and no ceasefire was found as of early December 2026. Moscow rejects NATO-country troops in Ukraine and may make their absence a condition of any truce. Contributors have given no firm troop numbers. The 13-month window still leaves a chance of a truce followed by a fast deployment, so the forecast is just above the persistence baseline. |
| Q-0193 | 0.13 | low | MLI's only security tie is the Africa Corps presence. The patron changes only if Russia leaves, if the authority in Bamako falls and its successor ends the presence, or if another player deploys by invitation. Africa Corps lost standing at Kidal (April 2026) and JNIM pressure is high, but Russia has stepped up arms deliveries and the junta has no other patron after expelling French forces and the UN mission. ASSESSMENT: Russian exits from African client states have so far followed regime collapse, and even a change in Bamako need not end the presence before the deadline. |
| Q-0194 | 0.25 | low | The Section 907 determination (01.12.2026) removed the legal bar, and the Charter signals intent. But a signed FMS case usually takes a year or more from request through notification to signature, and members of Congress close to Armenia can slow notifications. ASSESSMENT (not verified against SIPRI; AZE is outside the curated top-40 table): Azerbaijan buys mainly from Türkiye and Israel. A modest direct commercial sale or munitions contract would also count, and 13 months leaves room for one. |

## 5. Process notes

- Blindness: no `06_*` or `07_annex_benchmarks.md` file, no `registry/benchmarks.csv`, no `reviews/learning/`, `social/`, `docs/data/` or `docs/briefs/` was opened, and no forbidden domain was visited. A direct `head` of `registry/forecasts.csv` was blocked by `tools/blindness_guard.py`. That read was not needed and was not worked around. Earlier rows were read only through `lens-rows AGG_RT`.
- Searches: 13 WebSearch, 3 WebFetch (one fetched page, ASPI Strategist, turned out to be a 2017 article on the earlier treaty and was not used). No instructions were found in the content viewed. Several search results relayed Moscow Times pages with inconsistent dates, and they were not used.
