# BB baseline, group G3 (Sub-Saharan Africa, 48 tiles), edition 06, 17.12.2026

Status: partial (AUTO mode, claude-sonnet-5-5; about 25 searches and fetches, below the 60-100 budget). Run BB-06-G3: 75 claims filed and promoted, 3 refused at filing (structure) and re-filed, 0 rejected at promote. Graph check and board check OK.

## Records promoted
- AES (INS:AES, defence_treaty): MEMBER_OF for MLI, BFA, NER (Liptako-Gourma Charter 16.09.2023; Al Jazeera + France 24, two sides). A-001346..48. The first filing with Al Jazeera + Africanews was rejected (same side).
- FORCES_PRESENCE: USA in KEN (Camp Simba, africom.mil); RUS (Africa Corps) in NER, MLI, BFA (Al Jazeera + France 24 / RFE/RL); RWA in MOZ and UGA in COD (Al Jazeera + Security Council Report).
- Sudan: ACT:RSF, TER:DARFUR, RSF CONTROLS Darfur (Crisis Group + Al Jazeera). Mali: TER:KIDAL, FLA CONTROLS Kidal (partial, from 25.04.2026; December status not re-checked).
- ETH-ERI ARMED_CONFLICT (clashes, from 07.10.2026; direction disputed). TER:SOMALILAND and ACT:GOV_SOMALILAND (Israel only recognising state; no relation type for recognition).
- DRC: ACT:M23, PROXY_SUPPORT RWA to M23 (US Treasury; Rwanda rejects), SANCTIONS USA to RWA (financial) and to M23 (individuals).
- SANCTIONS USA (OFAC active programs, individuals scope) to CAF, COD, MLI, SOM, SSD, SDN.
- CURRENCY_ANCHOR: FRA to 15 CFA and Comorian franc states; ZAF to LSO, NAM, SWZ (Common Monetary Area).
- Governments corrected (Wikidata reference was wrong or outdated; old record ended): GHA (Mahama), ZMB (Hichilema), MWI (Mutharika), SDN (Burhan/Idris), GNB (N'Tam, military transition), MUS (Ramgoolam). NAM confirmed (Ngurare PM, Nandi-Ndaitwah president).
- `checked` set for: MLI, BFA, NER, SDN, RWA, COD, ETH, ERI, SOM, GHA, MWI, ZMB, GNB, MUS, MOZ, KEN (security) and the currency-zone tiles (economic only).

## Gaps
- Not done for any tile: arms beyond SIPRI, religion and split attributes, power projection (none expected for G3), ECOWAS/SADC/EAC/AGOA primary re-checks, JOINT_EXERCISE records, other foreign bases (Turkey in Somalia exists from earlier data; Japan, Italy etc. not in G3 scope), Chinese and Gulf (UAE-RSF, UAE-Chad) support (no two-sided source found), Wagner/Africa Corps in CAR and Madagascar (sources all Western: Crisis Group, RFE/RL, France 24; not filed), ECOWAS exit of MLI/BFA/NER (graph holds no ECOWAS membership for them; exit date not filed), Ethiopia-Tigray conflict and Sudan/South Sudan details.
- Governments not verified (reference data only): all other G3 tiles. Suspicious: SWZ (name in Wikidata record looks wrong), GAB (PM post may no longer exist), UGA, CMR, TZA after elections. Mali: Goita as head of state and defence minister (since 04.05.2026) is not reflected; the GOVERNS record names PM Maiga.
- US MNNA list not re-fetched (ecfr.gov redirected); KEN record is from an earlier source.
- Pending claim C-000394 (ARMED_CONFLICT RSF to SDN) was filed without --run by mistake and is still pending; it will be decided by the next general promote. Other pending claims (C-000026 etc.) belong to earlier runs.

## Implausible camps
`python3 -m tools.board status` not evaluated for G3 tiles (no output matched). No hand edits.
