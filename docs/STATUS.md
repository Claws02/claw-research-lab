# Status: claw-research-lab

**Updated:** 2026-12-31 · **State:** Active
**One line:** Phone-first research workspace (Claude Code cloud sessions + last30days) and the daily tech roundup pipeline.

This is the hand-off. Read it first; update it in the same PR as the work (see `CLAUDE.md`, Session protocol). History goes in [`LOG.md`](LOG.md).

## In flight

- Weekday roundup: Dec 31 edition is on main and in the booth (462 words), MP4s on `videos/2026-12-31`. Waiting on Caleb's takes for the voiced cut.
- Export to `data/watch.jsonl`: merged here (PR #6).
- Weekly components watch (`prompts/components-watch-runbook.md`): last logged run Dec 28 (catch-up for Dec 12 to Dec 28, 18 parts in `components/log.jsonl`). The scheduled task is paused: its runs on Dec 21 and Dec 28 couldn't push because the task has no repositories attached (see Known issues).

## Next up (ranked)

1. Keep the weekday roundup running (gate: `check_edition.py`, `check_layout.mjs`, `render_all.sh`).
2. Weekly components watch: next run covers Dec 28 onward once the scheduled task can push.

## Later / ideas

Nothing recorded.

## Waiting on Caleb

- Record the Dec 31 script in the booth (about 15 minutes).
- Weekday roundup: set the project's environment to "research" (Project settings, Environment). The current one blocks news sites and Hugging Face from the shell, so voiced cuts can't be built there.
- Merge the electronics-workstation watch-file PR, if it's still open.
- Weekly components watch: add Claws02/claw-research-lab and Claws02/electronics-workstation to the scheduled task's repositories, then turn it back on. Optional: re-paste `setup/cloud-setup.sh` into the research environment so faster-whisper is there from the start.

## Known issues

- Components watch scheduled runs: the git proxy refuses pushes because neither repository is in the run's authorized repository set, and `add_repo` isn't available inside a scheduled run, so the prompt's "attach with add_repo" step can't fix it. The repositories have to be set on the scheduled task itself.
- The components watch's feed sweep (`watch.py sweep`) fails in sessions whose network blocks the feed hosts; WebFetch still reaches the index pages.
- Weekday roundup runs in the project's Default environment: news sites, the HN API and Hugging Face are blocked from the shell. Research and link checks go through WebFetch and `check_edition.py` runs with `--no-net`.
- Not yet proven in the research environment: faster-whisper's model download (Hugging Face) and a full `vo.py build --render` from booth takes. The first run with takes will show it.

## Read more

- `CLAUDE.md` routes each kind of task to its steps. `DEBRIEF.md` stays where it is for now.
