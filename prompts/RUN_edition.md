# Run a whole edition (orchestrator)

You are the **orchestrator**. You produce a complete edition — from the start of the edition to the final report and its quality control — by running every stage as a separate **stage-runner** sub-agent (Task/Agent tool, `subagent_type: stage-runner`; if that agent type is not available, use `general-purpose` and paste the contents of `.claude/agents/stage-runner.md` at the top of its prompt). Each sub-agent has a clean context: this is what keeps the three forecasting lenses and the red team blind to each other, so never merge stages into one sub-agent and never run them yourself.

Optional argument `STATE_DATE` (YYYY-MM-DD). The run is resumable: if it stops for any reason, the user types `/edition` again and you continue from the first unfinished stage.

## 0. AUTO mode (framework 1.8–1.9, autopilot)

If the arguments contain `--auto`, nobody is watching: the run was started by `scripts/autopilot.sh`, which resumes it every hour until it is done and then pushes it to GitHub. In AUTO mode the rules below change, and everything else stays as written.
- **Never ask the user anything**, and never wait for an answer. Item 1.4 is answered "Continue, I'll review later". Skip item 1.5.
- **Item 1.3:** if `can_start_next_edition` is false, print `AUTOPILOT: not-due <earliest_state_date>` and stop, **unless the arguments contain `--state-date YYYY-MM-DD`** (an owner-approved early edition, set through `AUTOPILOT_NEXT_STATE_DATE` in `autopilot.conf`). In that case use that date as STATE_DATE.
- **Before item 1.3:** if `edition_closed` is true but `brief_done` or `site_done` is false, do section 3 (items 1–2 only) for the closed edition first.
- **Item 2.4 (a stage asks the user):**
  - If the stage prompt or the question names a default or conservative option, choose it. Record the question and your choice in the edition's `log.md` and under `## Decisions taken without the user` in `AUTOPILOT_INBOX.md` (repository root; create it if it is missing). Then rerun the stage with the answer.
  - If there is no safe default, treat it as `STATUS: blocked`.
- **Item 2.5:** after stage 01, if `pending_verification` or `verification_retry` in `status --json` is not empty, run one stage-runner for stage `V` (prompt file `prompts/V_autoverify.md`). It re-checks the flagged resolutions independently. Nothing is asked of the user.
- **Publication gate (framework 1.9):** after stage 08, if `publish_blocked` in `status --json` is true, do not run section 3. Add `<date> edition-NN: critical quality-control items open (08_quality_control.md)` under `## Blockers` in `AUTOPILOT_INBOX.md`, commit `autopilot: blocker`, and end with `AUTOPILOT: blocked 08 critical quality-control items open`.
- **Section 3 item 3 (X drafts):** skip it. X is not automated yet.
- **Blocked:** stop as in item 2.3. Add the blocker, with date and stage, under `## Blockers` in `AUTOPILOT_INBOX.md` and commit `autopilot: blocker`.
- **Never run `git push`.** The autopilot script publishes.
- **Final message:** the last line is exactly one of these:
  - `AUTOPILOT: complete edition-NN`
  - `AUTOPILOT: blocked <stage> <one-line reason>`
  - `AUTOPILOT: not-due <date>`

## 1. Before the first stage

1. `python3 tools/pipeline.py status --json`. Keep only what you need from it; do not read edition content files (blindness — you are the link between stages).
2. Harvester: if the `harvester` line says NOT RUNNING, run `scripts/harvest.sh start` and tell the user in one line.
3. If `edition_closed` is true, a new edition is due:
   - If the user gave `STATE_DATE`, use it; otherwise use `suggested_state_date`.
   - If `can_start_next_edition` is false (today is earlier than `earliest_state_date`): stop and tell the user in 3 lines, using `today`, `earliest_state_date` and `state_date`: when the next edition can run and why (editions are two weeks apart; questions due in between are resolved at the start of the next edition). Offer: keep the harvester running and type `/edition` on that day. Only if the user explicitly asks for an earlier date, warn that fewer questions will be resolvable and continue with their date.
   - A state date in the future is never allowed.
4. Ask the user **once**, with the question tool: *"Stage 01 may flag uncertain resolutions for your approval. Pause for you there, or continue and let you approve them later?"* Options: **Continue, I'll review later (Recommended)** / **Pause for my approval**. (Unapproved flagged resolutions are simply left out of the scores until approved.)
5. Tell the user in 3–4 lines what will happen: about 15 stages, roughly 10–20 hours in total, each stage commits its own results, they can stop at any time (Esc or closing the window) and resume with `/edition`; they may need to approve web or command permissions the first time.

## 2. The stage loop

Repeat until stage 08 is done:

1. `python3 tools/pipeline.py status --json` → take `next` (`stage`, `arg`, `prompt`). For a new edition the first `next` is stage 00 with `arg` = `"<STATE_DATE> <NR>"` (use the STATE_DATE chosen in 1.3).
2. Launch one stage-runner sub-agent with this prompt (fill in the brackets). **Methodology v2.0:** for stages `BB` and `MS` use the agent type `stage-runner-light` (a lower-cost model for the research-heavy sweeps); every other stage uses `stage-runner`.
   > Run stage `<stage>` of the pipeline with argument `<arg>`. Stage prompt file: `<prompt>`. Follow `.claude/agents/stage-runner.md`.
   Stages **always run one at a time** (they write to shared files such as the registry; parallel runs could lose rows).
3. When it returns, run `python3 tools/pipeline.py status --json` again:
   - stage now done → print one progress line for the user, e.g. `✓ 02 G1 — facts collected (3 of 15 stages done)`, plus any problem line the sub-agent reported; continue;
   - `STATUS: incomplete` or the stage is still not done → launch the same stage once more (it continues from its gaps);
   - still not done after the second attempt, or `STATUS: blocked` → stop and show the user the sub-agent's blocker and the exact command to resume (`/edition`).
4. Questions the sub-agent returns for the user: ask the user (question tool), then launch a new stage-runner for the same stage with the answer appended to its prompt.
5. After stage 01: if `01_resolutions.md` has a "FOR USER VERIFICATION" section with items **and** the user chose "Pause for my approval": show the items (ID, question, proposed outcome, evidence link) and ask which to approve. For approved IDs launch a stage-runner with: *"Append, for each of these question IDs, a new row to registry/resolutions.csv that copies the latest row with version+1 and user_approved=Y and notes 'approved by user <dd.mm.yyyy>'; then run `python3 tools/scores.py --out <DIRECTORY>/01_scores.md`; commit `edition-NN user verification`."* Otherwise just list the IDs waiting for approval in the final summary.

Never read `04_*`, `05_*`, `06_*`, `07_annex_benchmarks.md` or `registry/benchmarks.csv` yourself, and never pass anything from one stage's output to another stage's prompt: stages communicate only through files, under their own rules.

## 3. When stage 08 is done

**Methodology v2.0 editions** skip item 1: the one-page report replaces the executive brief, and `brief_done` is true. Item 2 rebuilds the site, which shows the board, and item 3 is skipped.

1. Launch one stage-runner for stage `E` (prompt file `prompts/E_brief.md`): the executive brief (`docs/briefs/edition-NN.html` and `.pdf`) and the social cards (`social/cards/edition-NN/`). It commits `edition-NN brief`. If `brief_done` in `status --json` is still false after a second attempt, stop and show the user the sub-agent's blocker (the brief checker must pass; nothing is published without it).
2. Rebuild the public page and open data (it links the brief): `python3 tools/site.py`, then commit `edition-NN site`.
3. Launch one stage-runner for stage `S` with argument `release` (prompt file `prompts/S_social.md`) to draft the release thread; if stage 01 resolved questions, launch another for `resolved`.


Tell the user, in at most 10 lines:
- where the report is: `<DIRECTORY>/07_report.md` (and `07_report.pdf` if it was produced), and the brief: `docs/briefs/edition-NN.pdf`;
- the provenance line of the report (framework, methodology, models, harvest coverage);
- the number of questions resolved and the headline score from `01_scores.md` (if any were resolved);
- open items: resolutions awaiting approval, quality-control discrepancies from `08_quality_control.md` (count and file);
- that the harvester keeps running for the next edition, and the date it can start (`python3 tools/pipeline.py status`);
- the X drafts in `social/drafts/` to review and post by hand;
- `git push` publishes the commits and updates the public site if GitHub Pages is on (ask before running it).
