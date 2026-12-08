# Verification [TEST BUILD]

## Checked directly
| Item | How |
|---|---|
| HashiCorp: activity identified Dec 5, bulletin Dec 7, release restrictions, 5 IOCs (3 IPs + 2 domains), customer advice, "no evidence" releases compromised | HashiCorp bulletin HCSEC-2026-64, fetched in full |
| Ivanti ITSM CVE-2026-126124: CWE-502, remote unauthenticated RCE, CVSS 10.0, unaffected 2026.3.1.3 and Nov 2026 Security Patch on 2025.3 to 2026.2 | Ivanti's CVE record (CNA) via the CVE API, fetched |
| Ivanti VTM CVE-2026-141275: missing authentication, admin bypass, fixed 22.9R7 | Ivanti's CVE record via the CVE API, description read |
| EU cloud gatekeepers: AWS and Azure designated Dec 8, six months to comply, "largest cloud providers in the EU", "nearly two decades" | European Commission announcement page, fetched in full. Legal basis, obligations and company reactions not on the page and not used |
| Nano Banana 3: layers, 1K/2K native with 4K/8K upscaling, SynthID + C2PA, rollout surfaces | Google blog, fetched in full. Capabilities are vendor claims |
| LibreOffice: ~6 million monthly peak, +61.6% and +71.4% year over year, 26.8 as the stated turning point | Document Foundation blog, fetched in full. Foundation's own figures; chart images not read |
| HN engagement (HashiCorp 678, Nano Banana 3 350, LibreOffice 268) | HN Algolia API, live Dec 8 |

## Press only (spot-check before filming)
- None on screen. No story relies on press alone.

## Not verified
- Whether the Ivanti flaws are exploited: the CVE record is silent and Ivanti's advisory page was unreadable (error page)
- Whether any HashiCorp credential or release was compromised: HashiCorp says the investigation is ongoing
- Google's capability claims (no independent testing)
- LibreOffice's exact monthly counts (only in chart images)
- HN comments on the Nano Banana 3 and LibreOffice threads (not read)
- Audio: silent render, VO not recorded
