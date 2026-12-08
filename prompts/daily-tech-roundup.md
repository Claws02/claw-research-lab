# Prompt template: "What's new in tech" roundup, run by hand

Paste into a Claude Code session on this repo. It runs the same procedure as the weekday scheduled task ([daily-tech-roundup-runbook.md](daily-tech-roundup-runbook.md)), with Caleb as the check after step 4 and nothing published until he says so. Add "just build it" to skip that pause.

---

```markdown
Make today's "What's new in tech" roundup by hand.

Follow prompts/daily-tech-roundup-runbook.md steps 1–8, in order, with every gate. Read CLAUDE.md and videos/_kit/README.md first.

- After step 4 (edition text built), stop and send me the story list with lanes and the script.md table. Continue when I OK it, unless I said "just build it".
- Don't run step 9 (publish to main, videos/* or the booth) unless I say "publish". Instead, commit text + renders (git add -f) to the session branch and send me the 16:9 video and the shorts.
- If a gate fails past its round limit, use step 10's failure path.
- End with the step 11 summary.
```
