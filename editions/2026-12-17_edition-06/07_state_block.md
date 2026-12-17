# State block (L) — edition 06, state as of 17.12.2026 (methodology v2.0, World Board)

One line per camp and dimension: share and number of tiles. Source: `world_board/board_latest.json` (snapshot of edition 06, computed 17.12.2026 with `python3 -m tools.board build --edition 06`). Security share = share of world military weight. Economic share = GDP reach of the alignment camp (share of world GDP of the camp's tiles). Leverage share = GDP reach of the tiles where the holder has the biggest goods-trade leverage (exposure, not alignment; four main holders and NONE). Change columns: security against edition 05 (comparable; the share change is a method correction, see 07_report.md §2); economic and leverage not comparable with edition 05 (different rules). NONE = no patron or no data.

```
security | USA | share=64.9% | tiles=70 | change_tiles=0 |
security | CHN | share=16.4% | tiles=4 | change_tiles=0 |
security | RUS | share=8.4% | tiles=13 | change_tiles=0 |
security | IRN | share=0.9% | tiles=4 | change_tiles=0 |
security | RWA | share=0.03% | tiles=2 | change_tiles=0 |
security | NONE | share=9.4% | tiles=103 | change_tiles=0 |
economic | EU | share=18.6% | tiles=42 |
economic | USA | share=30.0% | tiles=3 |
economic | RUS | share=2.6% | tiles=5 |
economic | ZAF | share=0.4% | tiles=4 |
economic | NONE | share=48.5% | tiles=142 |
leverage | CHN | share=28.2% | tiles=37 |
leverage | EU | share=32.5% | tiles=29 |
leverage | USA | share=6.7% | tiles=25 |
leverage | RUS | share=5.3% | tiles=10 |
leverage | NONE | share=3.4% | tiles=38 |
shifts=0 | firmness_changes=17 (structural or tool, none by a move) | moves_window=9 (14 recorded) | swing_tiles=165 | firmness_security=14/59/2/121 (3/2/1/0) | firmness_economic=34/20/0/142 (3/2/1/0) |
active_board_questions=13 | active_v1x_questions=92 | resolved_total=94 (v1.x) | Brier_AGG_RT=0.183 | BSS_vs_SQ=0.573 |
framework=4.3.0 | methodology=v2.0 | edition_commit=4557f26
```
