# Status: claw-research-lab

**Updated:** 2026-12-13 · **State:** Active
**One line:** Phone-first research workspace (Claude Code cloud sessions + last30days) and the daily tech roundup pipeline.

This is the hand-off. Read it first; update it in the same PR as the work (see `CLAUDE.md`, Session protocol). History goes in [`LOG.md`](LOG.md).

## In flight

- An electronics component tracker is being added in a separate PR.
- Daily CLAW video (this PR): 550-word booth cap in the text gate, runbook step 9b turns booth takes into voiced cuts, new 5:47 AM schedule in `prompts/daily-tech-roundup-scheduled-prompt.md`. Test script: `videos/2026-12-12_tech-48h-roundup-test` on `test/roundup-2026-12-12`.

## Next up (ranked)

1. Keep the weekday roundup running (gate: `check_edition.py`, `check_layout.mjs`, `render_all.sh`).

## Later / ideas

Nothing recorded.

## Waiting on Caleb

- Merging this PR before Monday's 5:47 AM run, so the run uses the word cap and step 9b. Optional: re-paste `setup/cloud-setup.sh` into the research environment so faster-whisper is there from the start.

## Known issues

- Not yet proven in the research environment: faster-whisper's model download (Hugging Face) and a full `vo.py build --render` from booth takes. The first run with takes will show it.

## Read more

- `CLAUDE.md` routes each kind of task to its steps. `DEBRIEF.md` stays where it is for now.
