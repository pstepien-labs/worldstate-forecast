# Autopilot inbox

What the unattended cycle (`scripts/autopilot.sh`, framework 1.8) could not settle alone. Nothing here blocks the cycle except items under **Blockers**. Remove an item once it is dealt with.

- To approve a disputed resolution, append a row to `registry/resolutions.csv`: copy the latest row with `version` + 1, `user_approved` = `Y` and a note. Or correct the outcome in that row.
- To stop the autopilot: `scripts/autopilot.sh pause`. To restart it: `scripts/autopilot.sh resume`.

## Blockers
- 02.12.2026 edition-04 stage 04 B2: `tools/blindness_guard.py` (B2 branch, lines 119–122) blocks the patterns `04_forecasts_` and `04_rows_`, which also match B2's own `04_forecasts_B2.md`, `04_rows_B2.csv` and the `append-forecasts ... --run B2` command. The stage cannot finish as written (first B2 run; `tests/test_blindness_guard.py` has no case for it). The guard is protected (rules 3.13, 3.18): a fix plus a unit test needs your approval. Already written: `04_base_rates.csv`, a stage-start (re-run records `stage-resume 04 --arg B2`), commit d275301. Open method question for the re-run: the Q-0163/Q-0164 threshold ladder is non-monotonic under the mechanical B2 rule — smallest monotonic adjustment (methodology v1.1 §5) or "stop there" (B2 instructions)? Option if you prefer not to change the guard now: decide that B2 is skipped for edition 04 so stages 05–08 can run (B2 is a shadow run and never enters AGG/AGG_RT). Details: `editions/2026-11-30_edition-04/log.md`.

## Waiting for the user

## Decisions taken without the user
- 02.12.2026 edition 04 stage 04 B: a start recorded 01.12 22:06 had written no output; continued with `stage-resume`. The runner reported that when the permission layer refused some shell commands it ran script files from a git-ignored scratch folder (deleted afterwards). Later runners were told not to work around refusals; you may want to check the 04 B entry in `editions/2026-11-30_edition-04/log.md`.
- 22.11.2026 framework 2.0.0 / methodology v1.1 (P-0042), approved by the owner in one decision: stage W, model-driven questions, broader harvester. The autopilot was paused during the change and resumed after it. Rollback: `git log --oneline pre-v1.1..` and revert.
- 22.11.2026 user decisions on all edition 03 items and on Q-0079 (approved YES): recorded in `editions/2026-11-16_edition-03/log.md`. The repair of 22.11.2026 left the harvester outside launchd; it was restored the same evening and `infra/verify.sh` passed.
- 22.11.2026 owner decisions on the three repair items: `ypa_ye` replaces `saba_ye`; ypagency.net, kcna.kp and rodong.rep.kp are in `no_republish.txt`; `dw_turkce` fills TR:western; the over-coverage flag never blocks a missing required role (`prompts/H_harvest.md` 3a). Repair no longer stops the harvester (framework 2.0.1).
- 30.11.2026 edition 04 stage 02 G1: a start recorded at 21:05 had written no output; the stage was continued with `stage-resume` (rule 3.10) instead of a second start. Two gaps recorded in the same form in editions 02 and 03 were listed as standing gaps and given no further budget (third-party front assessment; Russian official reaction to a US base in Poland). Details: `editions/2026-11-30_edition-04/log.md`.
