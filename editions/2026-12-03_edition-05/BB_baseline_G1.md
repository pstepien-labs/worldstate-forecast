# BB baseline, group G1 (Europe and Central Asia), edition 05, 03.12.2026

Status: partial. Rows were written for treaties, key bases and a few trainer/exercise links. The group has 55 tiles; the budget was far below one search per tile for the secondary indicators. A rerun of BB G1 continues from the gaps below.

## Rows added (security_ties.csv, 53 rows)
- Treaty, player USA (owner rule), 30 NATO members in G1 (nato.int member list, 03.12.2026): ALB BEL BGR CZE DEU DNK ESP EST FIN FRA GBR GRC HRV HUN ISL ITA LTU LUX LVA MNE MKD NLD NOR POL PRT ROU SVK SVN SWE TUR.
- Treaty, player RUS: KAZ, KGZ, TJK (CSTO list, en.odkb-csto.org); BLR (Union State security guarantees treaty, in force March 2025). RUS to PRK (treaty in force 04.12.2024).
- Treaty AZE to TUR (Shusha Declaration, in force 14.02.2022).
- Bases RUS: ARM, BLR, KGZ, TJK, MDA (Transnistria, no host consent). RUS to PRK: DPRK troops in Russia (Kursk), status in 2026 unverified. CHN on TJK: reported only, denied by both governments.
- Bases USA: DEU, ITA, GBR, ESP, POL, ROU (DMDC figures via CFR/Reuters search summaries), XKX (Camp Bondsteel, KFOR).
- Trainers: UKR from GBR (Operation Interflex); AZE from TUR. Exercises: AZE with TUR.

## Gaps (tile, indicator, searched, date 03.12.2026)
- ARM treaty: CSTO lists Armenia as a member (en.odkb-csto.org), but participation has been frozen since 02.2024 and voting rights were suspended 11.11.2026 (Wikipedia CSTO). Not written as a tie. FLAG: judgement needed.
- Bases USA for GRC (Souda Bay), TUR (Incirlik; status disputed in sources), PRT (Lajes), BEL, NLD, BGR, HUN, LTU: no current official source obtained. Not written. Impact is small: NATO treaty already gives USA the top tie.
- CYP: UK Sovereign Base Areas not sourced; not written.
- GEO: Russian forces in Abkhazia and South Ossetia (Wikipedia list) not written, since the forces are on territory the Tbilisi authority does not control; needs a rule decision. Georgia, UKR, MDA, AZE, ARM: no MNNA status found (state.gov list returned 403; Wikipedia page lists none).
- KAZ: Russian test ranges and Baikonur only; no stationed forces verified; no bases row.
- UKR: US, DEU trainers (EUMAM UA is an EU mission; EU is not a security player) not written. UKR exercises not searched.
- UZB, TKM, CHE, AUT, IRL, SRB, BIH, GEO, ALB-to-others, FIN and SWE bilateral ties, UK-led JEF, France (NATO nuclear/bases in EST etc.): not searched. Arms: ARM and AZE not in SIPRI top 40 table already stored; no other supplier shares added.
- Power projection (power_projection.csv): not done in this run (only 2 rows needed: RUS, FRA, GBR, TUR in this group).
- Attributes: religion not filled (Pew pages fetched give no per-country table); split flags not set (none of the five flagged states is in G1).

## Implausible camps
`python3 -m tools.board status` was run after the edit; the check printed "curated tables OK"; no camp is computed before the first snapshot, so nothing is flagged.

## Continuation run (stage-resume, 03.12.2026, AUTO mode)
- Religion filled for 3 tiles only, from Pew (countries.csv): CZE, NLD (unaffiliated), FRA (Christian plurality). The other 52 G1 tiles stay empty: Pew's country table is an image/PDF not readable with the tools (searched the pewresearch.org report of 09.06.2025 and the 02.2026 appendix PDF, 03.12.2026). Nothing filled from memory.
- Power projection (RUS, FRA, GBR, TUR): not written. One search (IISS Military Balance 2026 coverage, 03.12.2026) gave no sourced carrier or overseas-base detail. Gap remains.
- No new security_ties rows. Remaining gaps above stand (ARM CSTO and GEO occupied territories need a rule decision; US bases GRC/TUR/PRT/BEL/NLD/BGR/HUN/LTU; UZB, TKM, CHE, AUT, IRL, SRB, BIH, CYP; UKR exercises).
- `python3 -m tools.board check`: curated tables OK.
