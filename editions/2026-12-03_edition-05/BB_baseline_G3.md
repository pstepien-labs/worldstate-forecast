# BB baseline, group G3 (Sub-Saharan Africa, 47 tiles), edition 05, 03.12.2026

Status: partial. About 5 searches, no fetches (AUTO mode; budget far below one search per tile). A rerun continues from the gaps.

## Rows added (security_ties.csv, 11 rows)
- Bases RUS (Africa Corps counts as patron presence): MLI, BFA, NER, CAF (CRS IF12389, 08.04.2026; Al Jazeera 29.04.2026).
- Bases TUR: SOM (TURKSOM, mandate to 07.2028). Trainers TUR: SOM.
- Trainers FRA: CIV (about 80), GAB (shared training camp, about 350 personnel).
- Bases RWA: MOZ (Rwandan forces in Cabo Delgado). FLAG: Rwanda becomes a "player" only if this is its strongest tie; check in `board status`.
- MNNA USA: KEN (memorandum 24.06.2024).

## Facts checked, deliberately not written
- French forces left TCD (01.2025), SEN (17.07.2025) and the CIV base (02.2025): absence is not recorded; no rows.
- Mali, Burkina Faso, Niger: the AES mutual-defence charter is among them, none is a player; no treaty rows. Russian ties in these tiles are presence only (a Russia-Mali or Russia-Niger defence treaty was not verified).

## Gaps (searched 03.12.2026)
- Religion: all 47 empty (Pew table not readable with the tools; nothing from memory).
- Split flags: SDN and SOM keep their provisional flag (to be confirmed); no source fetched this run, countries.csv unchanged.
- Chinese, Turkish, Emirati, US presence in other tiles (e.g. UAE in SDN/SOM, US in KEN/NER, Turkey in NER/LBY-adjacent, Chinese in GNQ), AFRICOM trainers, exercises (Flintlock, African Lion): not searched.
- Russia in CAF/MLI: official bilateral agreements and Sudan naval base (Port Sudan) status not searched.
- Arms: SIPRI top-40 contains no G3 tile except those already stored; no non-SIPRI suppliers added (NGA, ETH, AGO, SDN etc. unsourced).
- Power projection: no G3 candidate.
- Ethiopia/Eritrea/Somaliland, DRC (M23/Rwanda) forces: not searched; DRC–Rwanda presence disputed, nothing written.

## Resume 03.12.2026 (AUTO, stage-resume): about 9 searches, 4 fetches
- Added: bases USA in KEN (Camp Simba / Manda Bay, af.mil 2026; DVIDS 06.02.2026). Religion MOZ = Christianity (Pew, about 61%).
- Not written, by rule: Russia-Sudan Port Sudan naval facility (agreement published, dates inconsistent, no confirmed construction or deployment; a text without a physical act is not a base). Turkey in Chad (Abeche drone base) and Niger/Mali (training in Turkiye, unverified contractor claims): single or unconfirmed sources. US trainers in NGA: remaining teams not specified; 403 on the AFRICOM report. Flintlock 2025 (CIV host; AGO, BEN, CPV, CMR, TCD, GAB, GHA, MRT, NGA, SEN, TGO per ADF): a 30+ nation multilateral, not a bilateral or small-group exercise; not written.
- Pew country table is an image and the dataset page returns no table: 46 religion values still empty. SDN/SOM split flags unconfirmed. Arms and power projection unchanged.

## Implausible camps
No snapshot computed yet; nothing flagged. `python3 -m tools.board check`: curated tables OK.
