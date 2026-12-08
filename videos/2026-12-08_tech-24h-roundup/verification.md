# Verification

## Checked directly
| Item | How |
|---|---|
| Linux TCP port hijack (CVE-2026-143532, 4.11 → 7.4-rc3, fixed versions, CVSS 7.8, "update the kernel") | oss-security advisory, fetched |
| Linux IPv6 conntrack bypass (CVE-2026-139281, 2.6.15 → 7.3.x, fixed versions, ANSSI credit, fragment-drop workaround) | Orca Security writeup, fetched |
| Cohere Transcribe 2 (2B + 450M Nano, Apache 2.0, HF weights, 14 languages, 4.39% WER claim) | Cohere blog, fetched. WER is vendor-reported and labeled that way on screen |
| Zoom writeup content (7.2.5 on macOS/Windows/Android, Zoom's "Informative" closure, SVC caveat) | Researcher's own post, fetched. A researcher primary, not independent |
| HN engagement (Linux 667, Allstate 289, Zoom 258, Cohere 387, Tesla 363/591) | HN Algolia API, live Dec 8 |
| Encode | `roundup_1080p.mp4`: 1920×1080, 30 fps, 366.83 s, 11,005 frames (= duration × 30). Frames checked at the 3 part joins. 6 shorts, 55–65 s, 1080×1920; Part 1 intro and Part 5 segment checked |
| Layout | 9-still contact sheet. Two copy fixes: Zoom platforms (Linux removed), and "patched this weekend" → "have shipped" |

## Press only (spot-check before filming)
- Tesla–SpaceX: the filing's wording, the −10% / ~$168B and SpaceX −2–3% (CNBC, CBS, WaPo)
- Allstate: Wilson quotes (TechCrunch says it verified the video), timeline, no 8-K
- NYT v SpaceXSI: "millions of articles," "billions" sought, quote (Investing.com, TNW); complaint not read

## Not verified
- The Zoom bug itself (no independent reproduction; Zoom disputes it), shown as the researcher's claim
- HN commenter's "ports < 1024 not affected" test (not used on screen)
- Audio: silent render, VO not recorded yet (edition is in the booth)
- Shorts length: Parts 1–3 run 61–65 s. Fine where Shorts allow up to 3 min; for a strict 60 s platform, set `introSec` to 3 or trim the last cue
