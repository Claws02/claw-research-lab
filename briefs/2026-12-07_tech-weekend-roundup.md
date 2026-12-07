---
title: "What's new in tech: the weekend (Fri Dec 4 – Mon Dec 7, 2026)"
date: 2026-12-07
window: 2026-12-04 → 2026-12-07 (weekend edition; widened from 24 h because Sunday was thin)
tags: [research-brief, daily-roundup, tech-news, content]
deliverable: daily roundup episode (videos/2026-12-07_tech-weekend-roundup/)
rigor: light (news scan + one primary per story where one exists + HN reaction for top stories)
---

# What's new in tech: the weekend

> **Window stamp (say on camera):** "This is the weekend edition, covering Friday December 4th through Monday morning December 7th."

## 1. DoorDash breach dataset: 274 million email addresses
- **[fact]** Have I Been Pwned added a "DoorDash (2026)" dataset on Dec 7: **273.9M unique email addresses**, about 56% already in HIBP from earlier breaches. The data also includes names, phone numbers and physical addresses. ([HIBP](https://haveibeenpwned.com/Breach/DoorDash2026))
- **[press]** A group calling itself "The Cabal" claimed responsibility and published a 6.9M-record sample. DoorDash disclosed the incident in late November, said attackers used AI tools, and said passwords, payment cards and full bank details were not exposed. DoorDash has **not** confirmed the 274M figure. ([Reuters via KELO](https://kelo.com/2026/12/07/doordash-linked-to-breach-involving-274-million-email-addresses-notification-service-says/), [CyberInsider](https://cyberinsider.com/doordash-data-breach-274-million-email-addresses/))
- **[community]** HN "Were you notified by DoorDash?" (437 pts): a restaurant owner says partners got notice emails on Dec 3. The top reaction: name + email + home address is a stalking risk.
- **Caveat:** 274M addresses ≠ 274M people. Estimates of DoorDash's customer base are far smaller, and no one has reconciled the numbers.
- **What to do:** check HIBP, expect delivery-themed phishing, and change any reused password.

## 2. The AI money wobble
- **[press]** WSJ (via [CNBC](https://www.cnbc.com/2026/12/04/openai-revenue-target-wsj.html), Dec 4): OpenAI ended November at about **$50B annualized revenue**, flat for two months and about **20% below its internal Q4 target**.
- **[press]** Same day: Nvidia about −7.8%, Cerebras −17.7% (OpenAI was about a third of its Q3 revenue), Oracle −9%+, CoreWeave down double digits (figures vary by source). ([Yahoo Finance](https://finance.yahoo.com/technology/ai/articles/global-ai-chip-stocks-fall-104210466.html))
- **[community]** HN: "OpenAI is struggling to raise capital" (373 pts); "OpenAI's CFO reveals '$3B ad run rate' was annualized off one day" (358 pts). **[community, unverified]**: not checked.
- **Why it matters:** much of the AI build-out is financed against one company's growth curve. A flat quarter moves suppliers' stocks more than OpenAI's own numbers do.
- Not investment advice.

## 3. ARC Prize: grand prize claimed
- **[fact]** ([ARC Prize results analysis](https://arcprize.org/blog/arc-prize-2026-results-analysis), Dec 4): Yi-Chia Chen (Fields Model) scored **91.25%** on the private ARC-AGI-2 set and won the **$275k Grand Prize**. **Four teams** passed the 85% bar and shared a $150k bonus. 3,543 teams entered. All winning solutions are open source. They ran as Kaggle notebooks with no internet access.
- **[fact]** The ARC-AGI-3 $700k grand prize is still unclaimed (leader Tufa Labs, 72.56%). ARC-AGI-4 is aimed at Q1 2027. ([competition page](https://arcprize.org/competitions/2026))
- **Why it matters:** a reasoning benchmark built to resist memorization just got beaten under tight compute, in the open. The test makers are already moving the goalposts, which is how benchmarks are supposed to work.

## 4. Encryption follow-up (see the full episode)
- **[press]** Reuters (Dec 6): NSA is weighing restrictions on AI-powered cryptography research (HN 465 pts / 479 comments). NYT (Dec 3) reported NSA asked OpenAI and Anthropic to pause that work. Neither the NSA nor the labs have confirmed.
- **[community-reported]** OpenSSH development commits switch `ssh-keygen`'s default key type to **ECDSA P-384** and add composite **ML-DSA-87 + ECDSA P-384** keys (commits linked on HN, 632 and 426 pts). Commit text not fetched here: GitHub access is scoped to this repo. These are development commits, not a release.
- **[fact]** Context from the episode brief: Chrome distrusts P-256 CA keys from 2027-03-15; Mozilla prefers P-384 when hybrid PQ is unavailable.
- **Why it matters:** the post-quantum shift has reached the tools developers use every day.

## 5. YouTube stops paying subscription royalties on fully AI-made music
- **[fact]** ([YouTube blog](https://blog.youtube/news-and-events/youtube-ai-music-artist-protections/), Dec 4): YouTube is "excluding tracks that are fully AI from subscription payouts," labels songs where AI plays a significant part, and is rolling out an opt-in **voice-likeness detector**: artists choose whether to request removal or leave a match up. No effective date given. Ad revenue treatment not stated.
- **[press]** Tidal reportedly bans fully AI-generated music from Dec 9.
- **Why it matters:** platforms are drawing the line at "fully" AI-made, which leaves the hard question (how much AI counts?) to labels and detectors.

## 6. Wall Street goes 23/5
- **[press]** The first overnight session ran Sunday night, Dec 6: five exchanges (Nasdaq, NYSE Arca, Cboe, MEMX, 24X), 9 p.m.–4 a.m. ET, no market orders overnight on Nasdaq/Arca. Cboe EDGX: about **33.1M shares** in about 132k trades, against about **1.9B** shares a day in November across exchanges. Roughly **a third of S&P 500 stocks never traded** overnight (Yahoo count). Brokers called it orderly. ([NBC](https://www.nbcnews.com/business/markets/wall-street-begins-trading-23-hours-day-5-days-week-rcna613322), [CNBC](https://www.cnbc.com/2026/12/07/nasdaq-nyse-arca-23-5-trading-impact.html), [Yahoo Finance](https://finance.yahoo.com/personal-finance/investing/article/235-stock-trading-arrives-dec-6-what-changes-for-investors-130000643.html))
- **Why it matters:** thin overnight books mean wider spreads. Limit orders only, and it's real infrastructure engineering for exchanges and brokers.

## Cut / not used
- FBI PSA on AI agents (couldn't find the PSA). Tesla–SpaceX "talks ended" (not confirmed). Apple AI agent storefront (November reporting). Micron exiting mobile NAND (Dec 1, outside window). Nvidia/Commerce probe stories (political, thin primary sourcing).

---
<sub>
Light rigor per the daily-roundup decision (2026-12-07). Primary sources read: HIBP breach entry (via search summary), ARC Prize results pages (fetched), YouTube blog (fetched). Press: CNBC/WSJ, Yahoo Finance, Reuters (KELO, investing.com), NBC, CNBC, Gizmodo. Community: HN Algolia API, top stories since 2026-12-04 (≥150 pts) plus top comments on 4 threads. last30days not run (light mode). Not verified: OpenSSH commit text, the DoorDash customer count, the "$3B ad run rate" claim, per-company stock moves beyond press figures.
</sub>
