---
title: "What's new in tech: last 24 hours (Wed Dec 30 – Thu Dec 31, 2026)"
date: 2026-12-31
window: 2026-12-30 07:00 ET → 2026-12-31 07:00 ET (standard 24 h; 5 solid stories)
tags: [research-brief, daily-roundup, tech-news, content]
deliverable: daily roundup episode (videos/2026-12-31_tech-24h-roundup/)
rigor: light (news scan + one primary per story where one exists + HN reaction)
---

# What's new in tech: last 24 hours

> **Window stamp (say on camera):** "The last 24 hours, Wednesday morning to Thursday morning."

> **Disclosure:** this brief was drafted by Claude, which Anthropic makes. Stories 2 and 4 involve Anthropic. Check their wording with that in mind.

## 1. US agencies name the cryptography to replace first
- **[fact]** Joint statement, Dec 30, from ODNI, ONCD, NSA, CISA and NIST, following one on December 2. It flags DSA, deprecated Diffie-Hellman groups (such as IKE groups 22, 23 and 24) and pairing-based cryptography as "the most vulnerable", to be mitigated "immediately". Other prime-field elliptic curves apart from P-384 and P-521 (it names P-256 and Ed25519) should be "quickly transitioned". ([NSA](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/))
- **[fact]** NIST's Cryptographic Algorithm Transitions page (footer: updated December 30, 2026): curves under 384 bits, including P-256 and Ed25519, are deprecated now. After December 31, 2027 they're disallowed, except for verifying signatures and recomputing keys for already protected information. RSA and P-384 and up are deprecated after December 31, 2028. Quantum-vulnerable public-key algorithms are planned to be generally disallowed after December 31, 2032. Replacements: ML-KEM (FIPS 203), ML-DSA (FIPS 204), SLH-DSA (FIPS 205). ([NIST](https://csrc.nist.gov/projects/crypto-transitions))
- **[fact]** NIST's 2024 draft (IR 8547) had elliptic curves at 128-bit strength, which is P-256's level, disallowed after 2035. 2035 to 2027 is eight years. ([IR 8547 draft](https://nvlpubs.nist.gov/nistpubs/ir/2024/NIST.IR.8547.ipd.pdf))
- **[press]** Nextgov/FCW: officials tie the urgency to recent mathematical discoveries by US AI labs (OpenAI and Anthropic, early December), and say an attack may not need a quantum computer. ([Nextgov](https://www.nextgov.com/cybersecurity/2026/12/us-officials-detail-cryptography-most-risk-recent-ai-labs-discoveries/418028/))
- **[community]** HN (634 pts / 387 comments): mostly questions about the timeline. Not used on screen.
- NIST rules bind federal systems; everyone else tends to follow them.

## 2. Anthropic sued over a Claude Desktop device check
- **[fact]** *Boswell et al. v. Anthropic, PBC*, No. 3:26-cv-17205, N.D. California, filed December 30, 2026. Two paying subscribers, 11 claims, proposed class action. No class is certified and nothing is proven. The complaint alleges the check came in routine updates without notice or consent. ([docket](https://www.hallattorneys.com/dockets/anthropic), [complaint](https://www.hallattorneys.com/dockets/anthropic/01-complaint.pdf); hosted by the plaintiffs' law firm)
- **[fact]** Anthropic's help page: the fraud prevention test ("Umber Finch") ran December 15 to 27 on "fewer than 10%" (<10%) of Free, Pro, Max and Ultra accounts using the app. It collected hashed device identifiers, hardware specs, disk encryption and antivirus status, and network settings including VPN use. It says it didn't read chats, documents or anything typed. It says the code "was broader than the test required, and could have allowed for access to data that we did not collect." The test is off, the data is being deleted (except where the law requires keeping it), and updating removes the code. ([Anthropic](https://support.claude.com/en/articles/19289096))
- **[community, unverified]** HN (678 pts) links a GitHub repo saying Claude Desktop also sent chat titles to Sift, a fraud-detection vendor. One author's cache files, no vendor reply on the page. Not used on screen.

## 3. Snap settles with the states over child safety
- **[fact]** Snap 8-K: agreement signed December 29, announced December 30. Up to $500 million ($500M, "500" in speech) if every eligible state and territory joins; about $350 million ($350M) currently, in eight roughly equal yearly payments. Needs court approval in each settling state. Not an admission of wrongdoing. ([8-K copy](https://www.stocktitan.net/sec-filings/SNAP/8-k-snap-inc-reports-material-event-519206b7f78d.html))
- **[fact]** Connecticut AG: 90 minutes a day for minors (90-minute / 90 min limit), no content feeds from 12 AM to 6 AM, chats kept seven days (7 days) by default, an independent auditor for five years. Limits tighten to 60 minutes if TikTok and YouTube adopt comparable terms. ([CT AG](https://portal.ct.gov/ag/press-releases/2026-press-releases/attorney-general-tong-announces-bipartisan-national-settlement-with-snapchat))
- Counts differ: 38 attorneys general (Connecticut), 38 plus D.C. (8-K), 39 (Snap's newsroom). On screen: "dozens of states". Connecticut gives a $337 million floor; the 8-K's "about $350 million" is used.

## 4. SpaceX reportedly used Claude to train Grok
- **[press]** Reuters and Forbes, both citing a New York Times report of December 30: SpaceX engineers covertly used Anthropic's models to train Grok through distillation, which Anthropic's terms prohibit. After Anthropic complained, access was cut last month, and projects involving hundreds of workers were shut down. SpaceX shares fell more than 3% (−3%) in morning trading. Neither company immediately responded to Reuters. Anthropic rents data-center capacity from SpaceX. ([Reuters via Yahoo](https://finance.yahoo.com/technology/ai/articles/spacex-covertly-used-anthropic-ai-165400431.html), [Forbes](https://www.forbes.com/sites/maryroeloffs/2026/12/30/spacex-engineers-caught-secretly-training-grok-on-anthropics-claude-report-says/))
- The NYT article itself couldn't be opened from this session. Not investment advice.

## 5. Ladybird releases a Windows alpha
- **[fact]** Ladybird, December 30: alpha builds for Windows, x64 PCs only for now. Same engine as macOS and Linux (alphas since November 23). Windows is the youngest version, so expect extra bugs, and the team makes no security promises for the alpha. ([Ladybird](https://ladybird.org/posts/windows-alpha/))
- **[fact]** The engine is written from scratch, not a fork of Chromium, Gecko or WebKit. A 501(c)(3) nonprofit runs it on donations and sponsorships, with no default search deals. ([ladybird.org](https://ladybird.org/))
- **[community]** HN (1,211 pts / 559 comments): user macic, "I'm commenting this from Ladybird on Windows right now, and haven't encountered any issues so far." ([thread](https://news.ycombinator.com/item?id=51120999))

## Cut / not used
- Coinbase's $87.5M Solana deposit theft: Coinbase's own post is dated Dec 29, before the window.
- VMware vCenter CVE-2026-149566 added to CISA's exploited list on Dec 30: solid, but less broad than the crypto story and the read is capped. Patch if you run vCenter.
- California's right to speak to a human (Washington Post wouldn't open), the under-16 feeds ruling (Reuters blocked), Woolworths cyberattack losses, Anthropic seeing intrusion attempts like Google's (Reuters blocked): no source read in time.
- IBM visa sponsorship, US prediction-market law: politics or policy first.

---
<sub>
Light rigor. Primary sources read: NSA joint statement, NIST transitions page and IR 8547 draft, the complaint (first 100,000 characters) and docket page, Anthropic help page, Snap 8-K (StockTitan copy), Connecticut AG release, Ladybird posts. Press: Nextgov/FCW, Reuters via Yahoo, Forbes. Community: HN Algolia API (stories since 2026-12-30 07:00 ET, ≥100 pts) and the Ladybird thread. All pages were read with WebFetch because this session's shell can't reach news sites. last30days not run (light mode). Not verified: the NYT report itself, the lawsuit's allegations, the Sift claim.
</sub>
