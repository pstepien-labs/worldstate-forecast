# Harvest notes — edition 06 (window 03.12–17.12.2026)

Stage H, mode digest, run inside stage 00 on 17.12.2026. Own words only; no headlines or snippets. Methodology v2.0 (the World Board): the harvest is a source of **leads** for the moves sweep (stage MS) and the baseline completion (stage BB), never evidence on its own (methodology v2.0 §6). Between editions the daily graph refresh (stage G) has already worked leads tile by tile; the edition's sweep closes the window.

## Window and volume

- Window 03.12–17.12.2026 (15 days). One event log per day 03.12–17.12 (1,139–1,300 events a day); the harvester ran on every day of the window (no late start).
- 75,395 items (36,662 matched to a concept), 38 languages, 88 countries of publication, Western share 24%.
- Sources at 17.12.2026: 239 enabled — 221 ok, 2 retrying (`ecb_dfr` timeouts, `mid_ru` connection resets), 15 GDELT queries throttled (normal), 1 failing: `gdelt_events_dyads` (TLS protocol error since 04.12.2026; last success 04.12). Intermittent: `tasnim_en` (no items parsed, 16–17.12), `mofcom_en` (connection reset, 16.12). `rodong_en`, failing in edition 05, works again.
- The digest's G1–G4 files are the **v1.x thematic groups**; the v2.0 sweep groups G1–G5 are geographic (`world_board/countries.csv`). Stage MS queries the corpus per tile (`python3 -m tools.harvester search "<country>" --from 2026-12-03 --to 2026-12-17`).

## Flagged concepts (targeted searches where the concept touches a tile)

- ⚠<3 lang: Indonesia's vice-presidential vacancy (sweep G4; domestic, a move only if it changes alignment); India's Lok Sabha delimitation (G4; domestic, not a move); Strikes on the Crimean (Kerch) Bridge (G1; force used — needs a Ukrainian or Russian official source plus a third party); Winter severity and European energy demand (G1; not a move); Makkah Defence Alliance and Pakistani troops in Saudi Arabia (G2; only 5 items in the window — **treaty entry into force and presence remain open leads**, Saudi and Pakistani official sources must be reached by web search).
- ⚠W>80%: fuel prices and energy policy in Poland (G1; inside the US camp, §1 — low priority for the sweep).

## Silent required cells of the source universe

NATO official, SA official, JP official, EE official, BG official, VE state/loyal, GL independent/exile — seven cells. New since edition 05: **NATO official** (the configured source returned no items) and **VE state/loyal**. For the sweep: Saudi Arabia (G2), Japan (G4) and Venezuela (G5) need official or state sources reached by web search.

## Failing or lagging sources that matter

- **GDELT event dyads** (the methodology's lead source for the sweep, §6) failing since 04.12.2026: only the 03.12 dyads are in the window. Leads for G1–G5 come from feeds and tile searches only. Candidate for a stage H repair.
- IMF PortWatch daily chokepoint rows end on 13.12.2026 (Hormuz, Panama, Bab el-Mandeb).
- FRED Brent spot has a gap 09.12–11.12 (rows for 08.12 and 14.12); EIA Brent API rows to 15.12.
- ECB deposit-rate series retrying (last success 16.12); Bank of Russia key-rate page snapshot of 16.12 (before the 18.12 meeting).

## Primary-data values (from `indicators.md` and the dataset store)

- Strait of Hormuz, PortWatch daily total transits: 01.12: 1 · 02.12: 1 · 03.12: 6 · 04.12: 0 · 05.12: 2 · 06.12: 2 · 07.12: 8 · 08.12: 1 · 09.12: 12 · 10.12: 1 · 11.12: 1 · 12.12: 2 · 13.12: 1. Panama Canal daily total 01–13.12: 25–31 (13.12: 27).
- Brent spot (FRED DCOILBRENTEU): 99.52 USD/bbl (03.12), 101.36 (08.12), 84.28 (14.12), 83.33 (15.12.2026). WTI spot 77.73 (15.12).
- GIE AGSI+ storage fill, gas day 15.12.2026: EU 56.75%, DE 44.86%, PL 81.98% (EU 62.53% on 03.12).
- Fed funds target range 4.00–4.25% (16.12.2026). US 10-year yield 4.84% (15.12.2026; 5.08% on 03.12).
- ECB reference rate EUR/USD 1.0704 (16.12.2026). NBP table A: EUR/PLN 4.4677 (16.12), USD/PLN 4.1587 (17.12.2026). Bank of Russia: USD/RUB 83.3603, CNY/RUB 12.3735 (16.12.2026).
- OFAC SDN list: 24 rows added and 49 removed on 16.12.2026 (dataset diff; which programmes is not read here).

## Breadth and balance

- Unmatched share 51% overall; highest among the 20 largest publishing countries: Argentina 78%, Brazil 73%, Serbia 67%.
- Source balance by power: ⚠ under — US (0.20), China (0.06), EU (0.22), Japan (0.46), North Korea (0.16); ⚠ over — Russia (3.92), Qatar (5.28), UK (2.80), UAE (2.51), Türkiye (2.29). China's ratio fell from 0.09 to 0.06.
- Emerging terms that name a development (leads only): explosions at an explosives factory in Barič, Serbia (several Serbian spellings plus "explosives factory" and "eksplozije"; G1, domestic); a Macron–Burnham meeting and Burnham's long-term plan for Britain (G1, inside the US camp); Bolloré; a mosque incident in Milwaukee; Nipah virus; Kingdom Tower; a friendly-fire incident; Sarov (Russian nuclear centre); John Bolton. The Honduras and Guatemala surges reflect the Latin American feeds added on 08.12.2026 (framework 4.3.0) more than new events. None of these is a move on its face; the sweep decides.
