---
title: "The internet is changing its locks: AI-found crypto flaws and the post-quantum rush"
date: 2026-12-07
window: 2026-11-07 → 2026-12-07
tags: [research-brief, cryptography, post-quantum, ai, tls, content]
deliverable: stay-current brief + episode source (videos/2026-12-07_internet-changing-its-locks/)
---

# The internet is changing its locks

> **Currency stamp (say on camera):** "As of December 7th, 2026: two AI labs say their unreleased models found weaknesses in some of today's internet cryptography. Nobody has said which algorithms. The NSA, Chrome and Firefox all moved their post-quantum plans forward the same week."

**Bottom line**
- **[fact]** On Dec 2, ONCD, NSA and CISA said "American SI companies have disclosed discoveries that impact the security of some cryptography currently in use," and that these "do not present an immediate and widespread threat." ([CISA joint statement](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities))
- **[fact]** The same day, nine companies (Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI, Oracle) backed the US guidance to move to NIST's PQC algorithms "as soon as possible." The statement is two sentences and names no flaw. ([joint statement](https://openai.com/index/joint-statement-post-quantum-cryptography/))
- **[press]** On Dec 5, OpenAI and Anthropic confirmed the weaknesses were found while testing unreleased models, are "in the underlying mathematics," don't affect NIST's PQC standards, and weren't disclosed by algorithm. Both are pulling their own migration forward to H1 2027. ([BleepingComputer](https://www.bleepingcomputer.com/news/security/anthropic-openai-confirm-flaws-in-cryptography-securing-the-internet/), [Engadget](https://www.engadget.com/2337128/openai-and-anthropic-confirm-their-models-found-weaknesses-in-the-internets-encryption/), [Help Net Security](https://www.helpnetsecurity.com/2026/12/07/openai-anthropic-ai-models-cryptography-flaws/)). I found no first-party page for the Dec 5 statement.
- **[fact]** Chrome intends to stop trusting CA keys using ECDSA P-256 from **March 15, 2027**. ([Google, Dec 3](https://blog.google/security/keeping-https-connections-safe-in-chrome/)) Firefox will prefer P-384 over X25519/P-256 whenever hybrid PQ isn't available, and Mozilla "assumes at least one widely deployed asymmetric cryptosystem could now be within reach of well-resourced state actors." ([Mozilla, Dec 3](https://blog.mozilla.org/en/mozilla/post-quantum-transition/))
- **The one variable that matters:** *which* classical system weakened, and at what cost. Until that's public, every move is precaution. The direction (hybrid PQ key exchange now, PQ certificates next) is the same either way.

---

## 1. What actually happened (timeline)

| Date | Event | Label |
|---|---|---|
| 2026-06-22 | Executive Order 14412: federal high-value systems get PQ key establishment by end of 2030 and PQ signatures by end of 2031 (NSS excluded) | [press] AFCEA. CyberScoop says "2035→2030"; the EO text wasn't checked |
| 2026-11-30 | Anthropic publishes lattice-cryptanalysis papers: an asymptotic quantum attack on lattice problems that is impractical at ML-KEM/ML-DSA parameters | [fact, secondary-expert] [Trail of Bits](https://blog.trailofbits.com/2026/12/01/answering-your-questions-about-anthropics-lattice-cryptography-results/), [Cloudflare "PQ is still safe"](https://blog.cloudflare.com/pq-is-still-safe/) |
| 2026-12-02 | ONCD/NSA/CISA joint statement; NSA advisory "Immediate Actions to Push Toward Post-Quantum" (PDF dated Dec 1); 9-company joint statement | [fact] CISA page + joint statement; NSA advisory content via [press] AFCEA/CyberScoop (nsa.gov and defense.gov return 403 to automated fetches) |
| 2026-12-03 | Chrome P-256 CA distrust plan; Mozilla accelerates its PQ transition | [fact] |
| 2026-12-05 | OpenAI + Anthropic confirm their models found the weaknesses; their statement says these are unrelated to the Nov 30 lattice papers | [press] |
| 2026-12-06 | Reuters: NSA weighing restrictions on AI-powered cryptography research; labs reportedly paused that work at NSA request | [press] Reuters via HN (460 pts) |

**Don't conflate the two "AI found something" stories.** The Nov 30 lattice papers hit *post-quantum* math in theory only. The Dec 2–5 disclosures hit *some currently deployed* (classical) cryptography and are undisclosed. Per the labs, the second is unrelated to the first.

## 2. What the NSA asked for

**[press]** (AFCEA, CyberScoop: the advisory PDF wasn't directly readable) National Security System owners, operators and vendors should:
1. Prioritize CNSA 2.0 (quantum-resistant algorithms)
2. Move TLS services to TLS 1.3
3. Inventory quantum-vulnerable dependencies: public-key algorithms, signatures, firmware validation
4. Require quantum resistance in acquisitions (CNSA 2.0 acquisition gate Jan 1, 2027)
5. Replace or reconfigure certificates and signatures
6. Plan transitions for fielded equipment, support crypto-agility, and keep reporting vulnerable systems

Scope: **national security systems**, not the general public. Gizmodo notes the advisory itself doesn't mention AI; the separate joint statement does.

## 3. The technology in one page

- **Public-key crypto** lets two strangers agree on a secret over a public wire (key exchange), and prove who they are (signatures). Its security is a bet that a math problem stays hard: factoring (RSA), discrete log on elliptic curves (P-256, X25519), or lattice problems (ML-KEM, ML-DSA).
- **A cryptanalysis advance = a better algorithm** for that problem. Nothing in deployed code changes; the cost to attack drops. Demo 1 shows the shape: the same 56-bit toy modulus takes 7.3 s by trial division and 0.008 s with Pollard's rho.
- **Hybrid key exchange (X25519MLKEM768)** runs classical and PQ at the same time, and the session key needs both. If either survives, the session survives. **[fact]** Firefox says 52% of its TLS handshakes already use PQ ([Mozilla](https://blog.mozilla.org/en/mozilla/post-quantum-transition/)). **[press]** Chrome/Edge enabled it by default from v131, Firefox from v132.
- **Certificates are the hard part.** There are "no publicly trusted post-quantum certificate authorities" yet (Mozilla). ML-DSA signatures are ~38× bigger than ECDSA P-256 (2,420 B vs 64 B, measured in Demo 3). Chrome and Mozilla both point to **Merkle Tree Certificates** ([IETF draft](https://datatracker.ietf.org/doc/draft-ietf-plants-merkle-tree-certs/)); Chrome expects CA availability "very early next year."

### Measured in this session (`videos/…/demos/`, cryptography 50.0.1)

| Scheme | Browser→server | Server→browser |
|---|---|---|
| X25519 | 32 B | 32 B |
| ML-KEM-768 | 1,184 B | 1,088 B |
| Hybrid X25519MLKEM768 | 1,216 B | 1,120 B |

| Signature | Public key | Signature | ~Auth bytes / handshake* |
|---|---|---|---|
| ECDSA P-256 | 65 B | 64 B | 450 B |
| ECDSA P-384 | 97 B | 96 B | 674 B |
| RSA-2048 | 256 B | 256 B | 1,792 B |
| ML-DSA-44 | 1,312 B | 2,420 B | 14,724 B |
| ML-DSA-65 | 1,952 B | 3,309 B | 20,449 B |

\*[assumption] 2 public keys + 5 signatures (leaf and intermediate certs, CertificateVerify, 2 SCTs). Real chains vary.

## 4. What practitioners are actually hitting

- **Legacy boxes can't follow.** **[community]** A cert-lifecycle engineer on HN lists the long tail: "Old Palo's, Fortigates, Netscalers, IIS, Cisco (anything), on-prem Exchange, RDS, ADFS" (top comment in the NSA thread, 2,779 pts / 1,297 comments). That matches NSA's "triage unpatchable equipment" step **[press]**.
- **"How do browsers go PQ-only with no PQ certs?"** **[community]** r/cryptography (Cloudflare-2027 thread). Answer: they can't yet. Key exchange is PQ today; authentication waits on PQ CAs/MTCs. **[fact]** (Mozilla, Google)
- **Vague disclosure frustrates defenders.** **[community]** HN: "I really wish they would be less vague on the level of attacker we should be concerned with." Cloudflare's CEO, quoted on HN: "Yes, we were briefed on something. Yes, it's a big deal." **[community, unverified]**: an X post relayed on HN, not checked.
- **"Is ML-KEM still the right target?"** **[community]** HN debate on Cloudflare's "PQ is still safe" post (242 pts). Experts (Trail of Bits, Cloudflare) say yes, with no practical attack, while noting the asymptotic result is worth planning around **[fact, secondary-expert]**.
- **Pragmatic interim moves:** enable X25519MLKEM768 on servers; where you can't, enable P-384 key exchange (works on TLS 1.2-only servers) **[fact]** Mozilla. Get CA chains off P-256 before 2027-03-15 **[fact]** Google. Adopt ACME automation **[fact]** Mozilla.
- **Mood:** r/sysadmin's top reaction to the Nov 30 news, "Is this where we just log off and go for a really really long walk?" (443 upvotes) **[community]**. The #2 reply links NPR: "possible in theory, it is completely impractical."

## 5. Contested and stale

| Claim | Verdict |
|---|---|
| "AI broke internet encryption" | ❌ No break announced. "Not an immediate and widespread threat" (CISA statement) |
| "Anthropic broke ML-KEM / post-quantum crypto" | ❌ Theoretical, asymptotic, "galactic" cost. Trail of Bits recommends no immediate action |
| "RSA-2048 is broken" | ❓ **[community, unverified]** r/QuantumComputing speculation (41 upvotes). Nothing primary |
| "P-256 is the broken algorithm" | ❓ Unknown. Chrome and Mozilla are moving off P-256 but don't say why it's weaker. Inference only |
| "The NSA order covers everyone" | ⚠️ It covers national security systems. Others follow EO 14412 / CISA guidance |
| "Federal deadline is 2035" | ⚠️ Stale for federal HVA systems under EO 14412 (2030/2031) **[press]**. 2035 is the older NSM-10/CNSA 2.0 horizon |
| Bitcoin selloff caused by the news | **[community, unverified]**: single-source posts relayed on Digg |

## 6. Content angles

| Angle | Demo potential |
|---|---|
| **"The internet is changing its locks"**: key exchange vs certificates, hybrid | ★★★ live Python demos (built: episode 1) |
| "What a cryptanalysis break actually is": algorithms move cost curves | ★★★ demo 1 |
| "Check your own server in 5 minutes" (OpenSSL 3.5 `-groups X25519MLKEM768`) | ★★ needs OpenSSL ≥3.5 on a laptop |
| Merkle Tree Certificates explained | ★★ animation |

## 7. Glossary

| Term | Meaning |
|---|---|
| Public-key cryptography | Math that lets strangers agree on secrets and sign things without a pre-shared key |
| RSA | Public-key system whose security rests on factoring large numbers |
| ECC / P-256 / X25519 | Elliptic-curve systems: small keys, security from the elliptic-curve discrete-log problem |
| PQC | Post-quantum cryptography: algorithms believed to resist quantum computers |
| ML-KEM (FIPS 203) | NIST's lattice-based key-encapsulation standard (formerly Kyber) |
| ML-DSA (FIPS 204) | NIST's lattice-based signature standard (formerly Dilithium) |
| Hybrid key exchange | Classical + PQ combined. Attacker must break both |
| Harvest now, decrypt later | Record encrypted traffic today, decrypt once the math falls |
| CNSA 2.0 | NSA's algorithm suite for national security systems |
| Merkle Tree Certificates | Proposed web-PKI design that keeps PQ signatures off the per-connection path |
| Crypto-agility | Designing systems so algorithms can be swapped without redesign |

## 8. Action sequence (what to do with this)

| When | Do |
|---|---|
| Today | Watch the episode render. Check your browser: Chrome/Firefox DevTools → Security shows the key-exchange group (look for X25519MLKEM768) |
| This week | On a laptop with OpenSSL ≥ 3.5, run the lab in `demos/README.md` (UNTESTED here) against a few sites you use |
| Before filming | Re-check for an algorithm disclosure from OpenAI/Anthropic/NSA. If one lands, Q9 changes |
| Before 2027-03-15 | Any personal sites or homelab services: confirm the CA chain isn't ECDSA P-256 |

---
<sub>
Community lane: last30days v4.9.0, default depth, host-authored 4-subquery plan, 2026-11-07 → 2026-12-07, 116.6 s, exit 0. Reddit 19 threads (keyless + Arctic Shift; 3 listing searches HTTP 422), HN 33 stories, YouTube 11 videos (1/11 transcripts; yt-dlp comment fetches failed), Digg 10 clusters, Web 20, News RSS 12, GitHub 8 (topic search; off-topic), Techmeme 4, arXiv 1, Podcasts 0. X off (no keys). An earlier broad scan (3 topics) stopped at the planner gate with no plan passed, and was replaced by web search for story selection. Raw: ~/Documents/Last30Days/ai-models-finding-flaws-in-internet-cryptography-and-the-post-quantum-migration-raw-v3.md (session-local).
Primary lane: CISA joint statement (read in full), 9-company joint statement (openai.com, read in full), Google Chrome blog and Mozilla blog (read), Trail of Bits and Cloudflare (expert secondary). Press only: NSA advisory content (nsa.gov / media.defense.gov returned 403), Dec 5 OpenAI/Anthropic statement, Reuters NSA-restrictions report, EO 14412 dates.
Not verified: EO 14412 text; the NSA advisory PDF; any first-party Dec 5 statement; Cloudflare CEO quote.
</sub>
