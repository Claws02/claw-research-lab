---
title: "What's new in tech: last 24 hours (Mon Dec 7 – Tue Dec 8, 2026) [TEST BUILD]"
date: 2026-12-08
window: 2026-12-07 14:00 ET → 2026-12-08 14:00 ET (standard 24 h; 5 solid stories, no widening)
tags: [research-brief, daily-roundup, tech-news, content, test]
deliverable: daily roundup episode (videos/2026-12-08_tech-24h-roundup-test/)
rigor: light (HN + web search scan, one primary per story read, HN reaction for the top story)
---

# What's new in tech: last 24 hours

> **Window stamp (say on camera):** "The last 24 hours, Monday afternoon to Tuesday afternoon."

> TEST build from scratch by the scheduled-run pipeline. It replaces the live brief of the same name only on the test branch.

## 1. HashiCorp says malicious activity hit its CI systems
- **[fact]** HashiCorp bulletin HCSEC-2026-64, published Dec 7, 2026: on **Dec 5** it "identified potentially malicious activity involving our continuous integration (CI) systems." It is assessing potential unauthorized access to credentials used in build, signing and distribution, and any impact on published releases. It says it has "not identified evidence that published community or enterprise releases of HashiCorp products have been compromised", and that validation is ongoing. It is "implementing restrictions on new software releases." No credential or signing key is confirmed compromised or rotated yet. ([HashiCorp](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844))
- **[fact]** Customer advice in the bulletin: review logs for the listed indicators (**5 indicators of compromise**: 3 IP addresses and 2 domains), pin Terraform dependencies with lock files, use official channels such as the Terraform Registry, and temporarily avoid automated upgrades of Terraform, providers and other HashiCorp software.
- **[community]** HN (678 pts, 266 comments): the top reaction is that CI is a security risk because it sits beside all your secrets. One commenter: "CI pipelines are a security risk. We need to move to a better pattern for running CI." (a commenter who maintains in-toto tooling, who also says CI "needs a policy and verifier"). That is an opinion, **[community, unverified]**.

## 2. Ivanti patches a CVSS 10.0 flaw in IT Service Management
- **[fact]** CVE record published Dec 8, 2026 by Ivanti as the CNA: **CVE-2026-126124**, deserialization of untrusted data (CWE-502) in Ivanti IT Service Management. It "allows a remote unauthenticated attacker to achieve remote code execution." CVSS 3.1 base score **10.0** (vector AV:N/AC:L/PR:N/UI:N), the score in Ivanti's own record. Unaffected: ITSM **2026.3.1.3**; on-prem 2025.3, 2025.4, 2026.1 and 2026.2 are fixed by the Nov 2026 Security Patch for each branch. ([CVE record](https://cveawg.mitre.org/api/cve/CVE-2026-126124))
- **[fact]** Same day, CVE-2026-141275 (CWE-306): missing authentication in Ivanti Virtual Traffic Manager before **22.9R7** "allows a remote unauthenticated attacker to bypass administrator authentication, resulting in full administrative access." ([CVE record](https://cveawg.mitre.org/api/cve/CVE-2026-141275))
- The record doesn't say whether either flaw is being exploited. Ivanti's own advisory page (hub.ivanti.com) returned an error and wasn't read, so exploitation status is not verified.

## 3. EU names AWS and Azure its first cloud gatekeepers
- **[fact]** European Commission announcement, Dec 8, 2026: the Commission designates Amazon (for AWS) and Microsoft (for Azure) under the Digital Markets Act, calling them "the first gatekeepers for cloud computing services under the Digital Markets Act". "The companies now have **six months** to ensure full compliance of their cloud services with the applicable DMA obligations." It says "The two companies are the largest cloud providers in the EU" and "have held a durable leading market position for nearly two decades" (~20 years). The decisions follow investigations launched on 18 November 2025; a preliminary view went to both companies on 25 June 2026. The page doesn't list the obligations in detail and doesn't mention fines. ([European Commission](https://digital-strategy.ec.europa.eu/en/news/commission-designates-amazons-and-microsofts-cloud-services-under-digital-markets-act))
- Company reactions and the legal basis were seen only in search snippets (not read), so they are not used on screen.

## 4. Google releases Nano Banana 3
- **[fact]** Google blog, Dec 8, 2026 (DeepMind authors): "our best and most precise image model yet." New: tap, doodle or prompt to isolate one object and edit it; **split any image into layers** (background, objects, text) and fill in what was hidden; recolor with a hex code; restyle text by naming a font; transparent backgrounds. Native **1K and 2K** output, with upscaling "up to 4K and 8K." Every image carries a SynthID watermark and C2PA Content Credentials. Rolling out "starting today" in the Gemini app, Google Search, Flow, the Gemini API (paid tier) and AI Studio. No pricing or speed figures are given. ([Google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/))
- **[community]** HN (350 pts, 187 comments). Comments not read. Vendor claims; no independent testing yet.

## 5. LibreOffice reports record downloads and donations
- **[fact]** The Document Foundation blog, Dec 7, 2026: LibreOffice downloads were "approaching 4 million per month" in July and August, "comfortably exceeded 4.5 million" in September, and "5.5 million in October and November, when they neared 6 million" (**~6 million**). Downloads for Sep–Nov 2026 are up **61.6%** year over year and 45.6% on the previous quarter. Donation transactions topped 18,000 in September, 20,000 in October and 22,000 in November, up **71.4%** year over year. The Foundation credits interest in open source, open standards and digital sovereignty, and says the rise began with the LibreOffice 26.8 announcement. The figures are the Foundation's own; exact monthly counts sit in chart images that weren't read. ([Document Foundation](https://blog.documentfoundation.org/blog/2026/12/07/record-number-of-downloads-and-donations-for-libreoffice/))
- **[community]** HN (268 pts, 69 comments). Comments not read.

## Cut / not used
- Exchange OWA zero-day (CVE-2026-145693): Microsoft disclosed it Dec 6, outside the window; the Dec 7 update is thin. Cut rather than reframe.
- Nvidia board lawsuit: personal and political framing, and no readable major-outlet source in time.
- Alpöge ABC claims (tweet only), Knuth lecture (opinion), Binance bitcoin move and Verizon–Fidium (aggregator-only), Chat Control (politics-first), War Thunder forum shutdown (not tech news), the dead Microsoft URL on a shirt (the author's page has no date or news hook), Cohere Transcribe 2, Linux kernel bugs, Allstate, NYT v. SpaceX, Tesla–SpaceX and Zoom (already in the live Dec 8 edition; not copied).

---
<sub>
Light rigor. Primary sources read: HashiCorp bulletin, European Commission announcement, Google blog, Document Foundation blog, Ivanti CVE records via the CVE API (Ivanti as CNA). Press outlets were not used on screen. Community: HN Algolia API, top stories since the window start (≥150 pts), and top comments on the HashiCorp thread. last30days not run (light mode). Not verified: Ivanti's advisory page (unreadable), whether the Ivanti flaws are exploited, any compromise of HashiCorp releases, Google's capability claims, the LibreOffice monthly counts.
</sub>
