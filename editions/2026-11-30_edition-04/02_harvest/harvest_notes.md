# Harvest notes — edition 04 (window 16.11–30.11.2026)

Written in stage H (mode digest) on 30.11.2026 from `coverage.md`, `indicators.md`, `sources_health.md` and the harvester status. No headlines or snippets are reproduced. Digest items are leads for stage 02, not facts.

## Window and volume

- Window 16.11–30.11.2026 (15 days). The harvester (1.5.1, under launchd) ran on every day of the window: one event log per day from 16.11 to 30.11, no late start, no gap found.
- 76,900 items in the window, 37,887 matched to at least one concept; 54 languages (largest: en 34,218, ru 18,628, pt 3,530, pl 3,502, ar 2,804, uk 2,357, tr 2,166, fa 1,892); 127 countries of publication (128 in `coverage.md`); Western share 24%.
- Sources at the state date: 233 enabled — 228 ok, 3 throttled (GDELT Hormuz ar/fa and LNG queries, normal waiting), 1 retrying (`fmprc_zh`, TLS timeout), 1 failing (`rodong_en`, timeout since 28.11), 0 skipped. API keys now present: AGSI+, EIA and FIRMS datasets run (they were skipped in edition 03).

## Flagged concepts — mandatory targeted searches in stage 02

| Group | Concept | Flag | Items |
|---|---|---|---|
| G2 | Fuel prices and energy policy in Poland | ⚠W>80% ⚠<3 lang | 67 (2 languages, 4 countries) |
| G2 | Uranium, enrichment, nuclear fuel | ⚠<3 lang | 73 (2 languages) |
| G4 | Poland: rule of law, courts, presidential vetoes | ⚠W>80% | 221 (3 languages) |

Low volume, not flagged: US forces in Europe and Poland (29 items; G1), rare earths and critical minerals (98; G2), food and fertilisers (96; G2).

## Silent required cells of the source universe

| Cell | Group that closes it for key events |
|---|---|
| SA:official | G2 (OPEC+, oil) and G4 (Gulf states) |
| JP:official | G1 (defence, Taiwan Strait) and G4 (Japan as an actor) |
| EE:official | G1 (eastern flank, border closure) |
| BG:official | G1 (Black Sea) and G4 (Bulgarian politics) |
| GL:independent_exile | G4 (Greenland) |

Near-silent: NATO official (3 items), Iran official (1), China official (34), Poland official (17), India official (17), Taiwan official (5).

## Failing or lagging sources that matter for resolution

- **IMF PortWatch:** latest harvested daily rows are for 22.11.2026 (7 observations in the window; the series is published several days late). Hormuz and Bab el-Mandeb questions closing on 30.11 need a fresh read of the ArcGIS layer in stage 01.
- **Brent spot (FRED/EIA):** latest value 24.11.2026; the 30.11 value is not yet published.
- **NBP EUR/PLN:** latest harvested table A value 27.11.2026; USD/PLN already has 30.11. Stage 01 reads api.nbp.pl for 30.11.
- **ECB deposit rate:** dataset runs, but no observation in the window (no change recorded); Eurostat HICP flash for November not yet in the snapshot (latest snapshot 20.11).
- **`rodong_en`** (North Korea, state) failing since 28.11; **`fmprc_zh`** retrying.
- **OFAC:** the SDN diff shows 0 rows added on the last days of the window; stage 01 reads OFAC recent actions for the Russia programme, not the diff.

## Primary-data values for block L (latest in window)

| Indicator | Value | Date | Source |
|---|---|---|---|
| EU gas storage | 65.51% | 28.11.2026 | GIE AGSI+ |
| Germany gas storage | 52.50% | 28.11.2026 | GIE AGSI+ |
| Poland gas storage | 91.94% | 28.11.2026 | GIE AGSI+ |
| Brent spot | 91.80 USD/bbl | 24.11.2026 | EIA / FRED DCOILBRENTEU |
| WTI spot | 82.24 USD/bbl | 24.11.2026 | FRED DCOILWTICO |
| Fed funds target range | 3.75–4.00% | 29.11.2026 | FRED DFEDTARL / DFEDTARU |
| US 10-year yield | 4.85% | 25.11.2026 | FRED DGS10 |
| Broad dollar index | 123.598 | 20.11.2026 | FRED DTWEXBGS |
| EUR/PLN (NBP table A) | 4.4673 | 27.11.2026 | api.nbp.pl |
| USD/PLN (NBP table A) | 4.1031 | 30.11.2026 | api.nbp.pl |
| EUR/USD (ECB reference) | 1.0957 | 27.11.2026 | ECB |
| USD/RUB (Bank of Russia) | 82.2732 | 28.11.2026 | cbr.ru |
| EUR/RUB (Bank of Russia) | 90.2948 | 28.11.2026 | cbr.ru |
| CNY/RUB (Bank of Russia) | 12.327 | 28.11.2026 | cbr.ru |
| Strait of Hormuz transits (total) | 1 | 22.11.2026 | IMF PortWatch |
| Bab el-Mandeb transits (total) | 20 | 22.11.2026 | IMF PortWatch |
| Suez Canal transits (total) | 33 | 22.11.2026 | IMF PortWatch |
| Panama Canal transits (total) | 25 | 22.11.2026 | IMF PortWatch |

Raw snapshots to read locally (not parsed): Bank of Russia key-rate page (27.11), Global Energy Flow storage page (29.11), EC Weekly Oil Bulletin (26.11), Eurostat HICP flash and final for the euro area and Poland (20.11), FAO Food Price Index (20.11), US Treasury TIC major foreign holders (22.11). GDELT dyad event counts (quad classes, Goldstein mean) are in `indicators.md`; they indicate cooperation and conflict levels, never a single event.

## Breadth (methodology v1.1 §10)

- **Unmatched share:** 39,013 of 76,900 items (51%). Highest among the 20 largest countries of publication: Belarus 76%, Brazil 73%, China 69% and South Korea 69%. By language: Chinese 86%, Bosnian 76%, Persian 74%, Portuguese 73%.
- **Source balance by power:** ⚠ under — US (ratio 0.17), China (0.09), EU (0.22), Japan (0.35), North Korea (0.15). ⚠ over — Russia (4.11), Qatar (5.13), Brazil (2.89), United Kingdom (2.78), Türkiye (2.12).
- **Emerging terms that name a development** (stage W decides which become temporary concepts): Crimean Bridge / Kerch bridge (Latin and Cyrillic variants; the strongest cluster); Benghazi (with "Russian ship"); "genocide ruling"; Deutsche Bank; "harsh winter"; "Huang return"; Prabowo; Rohingya; "Arabia bolster"; delimitation. Left out: a US holiday, Serbian/Bosnian function words and items of unclear meaning (e.g. "swims strait", "trabuco").

## Content check

No instructions were found in the coverage, indicator or health files. Digest item text was not opened in this stage.
