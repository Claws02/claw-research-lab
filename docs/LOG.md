# Work log: claw-research-lab

Newest first. One entry per piece of work, written in the same PR as the work:
what was done, how it was checked, and what's left. Plans live in [`STATUS.md`](STATUS.md).

## 2026-12-13 · Daily CLAW video: 15-minute booth read and voiced cuts

- **Did:** `check_edition.py text` now counts every caption line Caleb reads in the booth and fails over 550 words (~15 min); prints `booth read: N words`. Runbook: pick 4 stories, a booth budget rule in step 4, new step 9b that pulls finished takes from `vo-inbox`, builds the voiced cut with `vo.py`, pushes it to `videos/<date>` and retires the edition from the booth; two summary lines. Scheduled prompt doc: new name and 5:47 AM weekday time. `setup/cloud-setup.sh` installs faster-whisper, and step 9b installs it itself when it's missing, so the routine doesn't wait on the setup script being re-pasted.
- **Verified:** Text gate on the test edition `videos/2026-12-12_tech-48h-roundup-test` (branch `test/roundup-2026-12-12`): 445 words, 224 pass / 0 fail with `--no-net`. Dec 8 edition now fails the new check at 556 words, the weekend edition at 603, as expected. Run with a stand-in for `render.mjs info` because that session had no Chromium; layout, render and placement weren't run.
- **Left:** Caleb said yes to the routines (Dec 13); the main chat sets them up. Re-pasting the setup script is optional now. Step 9b hasn't run on real takes yet (none waiting on `vo-inbox`).

## 2026-12-12 · Adopt the CLAW repo standard

- **Did:** Added `docs/STATUS.md` (this repo's hand-off), `docs/LOG.md`, the session protocol in `CLAUDE.md` and the `.claude/hooks/docs-check.sh` Stop hook, which stops a session once if it changed files but not these two docs. Kept small on purpose: no files moved, no branches touched.
- **Verified:** The hook was run against a scratch repo: clean tree passes, a code change without docs is stopped with the message, the second stop is let through, work plus docs passes. Links in moved files were checked with grep.
- **Left:** None from this change.

## Before this log

Last change: Dec 8, 2026 (PR #1, ICM tune-up; Dec 8 roundup). `DEBRIEF.md` has the earlier notes.
