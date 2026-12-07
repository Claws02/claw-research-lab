# Prompt template: "What's new in tech" daily roundup

Paste into a Claude Code session on this repo. Add "just build it" to skip the outline check.

---

```markdown
Make today's "What's new in tech" roundup.

- Window: last 24 hours. If it's the weekend, or there are fewer than 4 solid stories, widen to 48–72 h and say so on screen (Monday = "the weekend").
- 4–6 public, generic tech stories, about 60 s each; give a story more time if it needs it. No politics-first stories, and respect the employer line (no Re:Build, Dronecore, DoD drone programs, counter-UAS).
- Research: light rigor. News scan, one primary source per story where one exists, and an HN reaction line for the top 1–2 stories. Keep the [fact] / [press] / [community] labels. Save the brief to briefs/YYYY-MM-DD_tech-<window>-roundup.md.
- Build with videos/_kit (README there): copy the last edition folder, rewrite stories.js, check stills, then render the 1080p edition.
- Shorts: one per story via _kit/shorts.mjs. Each opens with a "Part N of M · What's New in Tech · <window>" intro card and a one-line hook. Don't make the full vertical unless I ask.
- Deliver: script.md (VO), publish.md (titles, chapters, sources), verification.md. Commit and push to the session branch, then send me the 16:9 video and the shorts.
```
