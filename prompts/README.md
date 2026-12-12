# Prompt templates

Paste a template into a Claude Code session on this repo. Each one follows the CLAUDE.md research workflow (community lane + primary-source lane → `briefs/`).

| Template | Use for |
|---|---|
| [research-drone-regulation.md](research-drone-regulation.md) | FAA / FCC / local drone rules, monthly |
| [research-drone-delivery.md](research-drone-delivery.md) | Delivery companies, launches, incidents, funding |
| [research-drone-autonomy.md](research-drone-autonomy.md) | PX4, ArduPilot, ROS 2 aerial, arXiv |
| [research-drone-hardware.md](research-drone-hardware.md) | Product launches, leaks, FPV gear, DJI alternatives |
| [video-episode.md](video-episode.md) | Turn any brief into an explainer video package |
| [components-watch-runbook.md](components-watch-runbook.md) | Weekly new-components digest: runbook the scheduled task follows, with `components/_kit/watch.py` gates |
| [components-watch.md](components-watch.md) | Same, by hand: stops for your OK before publishing |
| [daily-tech-roundup-runbook.md](daily-tech-roundup-runbook.md) | Step-by-step runbook the weekday scheduled task follows, with `check_edition.py` gates |
| [daily-tech-roundup.md](daily-tech-roundup.md) | Run the same runbook by hand: pauses for your OK after the edition text, publishes only on "publish" |

Prompt pattern that worked (from the 2026-12-07 roundup): one sub-area per run, named entities, ranked priorities, explicit exclusions, a named deliverable.
