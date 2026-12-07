# Prompt template: Drone delivery industry (monthly)

Use: paste the block below into a Claude Code session on this repo. Adjust `{{…}}` or leave the defaults.
Runs: one `/last30days` default-depth run + primary-source verification, merged per CLAUDE.md into `briefs/YYYY-MM-DD_<slug>.md`.
Origin: split out of the 2026-12-07 drone roundup. One broad "drones" run pulled video-game and military noise, so each sub-area gets its own narrow run with named entities and explicit exclusions.

---

```text
Research the drone delivery industry, last {{30}} days.
Companies: Zipline, Wing, Amazon Prime Air, Manna, Flytrex, DroneUp, plus partners (Walmart, DoorDash, Uber Eats).
Priorities, in order:
1) Launches and new markets (city, date, partner, payload, hours)
2) Incidents and investigations (FAA/NTSB notices)
3) Funding, valuations, manufacturing investments
4) Community and local reaction
Verify against primary sources: company newsrooms (wing.com, flyzipline.com, aboutamazon.com), FAA incident notices.
Keep separate partnerships separate (e.g. Wing+Walmart vs Wing+DoorDash).
Exclude: military and counter-UAS topics.
Deliverable: Obsidian brief per CLAUDE.md with a dated developments table and content angles.
```
