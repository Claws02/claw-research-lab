---
title: Drone developments, 30-day roundup (Nov 7 to Dec 7, 2026)
date: 2026-12-07
tags: [research-brief, uav, drones, news-roundup, faa, fcc, part-108, drone-delivery]
lanes: community (last30days v4.9.0, 4 default-depth runs, 30-day window) + primary sources
purpose: stay current + content ideas
priority-order: regulation → autonomy/software → hardware → commercial (Claude-ranked; Caleb picked all four, didn't rank)
---

# Drone developments: Nov 7 to Dec 7, 2026

**Bottom line:** The month's story is **regulation lagging the scale-up.** Part 108, the FAA's beyond-visual-line-of-sight (BVLOS) rule, hit its statutory deadline today (Dec 7) still sitting at White House review. Meanwhile delivery companies raised and spent as if it had already passed: Zipline raised $1.5B at a $21.5B valuation and signed Walmart for 300 more sites, Wing put up to $125M into a Fort Worth factory, Uber Eats went live with Zipline, and Wing + DoorDash announced 2027 metros today. The FCC's foreign-drone ban (Covered List) is now a year old and settling into a **conditional-approval-for-onshoring regime**. Builders on the ground feel it as parts anxiety and "keep your DJI as long as you can." On the software side, the most important item for anyone flying PX4/ArduPilot is a paper reporting **105 previously unknown logic flaws** across both stacks.

> **Labels:** **[fact]** = confirmed by a primary source (cited). **[press]** = reported by trade/news outlets, no first-party document found. **[community]** = practitioner signal, with engagement. **[community, unverified]** = nothing confirms it; a lead, not a finding.
> **Employer line:** military and counter-UAS stories made up a large share of what the searches returned (Ukraine/Russia interceptors, swarms, loitering munitions, acquisitions of counter-drone radar firms). They're deliberately left out of this note. Only generic public items that touch civil regulation remain.

---

## 1. Regulation & policy

### Part 108 (BVLOS) missed its Dec 7 statutory deadline
- **Status:** The final rule (RIN 2120-AL82) went to OIRA, the White House's regulatory review office, on **July 10, 2026**, and was still listed as pending review in late November. Nothing has appeared in the Federal Register as of today. [press: [UAV Coach](https://uavcoach.com/part-108-stuck/), [DroneLife, Dec 1](https://dronelife.com/2026/12/01/faa-bvlos-rule-december-7-deadline/), [AvWeb](https://avweb.com/?p=400824)] The FAA said in September it "hoped" to publish before end of 2026. [press]
- **Why it matters:** until it publishes *and takes effect*, every BVLOS operation still runs on Part 107 waivers, exemptions, or Part 135 (the route Amazon Prime Air uses). Publication probably won't mean flying the next day, because the final rule will carry its own effective date. [press]
- **Background:** the proposed rule (NPRM) was published Aug 7, 2025 and drew 3,000+ comments. The main industry objection was using population density as the primary risk driver. [press: [DLA Piper](https://www.dlapiper.com/en-us/insights/publications/2025/08/faa-proposes-comprehensive-bvlos-uas-regulatory-framework)]
- **Community read:** On HN, people ask whether delivery is opt-in and whether there's a live map of Remote ID beacons. [community: HN, Amazon-crash thread, 32 pts / 15 comments] One commenter calls today's waiver regime "PART 103". That's wrong: Part 103 covers ultralights, and the waiver regime is Part 107. [community, corrected]

### Tulsa SAFE-T: first FAA-accepted citywide drone airspace system
- **What:** On Dec 2 the FAA accepted Tulsa's SAFE-T, a citywide network of ground sensors and aircraft tracking built to support BVLOS across the metro. Tulsa Fire Department was the "champion operator" and can now expand drone-as-first-responder flights metro-wide. [press: [DroneXL](https://dronexl.co/2026/12/03/faa-accepts-tulsa-safe-t-citywide-drone-airspace-part-108/), [Commercial UAV News](https://www.commercialuavnews.com/faa-approves-tulsa-safe-t-citywide-drone-airspace-awareness-system), [Interesting Engineering](https://interestingengineering.com/innovation/faa-accepts-tulsa-drone-airspace-awareness-system)]
- **Caveat:** no one has published *what form* the acceptance took (letter, finding, waiver basis). Acceptance for safety purposes is not authorization of any specific flight. [press: DroneXL]
- **Why it matters:** this is the infrastructure model that lets a city do BVLOS before Part 108 arrives. Expect other cities to copy it.

### FCC Covered List: one year in, it's an onshoring regime
- **Baseline [fact]:** On Dec 22, 2025, the FCC added **all foreign-produced UAS and UAS critical components** to the Covered List. That means no new equipment authorizations, so no new foreign models can be imported or sold. The "critical components" are data links, comms, flight controllers, ground stations/controllers, navigation, sensors/cameras, batteries/BMS, and **motors**. [fact: [FCC DA 25-1086](https://docs.fcc.gov/public/attachments/DA-25-1086A1.pdf), [FCC UAS FAQ](https://www.fcc.gov/covered-list-faqs-uas-and-uas-critical-components)]
- **Existing models stay legal [fact]:** additions to the list "do not prohibit the import, sale, or use of any existing device models the FCC previously authorized." [fact: [FCC UAS FAQ](https://www.fcc.gov/covered-list-faqs-uas-and-uas-critical-components)]
- **Conditional approvals no longer expire Dec 31, 2026 [fact]:** DA 26-761 (July 21, 2026) removed that end date. Approvals now last as long as the company sticks to its **onshoring plan**, and a breach puts the product back on the list. The same order moved the Blue UAS / Buy American exemption to **Jan 1, 2028**. [fact: [FCC DA 26-761](https://docs.fcc.gov/public/attachments/DA-26-761A1.pdf)] *Note: some trade press reported this as December news. It's from July.*
- **New this month:** the FCC announced 5 more conditional approvals on Nov 20 (71 companies cleared across drones, routers and robots) [fact: [FCC conditional approvals](https://docs.fcc.gov/public/attachments/DOC-427346A1.pdf)], and 2 more drone models on Dec 2 [press: [DroneLife, Dec 7](https://dronelife.com/2026/12/07/fcc-drone-exemptions-xcraft-onshoring/)]. None of them are DJI or Autel. [press]
- **Still pending:** DA 26-758 (July 2026) proposes halting sales of *previously authorized* "military-grade" drones: 55 lb+, thermal- or LiDAR-equipped, or swarm-capable. This is the one that could reach drones already on shelves. [press: [UAV Coach DJI ban explainer](https://uavcoach.com/dji-ban/)] DJI's Ninth Circuit challenge is paused pending FCC action on DJI's administrative petition. [press: [Iowa State CALT](https://www.calt.iastate.edu/post/foreign-made-uas-stay-fcc-covered-list-dji-and-autel-challenges-proceed)]

### Other regulatory threads
- **Critical-infrastructure flight restrictions:** an FAA NPRM from May 2026 would let fixed-site owners apply for no-fly restrictions over their facilities. Comments closed July 6. No final rule found. [fact: [FAA fact sheet](https://www.faa.gov/newsroom/fact-sheets/2026-Restricting-Drones-Critical-Infrastructure.pdf)]
- **Enforcement:** the FAA's DETER program (April 2026) fast-tracks minor drone violations. [fact: [FAA](https://faa.gov/newsroom/faa-launches-new-program-accelerate-enforcement-drone-violations)]
- **Local pushback, close to home:** **Westborough, MA** voted 510–13 for a bylaw banning commercial drone launch pads and drop zones, aimed at Amazon's planned hub. The bylaw needs state review, and town power is limited because airspace is federal. Amazon's rep: "There is no opting out of drones flying over your property." [press: [Boston.com](https://www.boston.com/news/local-news/2026/11/19/jeff-bezos-said-drone-delivery-will-happen-this-mass-town-said-not-here/), [Boston Globe](https://www.bostonglobe.com/2026/10/14/business/amazon-drone-delivery-westborough-pushback-faa/), [NYT via HN](https://www.nytimes.com/2026/11/18/us/politics/amazon-delivery-drones-massachusetts.html)] Whether Amazon withdrew is **unverified**: a DroneXL URL implies it did, but no text confirms it.

---

## 2. Autonomy & software

### 105 logic flaws found in PX4 and ArduPilot
- **What:** "Mission (Im)Possible" (arXiv 2610.19566) describes IMF, a multi-agent system that combines static analysis, dynamic execution and log analysis. It reports **105 previously unknown logic flaws** across PX4 and ArduPilot: mission interruptions that fail, invalid actions accepted, entry into restricted areas. One example: a PX4 mission item with a forced-disarm value is accepted, then silently downgraded to an ordinary disarm. [fact: [arXiv 2610.19566](https://arxiv.org/pdf/2610.19566)]
- **Caveat:** submitted Oct 14, a little before this window. The engine's arXiv lane surfaced it. I read the abstract and excerpts, not the full PDF.
- **Why it matters to you:** these bugs don't crash anything, so ordinary testing misses them. It's a strong case for SITL fuzzing of mission logic, and it pairs naturally with your PX4 brief.

### Release state (no new majors this month)
- **PX4 v1.17.0** is current stable (tagged May 13, 2026). It added Altitude Cruise mode, better Zenoh/rmw_zenoh compatibility, three new INS driver families, and an experimental neural-network control path. Breaking changes: `PWM_*_TRIM` became `PWM_*_CENTER`, and MAVLink v1 is opt-in only. v1.18 is in alpha. [fact: [PX4 v1.17 release notes](https://docs.px4.io/main/en/releases/1.17.html), [GitHub releases](https://github.com/PX4/PX4-Autopilot/releases)]
- **ArduPilot Copter 4.7.x** is the current line: 4.7.3 per this morning's PX4/ArduPilot brief, which I didn't re-check this run. No 4.8 beta found. An October dev call decided to disable coordinated turns by default in a coming point release, to fix a loiter-braking complaint. [fact: [ArduPilot dev call, Oct 12](https://discuss.ardupilot.org/t/dev-call-oct-12-2026/145788)]

### Research and open tools the searches surfaced
- **aerial-autonomy-stack:** a ROS 2 framework that's autopilot-agnostic and runs faster than real time, for simulating and deploying perception-based drones. [community: arXiv]
- **SwarmNxt:** an open-source hardware/software platform for agile aerial swarms. [community: arXiv]
- **PteroSim:** a UAV simulator built on Unreal Engine 5 + JSBSim that runs real autopilot firmware. [community: HN and r/diydrones]
- **Indoor mapping with depth sensors only:** a sub-250 g drone exploring and mapping a home. [community: r/diydrones, 905 upvotes]
- **"I gave Claude a $100 drone and some instructions":** the biggest HN drone post of the month. [community: HN, 327 pts / 123 comments] Top comment: "It's nice to see a 2026 take on decade old DARPA challenges." It's a strong content hook: LLM-driven drone control is becoming a hobbyist genre.

---

## 3. Hardware & products

- **Ring Drone Cam (Amazon):** a $249.99 indoor autonomous security drone that flies scheduled or on-demand patrols. Target ship date is **Jan 27, 2027, pending FCC authorization**. It's the same product as the Always Home Cam promised in 2020, which never shipped. There's also a $999.99 Ring Rover Cam ground robot for businesses (Dec 16). [press: [Axios](https://axios.com/2026/11/10/amazon-ring-security-drone-robot), [IEEE Spectrum](https://spectrum.ieee.org/ring-indoor-security-drone), [PetaPixel](https://petapixel.com/2026/11/10/rings-ai-powered-drone-automatically-patrols-inside-your-home/)] HN's verdict headline: "not compatible with privacy." [community: HN]
- **DJI Matrice 5T (Nov 5):** an enterprise thermal drone with LiDAR, mmWave radar, a 1K thermal camera, IP55, 59 min flight time and 40 km O4 Enterprise transmission. **No FCC authorization, no US availability.** [fact: [DJI announcement](https://enterprise.dji.com/news/detail/matrice-5t-release); press: [UAV Coach](https://uavcoach.com/dji-matrice-5t/)]
- **DJI Neo 3:** not announced. Early-December leaks suggest roughly €600 (tilde figures from one leaker) and a 1/1.1" square sensor. No FCC grant, so it's unlikely to be sold in the US through DJI. [press: [DroneXL](https://dronexl.co/2026/12/03/dji-neo-3-price-leak-600-euros-neo-2/), [Notebookcheck](https://notebookcheck.net/DJI-Neo-3-Pricing-for-new-compact-drone-leaks-with-Fly-More-and-Motion-Fly-Combos-mooted.1467998.0.html)]
- **DJI end of service:** 11 legacy products (Inspire 2, X4S/X5S, CrystalSky, original Smart Controller, first DJI Goggles…) lost support Dec 1. The Phantom 4 RTK follows Dec 31. [press: [DroneXL](https://dronexl.co/2026/11/25/dji-inspire-2-end-of-service-december-1-phantom-4-rtk/)] Consumer firmware for 8 drones shipped Nov 13; some updates reset RTH altitude, so check settings after updating. [press: [Heliguy](https://www.heliguy.com/blogs/posts/dji-firmware-updates-november-2026/)]
- **Skydio:** no November launch. The F10 fixed-wing and MegaDock (September) and the full lineup joining the Blue UAS list (July) are the latest. [fact: [Skydio](https://www.skydio.com/blog/skydio-blue-uas-cleared-list-2026)]
- **FPV ecosystem:** the hacked-goggle scene (Visor, Halo), "analog more popular than ever?", Caddx Nexus and DJI O4 Pro setup with Betaflight 2026.06 are the current talking points. [community: YouTube, Mads Tech, Dec 7] Open-source builds are thriving: an open 4" long-range frame (439 upvotes), a folding 3" with a single 18650 (415), and a 3D-printed budget 3" built on the open-source Jeno frame. [community: r/diydrones]

---

## 4. Commercial ops & industry

| Date | Development | Confidence |
|---|---|---|
| Nov 5 | **Zipline raises $1.5B at $21.5B post-money**. Walmart signs a multi-year deal for **300 new sites** (up from 21 active). No metros or schedule named. | [press: [DroneXL](https://dronexl.co/2026/11/05/zipline-1-5-billion-raise-walmart-300-sites/), [DroneDJ](https://dronedj.com/2026/11/09/zipline-drone-delivery-funding-valuation/), [TechCrunch](https://techcrunch.com/?p=3185425)] |
| Nov 6 | **Wing: up to $125M over 2 years** on US manufacturing. A 15,000 sq ft Fort Worth plant for its next-gen aircraft, rated for "tens of thousands" a year, up to 100 jobs. | [press: [Dallas Innovates](https://dallasinnovates.com/alphabets-wing-flies-into-fort-worth-with-drone-factory/), [Manufacturing.net](https://www.manufacturing.net/aerospace/news/22978135/googleowned-drone-maker-wing-to-build-manufacturing-plant-in-texas)] |
| Nov 17 | **Uber Eats × Zipline live** in Spring, TX (Houston). Up to 8 lb, 8am–10pm, tethered pod drop, no tipping, no extra fee. Dallas next. The target is 1M Uber Eats drone deliveries a day by end of 2029. | [press: [The Next Web](https://thenextweb.com/news/zipline-uber-eats-drone-delivery-houston-launch), [ABC13](https://abc13.com/story/what-know-uber-eat-new-drone-delivery-service/20048048/)] |
| Nov 20 | **Amazon MK30 crash**, Huntington Woods, MI. It clipped a fiber cable on takeoff, hit a garage and tangled in power lines. No injuries. FAA investigating; NTSB weighing its own probe. | [fact: FAA preliminary notice, as reported by [CNBC](https://www.cnbc.com/2026/11/23/amazon-drone-crash-michigan-faa-investigation.html), [Gizmodo](https://gizmodo.com/amazons-seven-minute-shampoo-drone-delivery-ends-in-a-federal-investigation-2000845395)] |
| Dec 2 | **Tulsa SAFE-T** accepted (see §1). Manna has done ~5,000 Tulsa orders since August and opened a 4th base. | [press: DroneXL, [DroneLife news](https://dronelife.com/news/)] |
| Dec 2 | **Flock Safety** cuts 28% of staff and spins its drone line out as its own brand (Aerodome), calling drones its fastest-growing product. | [press: [DroneLife news](https://dronelife.com/news/)] |
| Dec 7 | **Wing + DoorDash 2027:** 50 communities across 10 metros, adding 7 new ones (Houston, Cincinnati, Detroit, Kansas City, Orlando, Phoenix, Philadelphia). | [press, same day: [DroneLife](https://dronelife.com/2026/12/07/wing-and-doordash-plan-2027-drone-delivery-expansion-across-10-u-s-metros), [The Verge](https://www.theverge.com/tech/1051170/wing-doordash-drone-delivery-expansion-2027-cities), TechCrunch]. Don't confuse with Wing + **Walmart**'s separate 7-market plan from June. [fact: [Wing](https://wing.com/news/wing-and-walmart-seven-new-markets-drone-delivery)] |

- **Amazon Prime Air footprint:** 7 states, with a stated goal of ~500 US cities and towns by end of 2026 and 500M packages a year by 2030. It operates under Part 135. [fact: [Amazon](https://www.aboutamazon.com/news/transportation/amazon-prime-air-drone-delivery-expansion)] With 25 days left in the year, the 500-city goal looks out of reach. [inference]
- **Enterprise ops:** the community conversation is almost all about **replacing DJI in mapping and inspection fleets** (see below) and drone-vs-ground-crew economics for transmission-line inspection. [community: r/UAVmapping]

---

## What practitioners are actually hitting

1. **"Keep your DJI as long as you can."** In a thread asking for Blue UAS / NDAA-compliant mapping drones, the top answer:
   > "If you don't have to get an NDAA compliant drone, never buy anything but DJI and Autel. Don't think anymore about it." 🟠 u/SkiBleu on r/UAVmapping · 17 upvotes

   > "If you can keep DJI do it. I am ready to beat the skydio rep with the POS drone that he sold me." 🟠 u/Brapted on r/UAVmapping · 12 upvotes

   Its claim that Skydios are "about 40% functional compared to a [DJI]" is **[community, unverified]**: it's one person's opinion, and no benchmark backs it.
2. **Grey-market enterprise DJI.** Pilots buying Matrice 4T/4E through eBay (two 4Ts for just under $6,000) and arguing about warranty risk versus authorized dealers. There's a "BUYER BEWARE" thread on one US reseller. [community: r/UAVmapping]
3. **Are motors and ESCs "banned"?** r/Multicopter builders are "switching to US motors after the FCC rule." The top reply says the FCC "doesn't have jurisdiction over non-emitters" (19 upvotes). **[fact, partly]:** the FCC's own FAQ says generic batteries "and similar components" probably never needed equipment authorization and don't newly need it. But motors *are* named critical components, and any company seeking a conditional approval must have an onshoring plan for **all** critical components, including non-RF ones. [fact: [FCC UAS FAQ](https://www.fcc.gov/covered-list-faqs-uas-and-uas-critical-components)] Practical read for hobbyists: buying parts already on the market is fine. The pressure lands on manufacturers' supply chains. [inference]
4. **Flight-controller availability jitters.** "Wait, you can still buy speedybee FCs?" (21 upvotes), and the reply that what's sold may be copies. [community, unverified: r/diydrones]
5. **Prop strikes on bench tests.** A first-flight post titled "I nearly lost two fingers" drew "You should be using a stick, while wearing gloves and eye protection" (36 upvotes) and "You must not like your fingers" (116). Props-off bring-up keeps getting relearned the hard way. [community: r/diydrones] **[safety flag]**
6. **Delivery-drone obstacle maps miss cables.** The Amazon crash is the third reported cable-strike-type incident (Waco, Richardson, Huntington Woods). Static obstacle maps don't capture dense fiber and service drops. [press: coverage of the Michigan crash] This is a concrete perception problem worth teaching.
7. **AI-assisted builds draw skepticism.** "AI slop graphics like this are an immediate no thanks from me" (26 upvotes), and an apparently AI-drawn airframe got its aileron geometry picked apart (34 upvotes). [community: r/UAVmapping, r/diydrones]

---

## Content angles (stay current + teach-to-learn)

| Angle | Why it works now | Format |
|---|---|---|
| **"Part 108 missed its deadline. What that actually changes"** | Today's news. Explain waiver vs exemption vs Part 135 vs Part 108 | 10-question episode |
| **Why the Amazon drone hit a cable** | Concrete perception lesson: static maps, thin-obstacle detection (the Matrice 5T's LiDAR markets exactly this) | Animated teardown |
| **The FCC "drone ban" in one diagram** | Covered List → existing models → conditional approval → onshoring. Lots of community confusion to clear up | Explainer + flowchart |
| **105 autopilot logic bugs: how mission fuzzing works** | Ties to your PX4 stack; SITL demo-able | Lab + write-up |
| **Westborough vs Amazon** | Local (Boston area), federal-vs-local airspace preemption | Short explainer |

---

## Glossary
- **BVLOS:** beyond visual line of sight. Flying farther than the pilot can see the aircraft.
- **Part 107 / 108 / 135:** FAA rules for small commercial drones / the pending BVLOS rule / air-carrier certification (used for delivery today).
- **OIRA:** Office of Information and Regulatory Affairs, the White House office that reviews major rules before publication.
- **NPRM:** Notice of Proposed Rulemaking, the draft rule that's open for comment.
- **FCC Covered List:** equipment judged a national-security risk. Covered gear can't get new FCC equipment authorization.
- **Conditional Approval:** an FCC/DoW carve-out that lets a covered product be authorized while the company follows an onshoring plan.
- **Blue UAS:** the Defense Department's cleared list of drones and components. Currently exempt from the Covered List until Jan 1, 2028.
- **NDAA-compliant:** meets the National Defense Authorization Act's restrictions on Chinese components, which government buyers require.
- **Remote ID:** a broadcast "digital license plate" most registered drones must emit.
- **DFR:** drone as first responder.
- **SITL:** software in the loop. Real autopilot firmware running against a simulator.

## Action sequence (week of Dec 8)

| Day | Do | Done when |
|---|---|---|
| Mon 12-08 | Check the Federal Register and reginfo.gov for Part 108 (RIN 2120-AL82) | Status line updated in this note |
| Tue 12-09 | Read FCC DA 26-761 and the UAS FAQ end to end | One-page Covered List flowchart in the vault |
| Wed 12-10 | Read the full "Mission (Im)Possible" paper; pick 2 PX4 flaws to reproduce | Repro plan written |
| Thu 12-11 | Reproduce one flaw in PX4 v1.17 SITL | Screenshot + log in the vault |
| Fri 12-12 | Draft the "Part 108 missed its deadline" 10-question episode outline | Outline done |
| Weekend | Re-run this roundup with the narrower prompts below | Second brief, compared against this one |

**Next step (offered, not started):** turn §1 into a 10-question episode script on Part 108 + the FCC Covered List, with the flowchart as the visual.

---

## Research log and prompt review

**What actually ran:**
1. Scoping: 4 questions. Caleb picked all four sub-areas, a 30-day window, and "you decide" for format and ranking.
2. **Environment repair:** arXiv, Digg, Techmeme and News RSS were missing at session start. The installer's npm `latest` (0.1.27) ships without its build output. Pinned to 0.1.26 in `setup/cloud-setup.sh`; all four now install. **Re-paste the setup script into the environment settings** or new sessions will lose these sources again.
3. Community lane: 4 last30days runs (default depth, host-written plans, 30-day window), ~8 minutes total, all exit 0:

| Run | Items | Signal quality |
|---|---|---|
| Regulation | 30 (7 sources) | **Good.** News RSS + r/UAVmapping carried it |
| Autonomy/software | 43 (7 sources) | **Mixed.** r/diydrones was great; HN was polluted by "autonomous AI" stories; arXiv was useful |
| Hardware | 47 (8 sources) | **Weak.** Most hits were FPV-in-video-game mods (GTA VI, RDR2) and off-topic YouTube; real product news came from the primary lane |
| Commercial | 39 (8 sources) | **Good** on delivery (HN, Digg, News RSS); thin on enterprise ops |

4. Primary lane: ~30 web searches against FCC docs, FAA, DJI, Skydio, PX4/ArduPilot, arXiv, and company/press coverage.

**Was "latest news with drones, all developments" a good prompt?** It works as a starting point, not as a reusable research prompt. What broke:
- **"Drones" is an engine keyword trap.** Bare hardware queries pulled gaming and military content. The engine ranks by engagement, and those are the loudest drone posts.
- **"All developments" has no stopping rule.** There was no way to say what to leave out, so defense content had to be filtered by hand to respect the employer line.
- **No decision attached.** "Stay current + content" (from scoping) is what made the content-angles table possible.

**Better prompts for next time** (one sub-area per run, named entities, explicit exclusions):
- `Research US drone regulation, last 30 days. Priorities: 1) Part 108 BVLOS status, 2) FCC Covered List / conditional approvals, 3) local delivery pushback. Exclude military. Deliverable: Obsidian brief, content angles.`
- `Research drone delivery industry, last 30 days: Zipline, Wing, Amazon Prime Air, Manna, Flytrex. Funding, launches, incidents.`
- `Research open-source drone autonomy, last 30 days: PX4, ArduPilot, ROS 2 aerial stacks, arXiv UAV autonomy papers. Releases, bugs, practitioner pain points.`
- `Research consumer and enterprise drone hardware launches, last 30 days: DJI, Skydio, Autel, Ring, FPV video systems (O4, Walksnail, HDZero). Exclude games and military.`

For a recurring monthly version, keep those four as fixed templates and add `--days=30`.

---
<sub>
Community lane: last30days v4.9.0, default depth, 30-day window (2026-11-07 → 2026-12-07), 4 host-authored plans, 90 / 122 / 126 / 131 s. Totals across runs. Reddit 46 threads (keyless; came with scores this time), HN 36 stories, YouTube 25 videos (partial: yt-dlp format errors and bot-checks; 3/25 with transcripts), Podcasts 3, GitHub 12 (topic search only; mostly off-topic game repos), arXiv 11, News RSS 18, Digg 7, Techmeme 1. Ran with zero results: Polymarket. Errored by design: TikTok, Instagram (no keys; no short-form URLs passed). Off: X, Bluesky and other key/login sources. Noise filtered by hand: video-game FPV mods, unrelated YouTube (sports, Nvidia hearing), HN "autonomous AI" security stories, and all military / counter-UAS items (employer line). Raw files: ~/Documents/Last30Days/{drone-regulation,drone-autonomy-software,drone-hardware,commercial-drone-industry}-raw-v3.md (session-local, not in repo).
Primary lane: FCC (DA 25-1086, DA 26-761, UAS FAQ, conditional-approval notices), FAA newsroom and fact sheets, DJI Enterprise, Skydio, Wing, Amazon, PX4 docs/GitHub, ArduPilot forum, arXiv, plus trade/news press via web search on 2026-12-07. Items marked [press] had no first-party document found. Search indexes lag same-day news, so the Dec 7 items rest on press only.
Not verified: Part 108 status via reginfo.gov directly; Westborough outcome; DoorDash/Wing first-party release; full text of arXiv 2610.19566.
</sub>
