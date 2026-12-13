---
title: "What's new in tech: last 48 hours (Thu Dec 10 – Sat Dec 12, 2026) — TEST"
date: 2026-12-12
window: 2026-12-10 07:00 ET → 2026-12-12 07:00 ET (widened from 24 h to 48 h; only 2 stories in the 24 h window had a readable source)
tags: [research-brief, daily-roundup, tech-news, content, test]
deliverable: TEST edition for the 15-minute daily voiceover plan (videos/2026-12-12_tech-48h-roundup-test/)
rigor: light (news scan + one primary per story where one exists)
---

# What's new in tech: last 48 hours (TEST)

> **Window stamp (say on camera):** "The last 48 hours, Thursday morning to Saturday morning."

> Built by hand in a chat thread to test the daily 15-minute voiceover plan. Not a scheduled run; not for publishing.

## 1. Microsoft's emergency fix for an exploited IIS bug
- **[fact]** Microsoft MSRC customer guidance, Dec 10: **CVE-2026-105519** in IIS, rated **Critical**; "we are aware of active exploitation." An unauthenticated attacker can bypass access restrictions in apps that use ASP.NET Forms authentication or URL-based authorization; denial of service is possible regardless of auth method. Impact depends on configuration: information exposure, protected functionality, DoS or remote code execution. Out-of-band cumulative update released **Dec 10** (includes the Dec 8 Patch Tuesday Windows update). Also install the Dec 8 .NET Framework update for **CVE-2026-142748** (separate). Restart each server; restarting IIS or recycling app pools is not enough. WAF is interim only. If compromise is suspected, rotate ASP.NET machine keys, but that doesn't replace the update. ([MSRC](https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519))
- **[press]** Help Net Security, Dec 11: CVSS **8.1**; CISA added it to the KEV catalog Thursday with a deadline of **December 13** (Dec 13) for US federal civilian agencies. Censys counts about 2 million IIS hosts, about 72,000 showing a Forms login (not confirmed vulnerable). ([Help Net Security](https://helpnetsecurity.com/2026/12/11/microsoft-iis-cve-2026-105519-exploitation))
- The CISA KEV entry itself wasn't opened; the deadline is as Help Net reports it.

## 2. GitHub: May breach reached about 4,300 internal repos
- **[fact]** GitHub blog update, Dec 10: the attacker copied "approximately **4,300** GitHub-internal repositories" (May figure: about **3,800**). Entry: a malicious Nx Console VS Code extension (nrwl.angular-console **v18.95.0**) harvested a GitHub CLI OAuth token from an employee laptop on May 18. Workflows printing secrets ran in **11** internal repositories. One copied repo held the GitHub Enterprise Server update-signing private key; GitHub rotated it. "We found no evidence that the attacker accessed data in customer enterprises, organizations, or repositories" (customer repos accessed: **0** found). Some customer-provided info sat in internal repos; affected enterprise customers were notified Dec 10. Most customers need no action; Nx Console users should confirm v18.95.0 was never installed and, if it was, rotate credentials on that machine. ([GitHub blog](https://blog.github.com/security/update-on-the-may-2026-github-security-incident/))
- **[press]** BleepingComputer, Dec 11: same figures; links the GitHub update. ([BleepingComputer](https://bleepingcomputer.com/news/security/github-says-hackers-breached-4-300-internal-repos-in-may-incident))
- On screen "4,300 … 4,000 repos" in the closing line rounds 4,300 down to "four thousand" (spoken, no digits).

## 3. OpenAI releases GPT-6.3 Astra
- **[press]** MacRumors, Dec 11: GPT-**6.3** Astra rolling out in ChatGPT and Codex for Plus, Pro, Business, Edu and Enterprise. API pricing unchanged from GPT-**6.2** Astra: **$8** per million input tokens, **$40** per million output. Plus, Pro and Business get **3x** the usage. New persistent mode "can work for hours, or sometimes more than a day." Native audio and video understanding. OpenAI says it beats Claude Fable 5.2 and Gemini 4 Neon on most coding and professional-work benchmarks (vendor claims). ([MacRumors](https://www.macrumors.com/2026/12/11/openai-gpt-6-3-astra/))
- **[press]** OpenAI developer forum announcement (Dec 11; author's staff status not shown): model ID `gpt-6.3-astra`, 25% faster API serving, Terminal-Bench 4.1 67.3% (vendor-reported). Links OpenAI's own announcement, which wasn't opened. ([OpenAI community](https://community.openai.com/t/introducing-gpt-6-3-astra-with-stronger-coding-native-audio-and-video-understanding-and-persistent-mode/1429732))
- CNBC's story (Dec 11) refused the fetch.

## 4. RISC-V ISA manuals approved as ISO/IEC standards
- **[fact]** RISC-V International, Dec 11: ISO/IEC JTC 1 ratified the RISC-V ISA Manuals, Volume I (Unprivileged) and Volume II (Privileged), as International Standards **ISO/IEC 26791-1** and **26791-2** (parts 1 and 2). Both ballots "approved **100%**" with no comments. They "will soon be published." RISC-V International says RISC-V "is now the only ISA ratified as an international standard" (its claim, not checked). ([RISC-V International](https://riscv.org/blog/riscv-isa-iso-iec-26791-international-standard))

## Cut / not used
- Maryland unemployment-portal cyberattacks (AP: at least 17 states): the attacks and outages began before the window (Dec 4–9), and the reported Dec 11 state-of-emergency declaration couldn't be read from a primary or open outlet (NYT blocked; the governor's site search failed).
- Karman Industries $320M Series B (Bloomberg, robots-blocked; only aggregators readable). Ryanair/APEXX breach (Reuters blocked). OpenAI's Shanghai subsidiary (registered in October). Android Auto redesign (no Google source; rollout unconfirmed). OpenAI Q4 revenue miss (WSJ paywall).

---
<sub>
Light rigor, TEST run. Primary sources read: Microsoft MSRC guidance, GitHub blog update, RISC-V International post. Press: Help Net Security, BleepingComputer, MacRumors, OpenAI developer forum. HN: not reachable from this session (the network proxy refused hn.algolia.com), so no community lane. last30days not run. Not verified: the CISA KEV entry, OpenAI's own announcement and benchmarks, RISC-V's "only ISA" claim.
</sub>
