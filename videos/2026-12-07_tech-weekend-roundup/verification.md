# Verification

## Checked directly
| Item | How |
|---|---|
| ARC Prize numbers (91.25%, 4 teams > 85%, $275k, 3,543 teams, open source, no internet, ARC-AGI-3 72.56%, ARC-AGI-4 Q1 2027) | arcprize.org results page + analysis post, fetched |
| YouTube: fully-AI tracks excluded from subscription payouts; opt-in voice detector; no effective date | blog.youtube post (Dec 4), fetched |
| HN engagement numbers (465 pts / 479 comments, 373, 632/426) | HN Algolia API, live |
| Layout | 16-still contact sheet; one fix (Story 2 stats fade-out) re-checked |
| Encode | `roundup_1080p.mp4`: 1920×1080, 30 fps, 384.83 s, 11,545 frames (= duration × 30). Frames checked at the 3 part joins. 6 shorts 59–67 s at 1080×1920; Part 1 intro and segment checked |

## Press or summary only (spot-check before filming)
- HIBP DoorDash entry numbers (273.9M, 56%): via search summary of the HIBP page and Reuters, not fetched directly
- WSJ OpenAI revenue figures and per-stock moves (sources differ on CoreWeave). Cerebras' ~34% revenue concentration
- Reuters NSA restriction report; NYT pause-request report (neither confirmed)
- 23/5 launch figures (33.1M shares EDGX, ~1.9B daily avg, "a third of S&P 500 never traded")
- Tidal ban from Dec 9

## Not verified
- OpenSSH commit contents: GitHub access is scoped to this repo, and cvsweb didn't return the log. On screen as "reported"
- DoorDash customer count vs the 274M figure (unreconciled, said on screen)
- Audio: silent render, VO not recorded
- Shorts length: 4 of 6 run past 60 s (59–67 s). Fine for YouTube Shorts if the current limit is 3 minutes (check before posting). For a strict 60 s platform, trim the story's last cue or set `introSec` to 3
