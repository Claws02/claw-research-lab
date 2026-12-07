# Prompt template: Consumer and enterprise drone hardware (monthly)

Use: paste the block below into a Claude Code session on this repo. Adjust `{{…}}` or leave the defaults.
Runs: one `/last30days` default-depth run + primary-source verification, merged per CLAUDE.md into `briefs/YYYY-MM-DD_<slug>.md`.
Origin: split out of the 2026-12-07 drone roundup. One broad "drones" run pulled video-game and military noise, so each sub-area gets its own narrow run with named entities and explicit exclusions.

---

```text
Research consumer and enterprise drone hardware launches, last {{30}} days.
Brands: DJI, Skydio, Autel, Parrot, Ring (Amazon), plus FPV video systems (DJI O4, Walksnail, HDZero, Caddx) and flight controllers.
Priorities, in order:
1) Announced or shipping products (specs, price, US availability, FCC authorization status)
2) Credible leaks (label as unconfirmed)
3) End-of-service and firmware changes affecting owners
4) US-made / Blue UAS / NDAA-compliant alternatives and how operators rate them
Verify against primary sources: manufacturer announcements, FCC equipment authorization records, Blue UAS list.
Exclude: video games and sims (GTA, RDR2, BeamNG FPV mods), military and counter-UAS topics.
Deliverable: Obsidian brief per CLAUDE.md with a product table (status, price, US availability).
```
