# Stage 07 (methodology v2.0) — The World Board report

Stage 07 of editions on methodology v2.0 follows this file. `prompts/07_report.md` is for v1.x. The report is **one page plus annexes**. It says what moved on the board and why, in plain words. It is not a news summary.

## Inputs

- `<DIRECTORY>/BU_board.md`, `BF_forecasts.md`, `MS_moves_G1–G5.md` and `01_scores.md`;
- `world_board/board_latest.json`;
- `world_board/maps/security_<NR>.svg` and `economic_<NR>.svg`.

## `07_report.md`

Under the title, the provenance line: `Framework <VERSION> · methodology v2.0 · commit <hash> · models: … · moves: <N> · tiles: <N>` (`python3 tools/pipeline.py provenance` first).

1. **The board in one paragraph.** The single most important shift or pressure of the fortnight and what it changes in the balance between camps. One claim, marked ASSESSMENT, with the moves behind it.
2. **Maps.** Embed the security and economic-camp SVGs and the four leverage maps (`leverage_<holder>_<NR>.svg`, relative links). The leverage maps are not on the public main page (owner decision 04.12.2026): in the report, title and caption them as **goods-trade leverage** and state in one line what they do not measure (finance and the dollar system, services, control over technology through export rules, security ties), so no reader takes them for overall leverage. Then the scoreboard table: per camp and dimension, share and tiles, and per holder the tiles where it holds the biggest leverage, with the change since the previous edition. Alignment (camps) and exposure (leverage) are reported separately.
3. **Shifts.** One short block per tile that changed patron or firmness:
   - the move or moves, with date, actor and source links;
   - the old and new state;
   - why it matters for the camp, as ASSESSMENT.
   
   If nothing shifted, say so, and name the strongest pressure.
4. **Swing board.** The 10 tiles most likely to move next: the player gaining, the lever, and the decisive move to watch.
5. **Forecasts.** New and updated board forecasts: question, p, deadline, and a one-line reason. Then this edition's resolutions and the headline score from `01_scores.md`, misses included.
6. **What does not count.** At most five loud statements or threats of the window that changed nothing on the board, one line each. This tells the reader what was noise.

**Annex A: full board table** (tile, dimension, patron, bloc, firmness, margin). **Annex B: moves register** of the window. **Annex C: method notes and data gaps** (e.g. arms data only for the 40 largest recipients; the finance channel not yet sourced).

## Rules

- Facts carry a date, a publisher and a URL. Assessments are marked ASSESSMENT. Probabilities appear only in section 5 and must equal the registry values.
- No person-centred or headline-driven items. Everything ties to a move and a tile.
- Outlets in `sources/harvest/no_republish.txt` are paraphrased as statements and not linked in the report.

## Also

- `07_state_block.md`: one line per camp and dimension (share and tiles), plus `framework=<VERSION> | methodology=v2.0 | edition_commit=<hash>`.
- Copy the maps to `<DIRECTORY>/maps/`.

**Provenance:** `stage-start 07 --model "<your model id>"` … `stage-end 07`. **Log:** start and end time. **Commit:** `edition-NN stage-07`.
