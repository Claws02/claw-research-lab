# Shot list

Rung: 1 = live demo · 2 = built animation · 3 = annotated real footage/screenshot · 4 = talking head + text.
All rung-2 visuals are one HTML timeline (`animations/`), rendered headlessly to `renders/locks_1080p.mp4`.

| # | Section | Visual | Rung | Source / file | Status |
|---|---|---|---|---|---|
| 0 | Cold open | Date + actor chips, lock → cracked lock, title card | 2 | `episode.js` §cold | Built, rendered |
| 1 | Why public-key crypto | Paint-mixing Diffie-Hellman | 2 | §why | Built, rendered |
| 2 | What happened | Two-lane timeline (future vs current locks) | 2 | §what; dates from brief | Built, rendered |
| 2b | (optional insert) | Screenshot of the CISA joint statement headline + Chrome blog date line | 3 | cisa.gov statement; blog.google Chrome post | **Not captured.** Grab on your machine; circle "not present an immediate and widespread threat" |
| 3 | Vocabulary | 6 cards | 2 | §vocab | Built, rendered |
| 4 | What a break is | Terminal replay + log-scale bars | **1** + 2 | `demos/demo1_hardness_curve.py` → `out/demo1*.json` | **Tested**, rendered |
| 5 | Trace a handshake | Handshake diagram, then terminal replay | **1** + 2 | `demos/demo2_hybrid_key_exchange.py` | **Tested**, rendered |
| 5b | (optional insert) | Your browser's DevTools Security panel showing X25519MLKEM768 | 3 | your Chrome | **Untested.** Screen-record on your machine |
| 6 | Numbers | Byte bars + timing chips | 1 (data) + 2 | demo 2 output | Built, rendered |
| 7 | Failure modes | Harvest-now pipeline + failure table | 2 | §fail | Built, rendered |
| 8 | Certificates | Signature-bytes bars, MTC, Chrome date | **1** (data) + 2 | `demos/demo3_signature_sizes.py` | **Tested**, rendered |
| 9 | Myths | 4 stamped claim cards | 2 | §myths | Built, rendered |
| 10 | What to do | Checklist + "predict, then run" lab | 2 + lab | `demos/README.md` Lab 4 | Animation rendered. **Lab UNTESTED** (needs OpenSSL ≥ 3.5) |
| 11 | Verdict | Verdict + 3-line scorecard | 2 | §verdict | Built, rendered |
| S | Shorts | Parts 1–10, intro card + section, 1080×1920 | 2 | `renders/shorts/partNN.mp4` | Rendered |

No section fell to rung 4.
