# State block (L) — edition 05, state as of 03.12.2026 (methodology v2.0, World Board)

One line per camp and dimension: share and number of tiles. Source: `world_board/board_latest.json` (snapshot of edition 05, computed 04.12.2026 with `python3 -m tools.board build --edition 05`). Security share = share of world military weight. Economic share = leverage reach (share of world GDP whose top leverage holder is in the camp). This is the first snapshot, so there is no change column. NONE = no patron or no data.

```
security | USA | share=74.3% | tiles=70 |
security | CHN | share=9.9% | tiles=4 |
security | RUS | share=5.5% | tiles=13 |
security | IRN | share=0.9% | tiles=4 |
security | RWA | share=0.03% | tiles=2 |
security | NONE | share=9.4% | tiles=103 |
economic | CHN | share=35.2% | tiles=62 |
economic | USA | share=31.2% | tiles=22 |
economic | EU | share=25.8% | tiles=60 |
economic | IND | share=3.4% | tiles=5 |
economic | RUS | share=2.9% | tiles=7 |
economic | ETH | share=0.1% | tiles=2 |
economic | NONE | share=1.3% | tiles=38 |
shifts=0 | moves_window=14 | swing_tiles=136 (49 with data) | firmness_security=18/71/2/105 (3/2/1/0) | firmness_economic=70/44/21/61 (3/2/1/0) |
active_board_questions=8 | resolved_total=88 (v1.x) | Brier_AGG_RT=0.177 | BSS_vs_SQ=0.538 |
framework=3.0.0 | methodology=v2.0 | edition_commit=d9e91eb
```
