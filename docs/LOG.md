# Work log: claw-research-lab

Newest first. One entry per piece of work, written in the same PR as the work:
what was done, how it was checked, and what's left. Plans live in [`STATUS.md`](STATUS.md).

## 2027-01-01 · Weekday roundup: Jan 1 edition

- **Did:** Built and published `videos/2027-01-01_tech-24h-roundup` (5 stories: Virginia cyber emergency, OpenAI and Anthropic privacy mistakes, California's under-16 feed law, Starcloud's orbital data centers, Grok 5 beta). Script is 463 words, video 5:20, 5 shorts on `videos/2027-01-01`. Added it to the booth. Step 9b had nothing to do: `vo-inbox` holds no takes.
- **Verified:** `check_edition.py all --verdict`: 312 pass, 4 warn (three shorts over 60 s, GitHub link 403 from the shell), 0 fail, with the full link check on. `placement` passes. First scheduled run in the "research" environment: the shell reaches news sites, the HN API and huggingface.co.
- **Videos page:** first publish was refused (page over 256 MiB). Re-encoded this edition's page copies (shorts 720 px wide, crf 27) and it fit.
- **Later that day:** another thread re-encoded older page videos and changed `add_to_page.py` to make small copies, so the page has room again.
- **Left:** Caleb's takes for Dec 31 and Jan 1. fcc.gov and leginfo.legislature.ca.gov refused the session, so those two stories are [press] only.

## 2026-12-31 · Weekday roundup: Dec 31 edition

- **Did:** Built and published `videos/2026-12-31_tech-24h-roundup` (5 stories: US crypto deadlines, Claude Desktop lawsuit, Snap settlement, Grok trained on Claude, Ladybird on Windows). Script is 462 words, video 5:12, 5 shorts on `videos/2026-12-31`. Added it to the booth and retired the four editions older than 7 days. Step 9b had nothing to do: `vo-inbox` holds no takes.
- **Verified:** `check_edition.py all --no-net --verdict`: 290 pass, 2 warn (shorts over 60 s), 0 fail. The shell can't reach news sites in this environment, so sources were opened with WebFetch (see the edition's `verification.md`).
- **Left:** Caleb's takes. The environment change in STATUS, so voiced cuts can download the speech model.

## 2026-12-28 · Components watch export writes data/watch.jsonl

- **Did:** `watch.py export` now writes the watch parts to the workstation's `data/watch.jsonl` (next to `--db data/parts.jsonl`) and leaves the hand-made rows in `parts.jsonl`, moving out any watch row it still finds there. Runbook step 9b and the scheduled prompt name the new file. Caleb chose this over raising the workstation's 100 KB limit on `parts.jsonl` (Dec 28).
- **Verified:** `watch.py selftest` pass (2 new checks). Export against the split workstation files changes nothing; export against the old single-file `parts.jsonl` produces byte-identical `parts.jsonl` and `watch.jsonl`.
- **Left:** Merge the electronics-workstation watch-file PR first, then this one, before the next weekly run.

## 2026-12-28 · Components watch catch-up (Dec 12 to Dec 28)

- **Did:** Ran the components watch by hand for the two weeks the scheduled task missed: 6 new parts and 3 late finds logged with dated prices where a seller page showed one (`components/runs/2026-12-28.json`), digest `briefs/2026-12-28_components-watch.md`, INDEX refreshed, run closed. Parts copied to the electronics-workstation Parts database.
- **Verified:** `watch.py add` merged 9 records with no FAIL; `watch.py check` pass (0 warn).
- **Left:** The scheduled task needs both repositories attached before it can push (STATUS, Known issues). The RSS/HN sweep didn't run (network blocks those hosts in this session); candidates came from CNX, All About Circuits and Hackster pages. A stray `claude/push-check-20261228` branch from a push test couldn't be deleted from this session.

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
