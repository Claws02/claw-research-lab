# Publish kit

## Titles (pick one)
1. The Internet Is Changing Its Locks (and Nobody Will Say Which One Broke)
2. AI Found Cracks in Internet Crypto. Here's What Actually Changed.
3. Post-Quantum Is Already in Your Browser: I Ran It in Python

## Thumbnail
One image: a padlock split down the middle, left half blue (classical), right half amber (post-quantum), on the indigo background. Text (≤4 words): **"WHICH LOCK BROKE?"**

## Description

What did the NSA, Chrome, Firefox and nine tech companies all change in one week of December 2026, and why won't anyone say which encryption is weak? I trace a real post-quantum handshake, run the math in Python, and stamp the myths.

Nothing is broken for you today. The locks are being replaced early, on purpose.

**Chapters**
0:00 Change the locks
0:26 Why public-key crypto exists
1:03 What actually happened (two stories, not one)
1:45 Six words you need
2:23 What "breaking" crypto really means (demo)
3:06 Trace one HTTPS handshake (demo)
3:52 The numbers that matter
4:28 How it fails: harvest now, decrypt later
5:05 The hard part: certificates (demo)
5:49 Myth or fact
6:28 What to do + the smallest test
7:08 Verdict

**Sources** (primary first)
- ONCD / NSA / CISA joint statement, Dec 2 2026: https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities
- Joint industry statement (Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI, Oracle), Dec 2 2026: https://openai.com/index/joint-statement-post-quantum-cryptography/
- Chrome Security Team, "Keeping HTTPS connections safe in Chrome," Dec 3 2026: https://blog.google/security/keeping-https-connections-safe-in-chrome/
- Mozilla, "Accelerating our post-quantum transition," Dec 3 2026: https://blog.mozilla.org/en/mozilla/post-quantum-transition/
- NSA advisory "Immediate Actions to Push Toward Post-Quantum" (as reported): https://www.afcea.org/signal-media/emerging-edge/nsa-calls-immediate-push-toward-post-quantum-cryptography · https://cyberscoop.com/nsa-post-quantum-cryptography-advisory/
- OpenAI + Anthropic confirmation, Dec 5 2026 (as reported): https://www.bleepingcomputer.com/news/security/anthropic-openai-confirm-flaws-in-cryptography-securing-the-internet/
- Trail of Bits on Anthropic's lattice papers: https://blog.trailofbits.com/2026/12/01/answering-your-questions-about-anthropics-lattice-cryptography-results/
- Cloudflare, "Post-quantum cryptography is still safe": https://blog.cloudflare.com/pq-is-still-safe/
- NIST FIPS 203 (ML-KEM): https://csrc.nist.gov/pubs/fips/203/final · FIPS 204 (ML-DSA): https://csrc.nist.gov/pubs/fips/204/final
- Merkle Tree Certificates (IETF draft): https://datatracker.ietf.org/doc/draft-ietf-plants-merkle-tree-certs/

**Demo code:** Python with `cryptography` 50.0.1 (ML-KEM-768, ML-DSA). [link to repo folder `videos/2026-12-07_internet-changing-its-locks/demos/`]

Byte counts on screen are measured from the demo runs. The "~33×" certificate figure is an estimate (2 public keys + 5 signatures per handshake). The factoring demo uses toy sizes and says nothing about real key strength.

## Tags
post-quantum cryptography, ML-KEM, ML-DSA, X25519MLKEM768, TLS, HTTPS, NSA, Chrome, Firefox, P-256, encryption, cybersecurity, cryptography explained, harvest now decrypt later, Merkle Tree Certificates, AI security

## Policy notes
- Narration is your own voice, so no AI-voice disclosure is needed. If you use TTS, check YouTube's synthetic-content disclosure setting first.
- The visuals are original animations. No logos are used: companies appear as text chips only.
