# 60 s vertical cut

**File:** `renders/locks_short_vertical.mp4` (1080×1920, 30 fps, silent). Built from Section 5 of the long-form (the hybrid handshake + Demo 2), with a blurred fill, the 16:9 section in the middle band, a title on top, and "full episode on the channel" below.

| Time | SAY (your VO) | SHOW |
|---|---|---|
| 0–2 s | **"Your browser is already post-quantum. Here's proof."** | Title band: "YOUR BROWSER IS ALREADY POST-QUANTUM" |
| 2–25 s | It sends two keys in one hello: a classical one, 32 bytes, and a post-quantum ML-KEM key, 1,184 bytes. The server answers both. Each side hashes the two secrets into one session key. | Handshake diagram, byte chips count up |
| 25–31 s | To read that traffic, an attacker has to break both. | "Break X25519 AND ML-KEM" card |
| 31–44 s | I ran it with the real library: same key on both sides, in microseconds. | Demo 2 terminal replay |
| 44–46 s | Takeaway: post-quantum key exchange is shipping now. Certificates are the slow part. Full breakdown on the channel. | TLS name + Firefox 52% line |

Hook ≤ 2 s ✓ · one demo ✓ · one takeaway ✓. Runtime 46 s, under 60 s.
