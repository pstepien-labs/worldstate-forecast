# BB baseline, group G1 (Europe and Central Asia), edition 06, 17.12.2026

Status: partial (AUTO mode, model claude-sonnet-5-5, about 12 searches and fetches; far below the 60-100 budget for 53 tiles). A rerun continues from the gaps.

## Records promoted (run BB-06-G1)
- OCCUPIES RUS to Abkhazia, South Ossetia (EEAS spokesperson statement 07.08.2026): A-001232, A-001233. OCCUPIES RUS to Crimea and to the occupied Donetsk/Luhansk/Zaporizhzhia/Kherson regions (UN press release GA/12776, 24.02.2026): A-001234, A-001235.
- FORCES_PRESENCE USA to GRC (NSA Souda Bay, node FAC:SOUDA_BAY, eucom.mil): N-000610, A-001236. USA to ROU (NSF Deveselu, US Navy): A-001237.
- power_projection (all ASSESSMENT, scale anchored on USA): GBR M-059398, FRA M-059399, TUR M-059400, RUS M-059401. TUR's two sources are a Turkish daily and a US think tank, not official.
- Re-filed with primary source (replace reference records): MEMBER_OF NATO for 30 G1 members (nato.int list, 17.12.2026); MEMBER_OF ACT:EU for 26 G1 members (europa.eu country profiles, 17.12.2026).
- `claim checked` for topics alliances (all 53 G1 tiles) and economic (the 26 EU members only).

## Rejected / anomalies
- No claim rejected. C-000211 (first RUS power_projection claim, bad second source) was filed but never decided by promote; C-000212 replaces it. Left as is (append-only).

## Gaps (searched 17.12.2026)
- Government heads of G1 tiles: not re-checked against primary sources.
- US bases: TUR (Incirlik, incirlik.af.mil HTTP 403), PRT (Lajes, host not found), NLD, BEL, BGR, HUN, LTU, ISL: no official page obtained.
- Northern Cyprus (Turkish forces): UN search returned only UNFICYP documents; no occupation claim filed. Transnistria, Armenia (CSTO status, Russian base): existing records not re-verified.
- EAEU membership: eaeunion.org returned 404; not re-checked. KFOR: nato.int shows 33 contributing nations (placemat Feb 2026); not filed (NATO is not a graph actor).
- Arms suppliers beyond SIPRI, currency pegs and payment systems, US/UK sanctions, JOINT_EXERCISE, religion and split attributes: not done.
- Georgia: reference dataset holds no membership records; not investigated.

## Implausible camps
Not run (`python3 -m tools.board status` not evaluated this stage). `graph check` and `board check`: OK.

## Resume run (17.12.2026, AUTO, claude-sonnet-5-5; 2 searches/fetches)
- EAEU membership re-filed with primary source (eaeunion.org, five member states) for ARM, BLR, KAZ, KGZ, RUS: A-001294 to A-001298. Gap "EAEU not re-checked" closed.
- GEO: `checked` (governance) C-000269; head of government not confirmed live (gov.ge feed stale); still no membership records.
- All other gaps above remain open (bases, governments, exercises, sanctions, religion, split). The stage stays partial: the remaining budget of the group is not spent, a further rerun continues from these gaps.
