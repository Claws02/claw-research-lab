# Status: claw-research-lab

**Updated:** 2027-01-01 · **State:** Active
**One line:** Phone-first research workspace (Claude Code cloud sessions + last30days) and the daily tech roundup pipeline.

This is the hand-off. Read it first; update it in the same PR as the work (see `CLAUDE.md`, Session protocol). History goes in [`LOG.md`](LOG.md).

## In flight

- Weekday roundup: Jan 1 (463 words) and Dec 31 (462 words) editions are on main and in the booth, MP4s on `videos/<date>`. Waiting on Caleb's takes for the voiced cuts.
- Export to `data/watch.jsonl`: merged here (PR #6).
- Weekly components watch (`prompts/components-watch-runbook.md`): last logged run Dec 28 (catch-up for Dec 12 to Dec 28, 18 parts in `components/log.jsonl`). The scheduled task is paused: its runs on Dec 21 and Dec 28 couldn't push because the task has no repositories attached (see Known issues).

## Next up (ranked)

1. Keep the weekday roundup running (gate: `check_edition.py`, `check_layout.mjs`, `render_all.sh`).
2. Weekly components watch: next run covers Dec 28 onward once the scheduled task can push.

## Later / ideas

Nothing recorded.

## Waiting on Caleb

- Say whether the Dec 8 test roundup (about 14 MB) can come off the CLAW videos page, so Monday's fits.
- Record the Jan 1 and Dec 31 scripts in the booth (about 15 minutes each).
- Merge the electronics-workstation watch-file PR, if it's still open.
- Weekly components watch: add Claws02/claw-research-lab and Claws02/electronics-workstation to the scheduled task's repositories, then turn it back on. Optional: re-paste `setup/cloud-setup.sh` into the research environment so faster-whisper is there from the start.

## Known issues

- The CLAW videos page is almost full: one version holds 256 MiB, and the Jan 1 roundup only fit after its page copies were re-encoded smaller (7.4 MB, was 13.9). The full-quality MP4s are on `videos/2027-01-01`. Another roundup won't fit until something older comes off or gets re-encoded.
- Components watch scheduled runs: the git proxy refuses pushes because neither repository is in the run's authorized repository set, and `add_repo` isn't available inside a scheduled run, so the prompt's "attach with add_repo" step can't fix it. The repositories have to be set on the scheduled task itself.
- The components watch's feed sweep (`watch.py sweep`) fails in sessions whose network blocks the feed hosts; WebFetch still reaches the index pages.
- Weekday roundup now runs in the "research" environment (confirmed Jan 1): the shell reaches news sites, so the full link check runs. github.com issue pages still answer 403 to the shell; open those with WebFetch.
- Not yet proven: a full `vo.py build --render` from booth takes. huggingface.co answers from the research environment, but the faster-whisper model download hasn't been tried, and the package isn't preinstalled (step 9b installs it). The first run with takes will show it.

## Read more

- `CLAUDE.md` routes each kind of task to its steps. `DEBRIEF.md` stays where it is for now.
