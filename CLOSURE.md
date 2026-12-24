# Project closed: 24.12.2026

**Worldstate Forecast is no longer continued.** The maintainer decided on 24.12.2026 to stop it. This repository and the
[project page](https://pstepien-labs.github.io/worldstate-forecast/) stay public as an archive.

## What this means

- **No new editions.** Edition 06 (state of the world as of 17.12.2026, published 18.12.2026) is the last one.
- **No more data collection.** The news harvester, the daily refresh of the world graph and the automatic publishing were
  switched off on 24.12.2026. Everything here describes the world as of that date at the latest, and it will go out of date.
- **No more scoring.** 105 questions were still open on 24.12.2026. Their forecasts stay frozen in `registry/`, but this
  project will not resolve or score them.
- **No support or new features.** Issues stay open only for legal, opt-out and takedown requests.

## Why

The experiment ran for three months, from 21.09.2026. The technical part worked: it ran largely unattended and kept its
forecasts frozen and scored in public. It did not find users who would justify continuing it.

## Final results

| | |
|---|---|
| Editions | 6 scored editions (01-06), plus a starting edition (00) |
| Questions resolved and scored | 94 |
| Brier score of the official forecast (lower is better) | 0.183, against 0.429 for "nothing changes" on the same forecasts |
| Against forecasting crowds, exact matches only | slightly worse: 0.153, against 0.136 for the crowd (25 pairs) |
| World graph | 197 of 197 countries present; mean coverage score 77 out of 100 (audit of 24.12.2026) |

How to read them:

- "Nothing changes" is a weak baseline here, because many questions were about things that did change. Beating it is not
  proof of skill.
- 25 pairs are too few to settle the comparison with crowds.
- Between 30% and 60% the forecasts were too low: those events happened more often than forecast.
- The roadmap was not completed. Phase 1 (coverage) was unfinished; phases 2 (data quality) and 3 (insights) had not
  started. Part of the graph is reference data that was never checked against primary sources, and the World Board camps
  were an experiment, not findings.

- Known defect, never repaired: in edition 06 the board shows the camp leaders (USA, China, Russia, Iran, Rwanda) as
  contested. That is a software error, not a finding. No country changed camp because of a move in that edition.

Details: `editions/2026-12-17_edition-06/01_scores.md` and `07_report.md`.

## Reuse

You are welcome to fork it. Code is under [MIT](LICENSE); methodology, prompts, registry, world graph and reports are
under [CC BY 4.0](LICENSE-CONTENT.md). `RUNBOOK.md` explains how to run your own series.
