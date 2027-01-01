---
title: "What's new in tech: last 24 hours (Thu Dec 31, 2026 – Fri Jan 1, 2027)"
date: 2027-01-01
window: 2026-12-31 07:00 ET → 2027-01-01 06:00 ET (standard 24 h; 5 solid stories)
tags: [research-brief, daily-roundup, tech-news, content]
deliverable: daily roundup episode (videos/2027-01-01_tech-24h-roundup/)
rigor: light (news scan + one primary per story where one could be opened + HN reaction)
---

# What's new in tech: last 24 hours

> **Window stamp (say on camera):** "The last 24 hours, Thursday morning to New Year's morning."

> **Disclosure:** this brief was drafted by Claude, which Anthropic makes. Story 2 covers Anthropic and its rival OpenAI, and story 5 compares a rival's model with Claude. Check their wording with that in mind.

## 1. Virginia declares a state of emergency over AI-driven cyberattacks
- **[fact]** Governor Abigail Spanberger signed Executive Order 27 on December 31. The release says AI is "materially increasing the speed, scale, and optimization of attacks", puts National Guard members on active duty for cybersecurity, authorizes emergency procurement, and routes all state incidents through the Commonwealth's Cyber Center. It cites a 3,000 percent rise in global incident-response calls since December 1. ([Governor](https://www.governor.virginia.gov/newsroom/news-releases/2026/december-releases/name-1131771-en.html))
- **[press]** CBS News: fifth state (5th) this month to declare an emergency over cyberattacks, after Maryland, Missouri, Kansas and Wyoming. Attacks on Dec. 24 and 25 hit the Department of Social Services and the Department of Wildlife Resources. It relays an AP report that at least 17 states' unemployment systems were hit in December, and a CBS Baltimore report that Maryland's was still down nearly four weeks after the attack. ([CBS News](https://www.cbsnews.com/news/virginia-cyberattack-emergency-ai-unemployment-systems/))
- **[press]** BleepingComputer: up to $12 million ($12M) in emergency funding, 45-day (45 days) order, agencies can bypass normal procurement. The wildlife attack hit Brandt, the vendor hosting the Go Outdoors Virginia licensing site. ([BleepingComputer](https://www.bleepingcomputer.com/news/security/virginia-declares-state-of-emergency-over-escalating-ai-cyberattacks/))
- Nobody has been publicly named as responsible. Not said on screen either way.

## 2. OpenAI and Anthropic both admit privacy mistakes
- **[fact]** OpenAI's Codex lead, Tibo Sottiaux, on X, December 31: "In June, we shipped a bug in the Codex app that caused it to send local code changes after a turn to our servers even when analytics was turned off." He says the data "goes unused", training opt-outs were respected, the feature is disabled, the server now discards these events, and an audit will follow. These are OpenAI's own statements. ([post](https://x.com/thsottiaux/status/2138705110570336332))
- **[community, unverified]** Two user reports prompted it. Mooth's Clark Holton: on macOS, sending only "hi" uploaded changes from three synthetic files, up to 1 MiB per turn. GitHub issue #71902 (user jimmykane): same behavior on Linux, including fake credentials, unredacted. HN: 1,409 pts / 487 comments on the Mooth post. ([Mooth](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass), [issue](https://github.com/openai/codex/issues/71902))
- The testers say the standalone Codex command-line tool was not affected. Whether earlier uploads have been deleted wasn't in the post we read.
- **[fact]** Anthropic's head of engineering, Rahul Patil, posted on the company's X account on the evening of December 31 (ET): "we disclosed two privacy incidents (2 incidents) in the past week ... and we were too slow in our communication with you." He apologized and promised privacy principles, a vendor audit and a data-collection audit. ([post](https://x.com/anthropicai/status/2138823724597948788))
- **[press]** Reuters: same, and notes he didn't specify the nature of the mistakes. ([Reuters via Yahoo](https://finance.yahoo.com/news/anthropic-audit-data-practices-vendor-031423514.html))
- This is an update to yesterday's Claude Desktop lawsuit story.

## 3. California's limits on feeds for under-16s take effect
- **[press]** AB 1709 takes effect January 1, 2027. It bars platforms from offering users under 16 personalized recommendations and autoplay, and requires removing accounts that keep using such features. On Wednesday, December 30, US District Judge Edward Davila refused to block it for Google, Meta and TikTok, finding that personalized feed algorithms aren't protected expression under the First Amendment. ([Investing.com via Yahoo](https://www.yahoo.com/news/politics/articles/u-judge-rejects-google-meta-024325645.html))
- **[press]** TechSpot: 61-page ruling (61 pages); penalties up to $50,000 per child for knowing harm and $25,000 for negligent violations; Google plans to appeal; the EFF warns about speech and age-verification privacy. ([TechSpot](https://www.techspot.com/news/115188-judge-denies-google-meta-tiktok-request-block-california.html))
- **[press]** NBC Los Angeles lists it among laws effective Jan. 1. ([NBC](https://www.nbclosangeles.com/news/local/new-california-laws-january-2027/3986401/))
- The ruling is from the day before the window; the event here is the law starting today. The bill text (leginfo) refused this session, so there's no [fact] line.

## 4. FCC approves Starcloud's orbital data centers
- **[press]** Via Satellite, on the FCC order announced December 31: up to 88,000 satellites, 600 to 850 km up. First launch due by December 30, 2033, the full constellation by December 30, 2040. Second approval of its kind after SpaceX's 1 million satellites in late November. Starlink has roughly 11,150 (~11,150) satellites in orbit. Starcloud launched one test satellite with an Nvidia H100 in November 2025. ([Via Satellite](https://www.satellitetoday.com/connectivity/2026/12/31/fcc-approves-starclouds-data-center-in-space-constellation-of-88000-satellites/))
- **[press]** Engadget: critics say a vacuum makes cooling harder, and raise collision, debris and light-pollution risks. ([Engadget](https://www.engadget.com/2361524/fcc-grants-second-approval-orbital-ai-data-center/))
- The FCC page itself refused this session (403).

## 5. SpaceX launches Grok 5 in beta
- **[fact]** SpaceX Super Intelligence, December 31: Grok 5 beta for coding, engineering and knowledge work. It claims the top score among public models on its own SpaceX and Tesla engineering benchmarks. API pricing is 50% off in the beta. ([SpaceXSI](https://spacexsi.com/news/grok-5))
- **[fact]** Artificial Analysis, an independent benchmarking firm: 60 on its Intelligence Index, up 25 points from Grok 4.7, "behind only Anthropic and OpenAI models" and in line with Gemini 4 Neon. List price $2 in and $6 out ($2 / $6) per million tokens. SpaceX's table, using the same index, shows Grok 4.7 at 34, GPT-6.3 Astra at 61 and Claude Opus 5.6 at 65. (34 to 60 is 26; the 25 is Artificial Analysis's figure, from unrounded scores.) ([Artificial Analysis](https://artificialanalysis.ai/articles/grok-5))
- **[press]** 9to5Mac: open to Ultra subscribers and invited testers. ([9to5Mac](https://9to5mac.com/2026/12/31/grok-5-beta-access/))

## Cut / not used
- US AI-chip export law (Export Controls Modernization Act): due to become law around Jan 1 without a signature, but no source we could open confirms it has happened. Worth a look for Monday.
- River-1-Base, a 2.66T-parameter open-weight US model (HN 871 pts): only the maker's own claims so far, and a second AI model story.
- Vim flaw CVE-2026-160591 (opening a crafted file runs commands; fixed in 9.2.1608): patch it, but a third security story.
- Meta's $150M Texas settlement, Tesla Optimus videos, US ban on Chinese car tech, Vail Resorts and Zoho breaches: read cap, or sources not opened.

---
<sub>
Light rigor. Primary sources read: Virginia governor's release, the OpenAI and Anthropic posts on X (text read through a public mirror of X), GitHub issue #71902, Mooth's write-up, SpaceXSI, Artificial Analysis. Press: CBS News, BleepingComputer, Reuters via Yahoo, Investing.com via Yahoo, TechSpot, NBC Los Angeles, Via Satellite, Engadget, 9to5Mac. Candidates: HN Algolia API (stories since 2026-12-29, ≥120 pts), Techmeme, TechCrunch, The Verge, Ars Technica and NYT feeds. last30days not run (light mode). Not verified: the FCC order and the AB 1709 text (both sites refused), the user tests of the Codex app, OpenAI's claim that the data went unused.
</sub>
