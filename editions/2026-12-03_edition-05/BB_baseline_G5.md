# BB baseline, group G5 (Americas, USA, Canada; 35 tiles), edition 05, 03.12.2026

Status: partial. About 14 searches, 12 fetches (AUTO mode). state.gov and dla.mil returned 403; the Pew PDF appendix was unreadable. A rerun continues from the gaps.

## Rows added (security_ties.csv, 8 rows)
- Treaty CAN-USA (NATO founding member 04.04.1949, nato.int Canada page; owner rule player = USA).
- Bases USA: CUB (Naval Station Guantanamo Bay, US Navy CNIC pages), HND (JTF-Bravo, Soto Cano, 2026), PAN (US-Panama MOU 09.04.2025, rotational presence at 3 sites; Panama says these are not bases).
- MNNA USA: ARG (1998), BRA (2019), COL (2022) (Wilson Center 17.05.2024; Arms Control Association 04.2022). The State Department list was not readable (403); dates are year-only.
- Trainers NIC-RUS (Russian embassy in Costa Rica statement on advisers and military specialists, Tico Times 26.06.2026).

## Attributes (countries.csv)
- Religion filled for 9 tiles: ARG, BRA, CHL, COL, MEX, PER, CAN, USA (Christian), URY (Unaffiliated), from Pew pages. The other 26 tiles are empty (the Pew country table was unreadable).
- Split flag: no G5 tile is flagged and none was investigated; left empty.

## Checked, not written
- Rio Treaty (TIAR): the OAS page (https://www.oas.org/juridico/english/sigs/b-29.html, undated) lists parties incl. ARG, BHS, BRA, CHL, COL, CRI, CUB, DOM, SLV, GTM, HTI, HND, PAN, PRY, TTO, URY, VEN, USA; BOL and MEX denounced it, NIC denounced it in 2012, ECU sent a denunciation note in 2014. Stimson (08.2025) calls it a dead letter. RULE QUESTION for the owner: does the Rio Treaty count as a mutual defence treaty in force? Not written: it would add 15+ treaty rows for a treaty not invoked since 1982 and would distort camps.
- NORAD (CAN-USA): integrated binational command; no stationed-forces fact verified, not written.
- Russia/China in Cuba: SIGINT sites reported by CSIS (Bejucal etc.; China denies) and US officials; no official statement by Cuba or China; not written. No Russian base in Cuba or Venezuela found; RAND (2026) says the capture of Maduro in 01.2026 set Russia back. Venezuela: nothing written.
- Nicaragua authorised temporary entry of foreign troops from 01.07 to 31.12.2026 (Russia, China, US, Mexico, others): temporary and multi-country; the figure of 230 Russian personnel came from one search summary only. Not written as bases.
- Ecuador: the 11.2025 referendum rejected foreign bases; no basing. Puerto Rico is US territory, not a tile.
- US presence or exercises in El Salvador, Dominican Republic, Trinidad and Tobago, Guyana, Paraguay, Argentina, Bahamas, Guatemala: not searched or no verified source.

## Gaps
- Power projection: no component sourced for any state (power_projection.csv has 0 rows after all groups).
- Trainers, exercises, non-SIPRI arms for all small tiles; China/Russia presence in VEN, BOL, ARG, CHL, PER: not searched.
- Religion for 26 tiles: ATG, BHS, BLZ, BOL, BRB, CRI, CUB, DMA, DOM, ECU, GRD, GTM, GUY, HND, HTI, JAM, KNA, LCA, NIC, PAN, PRY, SLV, SUR, TTO, VCT, VEN.

## After the last group
- `python3 -m tools.board check`: curated tables OK. `python3 -m tools.board base`: 218 economies, 261 indicator rows.
- COMTRADE_API_KEY is not listed by `tools.harvester doctor`, so trade and leverage were not re-run. leverage.csv already exists from the earlier build (153 tiles with leverage data). Gap recorded.
- `board status`: 240 curated security rows, 93 tiles with any tie, power projection 0 rows.

## Implausible camps
No snapshot computed yet; nothing flagged. Expect the Americas to rest on NATO/MNNA/bases rows only (Rio Treaty not counted).

## Resume 04.12.2026 (AUTO, stage-resume; about 9 searches, 7 fetches)
Added:
- power_projection.csv: USA 1.0 (11 carriers, TWZ/USNI 10.2026; at least 128 overseas bases in 51 countries, CRS R48123, 2024). Marked ASSESSMENT. Other states belong to other groups and remain gaps.
- Religion: VEN, GUY, SUR = Christian (Pew 18.11.2026: 36 of 37 LAC countries Christian majority in 2020, only Uruguay not; the article names these three). Religion gaps now 23 tiles: ATG, BHS, BLZ, BOL, BRB, CRI, CUB, DMA, DOM, ECU, GRD, GTM, HND, HTI, JAM, KNA, LCA, NIC, PAN, PRY, SLV, TTO, VCT. The Pew country table is not readable through the tools; the article does not name them, so they are not inferred.
- MNNA: re-checked; only ARG, BRA, COL in the hemisphere (no Bahamas entry); no new rows.
Checked, not written:
- Dominican Republic: US temporary access to San Isidro AB and Las Americas airport (announced 26.11.2025 by Abinader with Hegseth; "temporary", expiry April 2026 per Reuters 01.12.2025). Expired or unverified as current; not written.
- Paraguay: SOFA signed 12.2025, lower house approved 10.03.2026; a legal framework, no verified presence; not written.
- CENTAM Guardian 26 (El Salvador, from 16.04.2026, US, SLV, GTM, HND, CRI, BLZ, DOM; DVIDS): seven-nation multinational, not bilateral or small group; not written.
- Venezuela, Russia: both Moscow Times pages returned by search (URL dated 08.2026) are in fact 2019 articles; not used. Bolivia: no Russia/China military presence found.
Rule questions unchanged (Rio Treaty). Re-ran after additions: see log.
