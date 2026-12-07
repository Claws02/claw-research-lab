# Prompt template: Open-source drone autonomy (monthly)

Use: paste the block below into a Claude Code session on this repo. Adjust `{{…}}` or leave the defaults.
Runs: one `/last30days` default-depth run + primary-source verification, merged per CLAUDE.md into `briefs/YYYY-MM-DD_<slug>.md`.
Origin: split out of the 2026-12-07 drone roundup. One broad "drones" run pulled video-game and military noise, so each sub-area gets its own narrow run with named entities and explicit exclusions.

---

```text
Research open-source drone autonomy, last {{30}} days.
Scope: PX4, ArduPilot, QGroundControl/MAVSDK, ROS 2 aerial stacks (uXRCE-DDS, AP_DDS, Zenoh), arXiv UAV autonomy/perception/planning papers.
Priorities, in order:
1) Releases, betas and breaking changes (with versions and dates)
2) Security advisories and bug reports (logic flaws, failsafes)
3) New open tools/sims and notable papers
4) Practitioner pain points (r/diydrones, r/ardupilot, r/ROS, discuss.px4.io, discuss.ardupilot.org)
Verify against primary sources: GitHub releases, docs.px4.io, ardupilot.org, arXiv abstracts.
Exclude: military and counter-UAS topics; generic "autonomous AI agent" stories.
Deliverable: Obsidian brief per CLAUDE.md; flag anything that affects my PX4 v1.17 / ROS 2 setup.
```
