# Prompt template: US drone regulation (monthly)

Use: paste the block below into a Claude Code session on this repo. Adjust `{{…}}` or leave the defaults.
Runs: one `/last30days` default-depth run + primary-source verification, merged per CLAUDE.md into `briefs/YYYY-MM-DD_<slug>.md`.
Origin: split out of the 2026-12-07 drone roundup. One broad "drones" run pulled video-game and military noise, so each sub-area gets its own narrow run with named entities and explicit exclusions.

---

```text
Research US drone regulation, last {{30}} days.
Priorities, in order:
1) FAA Part 108 BVLOS rule status (OIRA review, Federal Register, effective date)
2) FCC Covered List: conditional approvals, exemptions, DA 26-758 and other pending actions, DJI/Autel litigation
3) FAA waivers/exemptions, Remote ID enforcement, critical-infrastructure flight restrictions
4) State and local pushback on drone delivery (e.g. Westborough, MA)
Verify against primary sources: federalregister.gov, reginfo.gov (RIN 2120-AL82), fcc.gov / docs.fcc.gov, faa.gov.
Exclude: military and counter-UAS topics.
Deliverable: Obsidian brief per CLAUDE.md, with a "what changed since the last brief" section and content angles.
Compare against the most recent regulation brief in briefs/ if one exists.
```
