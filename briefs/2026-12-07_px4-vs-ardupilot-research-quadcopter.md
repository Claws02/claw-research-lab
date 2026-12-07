---
title: PX4 vs ArduPilot for a custom research quadcopter
date: 2026-12-07
tags: [research-brief, uav, px4, ardupilot, ros2]
lanes: community (last30days v4.9.0, 90-day window) + primary sources
status: dry run (environment commissioning)
---

# PX4 vs ArduPilot for a custom research quadcopter

**Bottom line:** For a quadcopter whose job is to carry a ROS 2 research stack (companion computer, offboard control, simulation first), **PX4 is the strongest fit**. **ArduPilot is workable**, and it is the better pick when the work is mostly about field reliability and tuning rather than ROS 2 integration. The deciding factors are how ROS 2 connects (PX4 documents uXRCE-DDS as its ROS 2 path; ArduPilot's DDS needs a custom firmware build and an H7-class board) and licensing (BSD-3 vs GPLv3). Both are current and actively maintained: PX4 v1.17.0 and Copter 4.7.3 are the stable releases as of today.

> **Labels:** **[fact]** = confirmed by a primary source (cited). **[community]** = practitioner signal, with its engagement. **[community, unverified]** = nothing primary confirms it, so treat it as a lead, not a finding.
> Priorities were set by the commissioning run, not ranked by Caleb: (1) the decision, (2) ROS 2 / companion integration, (3) simulation, (4) bring-up and tuning, (5) licensing and governance.

---

## 1. The decision, tiered

| Tier | Option | Why |
|---|---|---|
| **Strongest fit** | **PX4 v1.17 + ROS 2 Jazzy + Gazebo Harmonic** | ROS 2 is a documented, first-class path over uXRCE-DDS [fact: [PX4 uXRCE-DDS](https://docs.px4.io/main/en/middleware/uxrce_dds)]. PX4 publishes prebuilt Gazebo Harmonic SITL packages and Jazzy-based ROS 2 images [fact: [PX4 prebuilt SITL](https://docs.px4.io/main/en/simulation/px4_sitl_prebuilt_packages)]. This is the stack research builders are actually posting with [community: r/ROS, 75 / 43 / 32 upvotes]. |
| **Workable** | **ArduPilot Copter 4.7 + AP_DDS** | Native ROS 2 through AP_DDS [fact: [ArduPilot ROS 2 install](https://ardupilot.org/dev/docs/ros2-install.html)], but DDS is **not in the standard build**: you use the Custom Build Server or `--enable-DDS`, and F4/F7 boards don't have the CPU for it [fact: [AP_DDS README](https://github.com/ArduPilot/ardupilot/blob/master/libraries/AP_DDS/README.md), [ROS 2 on Raspberry Pi](https://ardupilot.org/dev/docs/ros2-pi.html)]. The in-flight AutoTune is mature [fact: [Copter AutoTune](https://ardupilot.org/copter/docs/autotune.html)]. |
| **Stretch** | ArduPilot over MAVLink only (MAVROS), with no DDS | Works on any board, but it puts a translation layer between ROS 2 and the flight stack, and that layer is the integration you're trying to study. Pick it only if the board is fixed and F4/F7. |
| **Not realistic** | Betaflight / INAV for this role | No offboard ROS 2 path of the kind a research autonomy stack needs. (From general domain knowledge, not verified this run.) |

**Highest-leverage choice for Caleb:** PX4 + ROS 2. It uses the skills he already has (ROS/robotics, embedded firmware, sensors) directly, and SITL → hardware is the same toolchain, so every simulation hour carries over to the real airframe.

**Timeline honesty:** about 1 weekend to fly the PX4 ROS 2 offboard example in SITL, which is the milestone the community repos treat as "pipeline proven" [community: GitHub issues in `levsah/hivemind-sim`, `SEAME-pt/...ROSRangers`]. Plan on 3–6 weeks of part-time work to a tuned, safely hovering custom airframe under offboard control. That second figure is a judgement call, not something a source states.

---

## 2. ROS 2 and companion-computer integration (priority 1 for a research quad)

**Why it matters:** on a research airframe the autopilot is plumbing. Your own code (estimation, planning, perception) runs on the companion computer, and how cleanly it talks to the flight controller decides how much time goes to research and how much to glue.

### PX4
- **Transport:** a uXRCE-DDS client runs on PX4 and talks to a Micro XRCE-DDS Agent on the companion computer. In SITL the agent defaults to UDP 8888. [fact: [PX4 ROS 2 offboard example](https://docs.px4.io/main/en/ros2/offboard_control), [uXRCE-DDS](https://docs.px4.io/main/en/middleware/uxrce_dds)]
- **Offboard keep-alive:** PX4 requires a continuous ~2 Hz "proof of life" stream (`OffboardControlMode` over ROS 2). The stream must run for at least 1 s before PX4 will arm in, or switch into, offboard mode. If it drops below 2 Hz, PX4 leaves offboard after `COM_OF_LOSS_T`. [fact: [Offboard mode, v1.17](https://docs.px4.io/v1.17/en/flight_modes/offboard)]
  - Over uXRCE-DDS, the *setpoint* topic (e.g. `TrajectorySetpoint`) doesn't have to stream for PX4 to hold position; the heartbeat does. [fact: same page]
  - The official example publishes both messages every 100 ms (10 Hz) and sends about 10 cycles before requesting offboard and arming. [fact: [ROS 2 offboard example](https://docs.px4.io/main/en/ros2/offboard_control)]
- **v1.17 specifics:** Zenoh middleware matured toward `rmw_zenoh` compatibility. `MAV_PROTO_VER` now defaults to 2. The RC 1–8 deadzone was removed. `FORCE_FAILSAFE` was renamed to `TERMINATION`. A later security backport landed on `release/1.17`, so take the newest 1.17.x. [fact: [v1.17 release notes](https://docs.px4.io/main/en/releases/1.17), [GitHub releases](https://github.com/PX4/PX4-Autopilot/releases)]
- **Indoor / GPS-denied:** practitioners use external vision as the primary EKF2 aid for indoor estimation [community: PR `ParsaKhaledi/px4_sim_ros2#22`, "ROS 2 offboard stack for PX4 v1.17"; r/ROS "two cameras do both the seeing and the localizing", 75 upvotes / 7 comments]. **[community, unverified]** as a recipe: this run did not check the EKF2 external-vision parameters against PX4 docs.

### ArduPilot
- **Transport:** AP_DDS (an XRCE-DDS client) on the flight controller, with `micro_ros_agent` on the companion. The UDP port must match `DDS_UDP_PORT` (docs use 2019). [fact: [ArduPilot ROS 2 install](https://ardupilot.org/dev/docs/ros2-install.html), [ROS 2 with SITL](https://ardupilot.org/dev/docs/ros2-sitl.html)]
- **Build gate:** "ROS2 (via DDS) is not part of the standard ArduPilot build." Use the Custom Build Server with MicroXRCE DDS support checked, or `./waf configure --board <board> --enable-DDS`. `DDS_ENABLE` defaults to 1 once DDS is compiled in. [fact: [AP_DDS README](https://github.com/ArduPilot/ardupilot/blob/master/libraries/AP_DDS/README.md), [ROS 2 on Pi](https://ardupilot.org/dev/docs/ros2-pi.html)]
- **Board gate:** F4/F7 boards lack the CPU for DDS. On boards with 2 MB of flash, DDS can push the build over the size limit. [fact for F4/F7: ArduPilot dev docs above; flash limit: **[community, unverified]**, [Discourse](https://discuss.ardupilot.org/t/need-help-for-xrce-dds-with-pixhawk-6c/113270)]
- Copter 4.7.2 added guided-mode acceleration targets, which is useful for offboard controllers. [fact: [Copter 4.7.2 release](https://discuss.ardupilot.org/t/copter-4-7-2-released/145800)]
- DDS on the flight controller reportedly shuts down if the agent doesn't connect within ~10 s of boot. **[community, unverified]** ([Discourse](https://discuss.ardupilot.org/t/mavlink-dds-and-uorb/128456/2))
- Jazzy / Ubuntu 24.04 guides lag behind the Humble-based ones. **[community, unverified]** ([Discourse](https://discuss.ardupilot.org/t/ros2-support-state/101276))

---

## 3. Simulation (SITL)

**Why it matters:** a research quad crashes in simulation hundreds of times before it flies once. A SITL that matches the flight firmware is the cheapest test equipment you'll own.

- **PX4:** official prebuilt Gazebo Harmonic SITL packages. The ROS 2 development images (`px4io/px4-sitl-gazebo-ros2`) are Jazzy-based, and Humble is limited to a standalone toolchain. [fact: [PX4 prebuilt SITL](https://docs.px4.io/main/en/simulation/px4_sitl_prebuilt_packages)]
- **PX4 + Jazzy + Harmonic is the community default** for autonomy projects: GPS-denied flight in the dark, map-free urban flight, CUDA MPPI planners [community: r/ROS project updates, 75 / 43 / 32 upvotes; one commenter questions how much of that write-up is AI-generated, so judge the *stack choice*, not the claims].
- **ArduPilot:** SITL is mature and runs real ArduPilot. Gazebo Harmonic + Jazzy works per community projects, though one needed a fork and temporary workarounds. **[community, unverified]**: this run found no official `ardupilot_gazebo` compatibility statement. Check the repo README before committing.
- Engineering signal: an open PX4 PR adds RPM-based motor-stuck detection plus a `failure motor stuck` SIH test, so a motor that doesn't spin up disarms the vehicle before it flips. [fact: open PR, **not in a release**: [PX4-Autopilot#29436](https://github.com/PX4/PX4-Autopilot/pull/29436)]

---

## 4. Bring-up and tuning

| | PX4 | ArduPilot |
|---|---|---|
| Autotune trigger | From the GCS (QGC) or a MAVLink command, in Altitude mode with sticks centered | Aux switch or flight mode, in flight |
| Duration / flow | About 19–64 s; land and disarm to apply gains (v1.16 flow) | Per-axis twitches; requires reasonable AltHold flight first |
| Knobs | `MC_AT_SYSID_AMP` if system ID fails | `AUTOTUNE_AXES`, `AUTOTUNE_AGGR` |
| Source | [fact: [PX4 MC autotune](https://docs.px4.io/main/en/config/autotune_mc)] | [fact: [Copter AutoTune](https://ardupilot.org/copter/docs/autotune.html)] |

- **ArduPilot 4.7.x before 4.7.3:** upgrade. 4.7.3 fixes the vibration failsafe and is the stable release as of 19 Nov 2026. [fact: [Copter-4.7.3 released](https://discuss.ardupilot.org/t/copter-4-7-3-released/146256)]
- A sub-250 g ArduPilot quad (1403 2750 kv motors, 5" props, ~192 g AUW) "flew great" without autotune and held position in 5–10 kt wind [community: r/diydrones, 52 upvotes / 14 comments]. **[community, unverified]**: a single anecdote.

---

## 5. Licensing and governance

| | PX4 | ArduPilot |
|---|---|---|
| License | BSD 3-Clause [fact: [PX4 README](https://github.com/px4/px4-autopilot)] | GPLv3 (or later) [fact: [ArduPilot license](https://ardupilot.org/dev/docs/license-gplv3.html)] |
| Governance | Hosted by the Dronecode Foundation (a Linux Foundation project) [fact: PX4 README] | Independent ArduPilot project ([ardupilot.org](https://ardupilot.org/)) |
| What it means | Proprietary forks of the firmware are allowed | Distributed modified firmware carries GPL source obligations. ArduPilot states that closed code can run on a companion computer. [fact: license page] |

For a personal research airframe, the license barely matters. It starts to matter the moment firmware changes ship to a client, which is the CLAW consulting case. Get legal advice before relying on either reading commercially.

---

## What practitioners are actually hitting

1. **Pipeline-first milestones:** the standard first goal is flying "PX4's offboard control example: a simulated drone takes off and flies from a ROS 2 node", before any estimator code. It proves PX4 + Gazebo + ROS 2 + the DDS agent are wired correctly [community: GitHub issues `levsah/hivemind-sim#6`, `SEAME-pt/SEA-ME_Team1_ROSRangers#29`].
2. **GPS-denied position hold:** a builder reached stable altitude and position hold with optical flow instead of GPS after "several failed attempts", and credited Reddit help [community: r/diydrones, 761 upvotes / 39 comments]. Firmware not stated. **[community, unverified]**
3. **Depth-only indoor exploration** on sub-250 g airframes is an active hobby frontier [community: r/diydrones, 905 upvotes / 50 comments]. The top comment suggests carrying the drone by hand for the first scan to seed the map.
4. **Safety gotcha on the bench:** commenters called out hand-held testing ("You should be using a stick, while wearing gloves and eye protection") [community: same 761-upvote thread]. Props off for bench work.
5. **SITL ↔ GCS friction:** "ArduPilot SITL mission freezes in QGroundControl" [community: r/ardupilot, 2 upvotes, unanswered]. Low signal; Mission Planner / MAVProxy are ArduPilot's native GCS tools.
6. **Tune-before-you-crash simulators** around real ArduPilot SITL are appearing (an early tester call; commenters push for open source) [community: r/ardupilot, 11 comments].
7. **Version churn:** both projects shipped behaviour-changing point releases this quarter (PX4 parameter renames in 1.17; ArduPilot's vibration-failsafe fix in 4.7.3) [fact: release notes above]. Pin firmware versions in your repo.

---

## Glossary

- **Offboard mode:** PX4 flight mode in which an external computer supplies position, velocity, attitude or rate setpoints. It needs a heartbeat stream.
- **uXRCE-DDS:** micro XRCE-DDS, a lightweight DDS client on the flight controller that bridges uORB topics to ROS 2 through an agent on the companion computer.
- **AP_DDS:** ArduPilot's XRCE-DDS client library. Compile-time optional.
- **SITL / SIH:** Software-In-The-Loop (real firmware against a simulator) / Simulation-In-Hardware (PX4's built-in lightweight physics).
- **EKF2 / EKF3:** the state estimators in PX4 and ArduPilot respectively.
- **Companion computer:** a Linux SBC (Pi, Jetson) running ROS 2 next to the flight controller.
- **GCS:** Ground Control Station: QGroundControl (PX4-native) or Mission Planner / MAVProxy (ArduPilot-native).
- **AUW:** all-up weight.

---

## Action sequence (hands-on first)

| Day | Do | Done when |
|---|---|---|
| Mon 12-08 | Install the PX4 v1.17 Jazzy SITL image; run the Micro XRCE-DDS Agent | `ros2 topic list` shows `/fmu/out/*` |
| Tue 12-09 | Run the PX4 ROS 2 offboard example; change it to fly a square | Square flown in Gazebo; you can explain the heartbeat rule |
| Wed 12-10 | Kill the heartbeat mid-flight; read `COM_OF_LOSS_T` behaviour in the log | Failsafe observed and written up |
| Thu 12-11 | Same square in ArduPilot SITL with `--enable-DDS` | Honest side-by-side notes on friction |
| Fri 12-12 | Pick the flight controller (H7-class keeps both options open); price the airframe | BOM in the vault |
| Sat 12-13 | Bench bring-up, props off: sensors, RC, failsafes | Pre-arm checks pass |
| Sun 12-14 | Write a 1-page "heartbeat and failsafes" explainer (teach-to-learn) | Draft note / content outline |

## Framing language

- "I chose PX4 because ROS 2 is a documented path over uXRCE-DDS, and the SITL image is the same toolchain as the flight hardware, so simulation work transfers directly."
- "On ArduPilot I'd need a custom DDS build on an H7-class board. It's workable, but it's an extra variable in a research setup."
- "BSD vs GPL matters when firmware changes ship to someone else, not for an in-house research airframe."

**CLAW tie-ins:** a PX4 + ROS 2 SITL-to-hardware pipeline is a demonstrable consulting asset (robotics/UAV integration lane) and strong teach-to-learn material (the heartbeat/failsafe explainer). Part 107 covers outdoor test flights.

---

**Next step (offered, not started):** a SITL lab sheet for Tuesday's offboard square, with three planted bugs (missing heartbeat warm-up, wrong NED sign, setpoint frame mismatch) to find and fix.

---
<sub>
Community lane: last30days v4.9.0, default depth, 90-day window (2026-09-08 → 2026-12-07), host-authored plan, 88.8 s. Sources that ran and returned items: Reddit 3 threads (keyless, via the Arctic Shift archive; reddit.com itself returns 403 to this cloud IP, so no live scores or comment pages), YouTube 1, Podcasts 1, HN 1, GitHub 5 (topic search only; per-repo calls blocked in this session), arXiv 10, News RSS 2. Ran with zero results: Digg, Techmeme, Polymarket. Off: X, TikTok, Instagram (no keys or logins, by design). Practitioner items 2–6 also draw on the same-day 30-day run (Reddit 22 threads). Noise filtered by hand: "PX4" also names a Hisense projector (podcast + News RSS hits), and several arXiv / Digg / YouTube items were off-topic. arXiv papers were not cited; none compared the two stacks directly.
Primary lane: PX4 docs (docs.px4.io), PX4 and ArduPilot GitHub, ardupilot.org docs, ArduPilot release announcements, via web search on 2026-12-07.
claw-research-brief skill: loaded. Filename follows this repo's CLAUDE.md convention (`briefs/YYYY-MM-DD_slug.md`) rather than the skill's `CLAW_` prefix.
</sub>
