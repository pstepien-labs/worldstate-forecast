# Harvest notes — edition 05 (window 16.11–03.12.2026)

Stage H, mode digest, run inside stage 00 on 03.12.2026. Own words only; no headlines or snippets. First edition under methodology v2.0 (the World Board): the harvest is a source of **leads** for the moves sweep (stage MS), never evidence on its own (methodology v2.0 §6).

## Window and volume

- Window 16.11–03.12.2026 (18 days; the first World Board sweep covers moves since 16.11.2026, methodology v2.0 §12 item 2). One event log per day 16.11–03.12; the harvester ran on every day (no late start).
- 92,240 items (45,903 matched to a concept), 54 languages, 128 countries of publication, Western share 25%.
- Sources at 03.12.2026: 233 enabled — 213 ok, 19 throttled (GDELT, normal), 1 failing (`rodong_en`, since 28.11). Intermittent: `tasnim_en` (no items parsed, three times on 03.12), `mofcom_en` (connection resets 02–03.12), `eia_brent` and `eia_us_crude_stocks` (timeouts 02.12).
- The digest's G1–G4 files are the **v1.x thematic groups**; the v2.0 sweep groups G1–G5 are geographic (`world_board/countries.csv`, `sweep_group`): G1 Europe and Central Asia (53 tiles), G2 Middle East, North Africa, Afghanistan and Pakistan (23), G3 Sub-Saharan Africa (48), G4 East and South Asia and the Pacific (37), G5 the Americas (35). Stage MS uses `python3 -m tools.harvester search "<country>"` per tile rather than the thematic digests.

## Flagged concepts (targeted searches if the concept touches a swing tile)

- ⚠W>80%: Poland rule of law; Poland fuel prices (also ⚠<3 lang); winter severity and European energy demand (also ⚠<3 lang). Inside-camp matters under v2.0 (§1: frictions inside one camp are not analysed) — low priority for the sweep.
- ⚠<3 lang: uranium and nuclear fuel (materials channel; leads for supply deals); India's Lok Sabha delimitation (domestic; not a move); Makkah Defence Alliance and Pakistani troops in Saudi Arabia (**security presence move candidate**, G2 — needs official Saudi or Pakistani sources).

## Silent required cells of the source universe

SA official, JP official, EE official, BG official, GL independent/exile — same five as edition 04. Relevant to the sweep: Saudi Arabia (G2) and Japan (G4) official sources must be reached by web search.

## Failing or lagging sources that matter for resolutions

- IMF PortWatch daily chokepoint rows end on 29.11 (Hormuz and Panama); the 30.11 row is not yet harvested.
- EIA Brent API ends on 24.11 (timeouts), but FRED DCOILBRENTEU is harvested to 01.12.
- FAO Food Price Index: last snapshot 20.11 (the November index is due after the state date).
- Eurostat euro-area HICP flash: November value harvested (snapshot 01.12.2026 11:00).

## Primary-data values (from `indicators.md`)

- Strait of Hormuz, PortWatch daily total transits: 16.11: 3 · 17.11: 1 · 18.11: 3 · 19.11: 3 · 20.11: 4 · 21.11: 4 · 22.11: 1 · 23.11: 1 · 24.11: 0 · 25.11: 1 · 26.11: 2 · 27.11: 3 · 28.11: 2 · 29.11: 3. Panama Canal total 29.11: 28.
- Brent spot (FRED DCOILBRENTEU): 99.13 USD/bbl (30.11.2026), 98.28 (01.12.2026). WTI spot 86.72 (01.12).
- Euro-area HICP flash, annual rate: November 2026 3.7% (October 4.0%), Eurostat PRC_HICP_FPD, release of 01.12.2026.
- GIE AGSI+ storage fill (gas day 01.12.2026): EU 63.93%, DE 50.90%, PL 89.67%.
- Fed funds target range 3.75–4.00% (02.12.2026); US 10-year yield 5.06% (01.12.2026).
- NBP table A: EUR/PLN 4.4320 (02.12.2026), USD/PLN 4.1002 (03.12.2026). Bank of Russia: USD/RUB 83.0415 (02.12.2026).

## Breadth and balance

- Unmatched share 50% overall; highest by country: Brazil 73%, Belarus 76%, South Korea 68% (of the 20 largest publishing countries).
- Source balance by power: ⚠ under — US (0.18), China (0.09), EU (0.23), Japan (0.37), North Korea (0.15); ⚠ over — Russia (4.06), Qatar (5.09), UK (2.85), Brazil (2.67), Türkiye (2.13). Unchanged in direction from edition 04.
- Emerging terms that name a development (stage W is retired under v2.0; listed for the sweep as leads only): a genocide ruling; Deutsche Bank; Sarkozy; encryption; Crimean (Kerch) bridge (Latin and Cyrillic); Duterte; a Kim Jong visit; Rohingya; tech outages; a strait swim. Most are not moves; the bridge strikes (force used, G1), the Kim visit (diplomacy, G4) and the Rohingya surge (G4) are sweep leads.
