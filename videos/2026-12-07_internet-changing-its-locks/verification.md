# Verification: what was checked vs not

## Checked directly (this session, 2026-12-07)
| Item | How |
|---|---|
| Demos 1–3 run, exit 0 | Ran with `cryptography` 50.0.1. Output saved in `demos/out/` |
| ML-KEM-768 sizes 1184/1088 B; ML-DSA-44 1312/2420 B; ML-DSA-65 1952/3309 B | Measured by the demos; consistent with FIPS 203/204 parameter sets |
| Hybrid demo: both parties derive identical secrets | `assert` in demo 2 |
| CISA/ONCD/NSA joint statement wording ("not an immediate and widespread threat", "disclosed discoveries") | Primary page read in full |
| 9-company joint statement: signatories, no flaw named | Primary page read in full |
| Chrome P-256 CA-key distrust from 2027-03-15; MTC plans | Primary Google blog post read |
| Mozilla: P-384 preference, 52% PQ handshakes, no public PQ CAs | Primary Mozilla post read |
| Visual layout: no label/caption collisions | 24-still contact sheet + re-check of 7 fixed stills |
| Final encode | Frames pulled from the final MP4 with `ffmpeg -ss`, including a mid-crossfade frame (see bottom) |

## Checked only through press or secondary sources (spot-check before filming)
- NSA advisory content and its action list (nsa.gov and media.defense.gov returned 403 to automated fetches): AFCEA, CyberScoop
- Dec 5 OpenAI + Anthropic confirmation, "H1 2027" migration, "unrelated to lattice papers": BleepingComputer, Engadget, Help Net Security. No first-party page found
- Reuters: NSA weighing curbs on AI crypto research; labs reportedly paused that work
- EO 14412 dates (2030 key establishment / 2031 signatures): AFCEA; CyberScoop phrases it differently
- Anthropic lattice papers being impractical ("galactic"): Trail of Bits, Cloudflare (expert secondary)
- Chrome/Firefox default-on hybrid since v131/v132: secondary sources
- "Some old middleboxes choked on bigger hellos during early rollouts" (Section 6): from general knowledge of the 2023–24 Kyber rollout. **Verify before you say it on camera** (Google's 2024 Kyber post or tldr.fail)

## Not verified / not tested here
- **Audio:** the render is silent with captions. Your VO isn't recorded. There's no music
- **Lab 4** (`openssl s_client -groups X25519MLKEM768`): container has OpenSSL 3.0 and routes HTTPS through an agent proxy. UNTESTED
- Browser DevTools showing X25519MLKEM768: not captured
- NIST FIPS 203/204 URLs in publish.md: standard locations, not fetched this session
- Which algorithm the AI labs weakened: **unknown to everyone outside the labs and government**. The episode says so

## Encode check (done)
- `renders/locks_1080p.mp4`: H.264 1920×1080, 30 fps, 443.13 s, **13,294 frames** (= 443.13 × 30, no dropped frames across the 4 render parts). Silent AAC track for player compatibility. 16.5 MB
- `renders/locks_short_vertical.mp4`: H.264 1080×1920, 30 fps, 46.0 s. 1.6 MB
- Frames pulled with `ffmpeg -ss` at 63.47 s (mid-crossfade), 110.97 / 111.03 / 222.03 / 333.03 s (part joins), 215 s and 440 s, plus 1 / 22 / 36 s of the short. All rendered correctly
- Known cosmetic: during each 0.35 s crossfade, both section questions overlap briefly. In the short, the side crop removes the HUD wordmark
- Render cost: ~4.5 min wall for the full episode on 4 vCPU (4 parallel Playwright workers)
- Not checked: playback on a phone, YouTube's re-encode
