---
title: "What's new in tech: last 24 hours (Mon Dec 7 – Tue Dec 8, 2026)"
date: 2026-12-08
window: 2026-12-07 07:00 ET → 2026-12-08 07:00 ET (standard 24 h; 6 solid stories, no widening)
tags: [research-brief, daily-roundup, tech-news, content]
deliverable: daily roundup episode (videos/2026-12-08_tech-24h-roundup/)
rigor: light (news scan + one primary per story where one exists + HN reaction for top stories)
---

# What's new in tech: last 24 hours

> **Window stamp (say on camera):** "The last 24 hours, Monday morning to Tuesday morning."

> Built in a live session because the 7:41 AM scheduled run was stopped (see the edition's commit message).

## 1. Two long-lived Linux kernel bugs
- **[fact]** oss-security, Dec 7: **CVE-2026-143532**. An unprivileged local user can hijack a TCP port another process is listening on, through the SO_REUSEPORT fast path. Affects **v4.11 (2017) through 7.4-rc3**. Fixed in 7.4-rc4 and stable 6.1.194, 6.6.164, 6.12.121, 6.18.67 and 7.3.8 (Dec 6). CVSS 7.8. The advisory says there's "no general mitigation… without side effects": update the kernel. ([oss-security](https://www.openwall.com/lists/oss-security/2026/12/07/3))
- **[fact]** Orca Security: **CVE-2026-139281**, a 21-year-old IPv6 conntrack fragment-reassembly u8 wraparound that bypasses iptables/nftables rules. Affects 2.6.15 (released January 2006) through 7.3.x with IPv6 conntrack. Fixed in 5.10.275, 5.15.226, 6.1.193, 6.6.163, 6.12.119, 6.18.65, 7.3.6 and 7.4-rc1. CVSS 9.1 (Orca's score). Credited to ANSSI; no public PoC. Workaround: drop IPv6 fragments at the border. ([Orca](https://orca.security/resources/blog/21-year-old-linux-kernel-flaw-enables-firewall-bypass-via-crafted-ipv6-packets))
- **[community]** HN "Unprivileged users can hijack TCP ports…" (667 pts): the risk sits on shared hosts, bastions and jump boxes. One commenter's test suggests ports under 1024 aren't reachable. **[community, unverified]**.
- **What to do:** patch shared multi-user hosts first. If IPv6 isn't in use, disable it, or drop fragments at the edge.

## 2. Tesla–SpaceX merger talks end
- **[press]** Per a Tesla SEC filing, reported by CNBC, CBS and the Washington Post on Dec 7: the two special committees couldn't agree on valuation and terms, so talks ended. Tesla fell about **10%**, roughly **$168B** in market value (reported). SpaceX shares were reportedly down about 2–3%. Dan Ives: both committees are dissolved. ([CNBC](https://www.cnbc.com/2026/12/07/spacex-and-tesla-terminate-merger-talks.html), [CBS](https://www.cbsnews.com/news/tesla-spacex-call-off-merger-discussions/), [WaPo](https://www.washingtonpost.com/business/2026/12/07/tesla-spacex-end-merger-talks-after-failing-agree-valuation-terms/))
- **[community]** HN (363 pts / 591 comments): mostly governance and valuation arguments. Not used on screen.
- Not investment advice. The filing itself wasn't fetched; the terms are as the press reported them.

## 3. Allstate CEO: the outage was intentional
- **[press]** TechCrunch (Dec 7), which verified an internal video. Tom Wilson: "It was necessary to do it really quickly, and we did it intentionally" and "This wasn't somebody [who] had a fat finger." The outage began Nov 23. Most systems were back by Nov 30; the eAgent tool was still down on Dec 7. No cause given and no 8-K filed. ([TechCrunch](https://techcrunch.com/2026/12/07/allstate-ceo-says-widespread-tech-outage-was-necessary-and-done-intentionally/), [CBS](https://cbsnews.com/news/allstate-roiled-tech-outage-thanksgiving-week))
- **[community, unverified]** HN (289 pts): many read it as exec-speak for containing a cyber incident. That's speculation.

## 4. NYT sues SpaceX's AI unit over Grok
- **[press]** Dec 7–8, federal court in San Francisco: the Times alleges millions of articles were used without permission, and it seeks billions. The complaint says Grok "recites Times content verbatim, closely summarizes it, and mimics its expressive style." The Times' case against OpenAI and Microsoft is still running. ([Investing.com](https://www.investing.com/news/stock-market-news/nyt-sues-spacexsi-over-grok-seeks-billions-for-alleged-copyright-infringement-5072658), [TNW](https://thenextweb.com/news/nyt-sues-spacexsi-grok-ai-training))
- The complaint wasn't read directly.

## 5. Zoom video codec zero-day (researcher claim)
- **[community, unverified]** MrBruh's writeup reports a heap overflow in Zoom's custom H.264 decoder. They name 7.2.5.x on macOS, Windows and Android. It was reported to Zoom on Aug 18. Zoom closed it on Oct 5 as "Informative" ("Client does not have an overflow issue"). No CVE, no bounty, unpatched per the author. Per the author, remote triggering needs SVC, except on macOS. ([mrbruh.com/zoom](https://mrbruh.com/zoom/))
- **[community]** HN (258 pts): mostly about the triage outcome.
- No independent reproduction, and Zoom disputes it, so on screen it's attributed to the researcher.

## 6. Cohere Transcribe 2
- **[fact]** Cohere blog, Dec 7: a **2B** model plus a **450M Nano**. Apache 2.0, weights on Hugging Face (`CohereLabs/cohere-transcribe-2.0`), 14 languages. English WER on the Open ASR Leaderboard: **4.39%** (Nano 5.22%), with a claim of the most accurate open-weight model. On OpenRouter at $0.000025/s. The benchmarks are vendor-reported. ([Cohere](https://cohere.com/blog/transcribe-2))
- **[community]** HN (387 pts). Microsoft's MAI Transcribe 2.5 (428 pts) landed the same day. It's closed, so it got a mention only.

## Cut / not used
- Alpöge's ABC conjecture claims (a tweet only; can't be verified at light rigor). The P-256 obituary and the OpenSSH composite keys (covered in the weekend edition). Intel hyper-threading flaw and TeamViewer chain (HN; no primary source read in time). Verizon–Fidium, Binance, Amazon robots (aggregator-only). Lutnick/Nvidia probes (political, thin primary sourcing).

---
<sub>
Light rigor. Primary sources read: oss-security advisory, Orca writeup, Cohere blog, MrBruh writeup (a researcher primary, not independent). Press: CNBC, CBS, WaPo, TechCrunch, Investing.com, TNW. Community: HN Algolia API, top stories since 2026-12-06 (≥200 pts), and top comments on the Linux and Allstate threads. last30days not run (light mode). Not verified: the Tesla SEC filing text, the NYT complaint text, the Zoom bug, Cohere's benchmarks.
</sub>
