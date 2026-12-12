# Prompt template: components watch, run by hand

Paste into a Claude Code session on this repo (environment `research`). It runs the same steps as the weekly scheduled task ([components-watch-runbook.md](components-watch-runbook.md)), but stops for your OK before anything goes to `main`.

---

```markdown
Run the components watch by hand.

Follow prompts/components-watch-runbook.md steps 1–8, in order, with every gate. Read CLAUDE.md first.

- After step 8 passes, send me the digest and stop. Run step 9 (close + push to main) and step 9b (Parts database in electronics-workstation) only when I say "publish".
- Optional focus for this run: {{e.g. "power and motor drivers only", or leave blank for everything}}.
- End with the step 10 summary.
```

To look up one part instead of the whole week: "Add <maker> <part> to the components log: runbook steps 4–8 for that part only."
