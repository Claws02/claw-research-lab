---
title: "Components watch: Dec 5 – Dec 12, 2026"
date: 2026-12-12
window: 2026-12-05 → 2026-12-12 (first run, 7 days; late finds back to 2026-11-05)
tags: [research-brief, components-watch, electronics, components]
deliverable: weekly components digest (log in components/log.jsonl, table in components/INDEX.md)
rigor: light (trade-press discovery, one primary per part where it rendered, HN for community)
---

# Components watch: Dec 5 – Dec 12

**Pick of the week:** the Orange Pi AIFLY, a 57.5 g vision board with a 10.4 TOPS NPU and stereo camera inputs, built for drones and robots.

7 new parts, 2 late finds. Use cases are **[inference]**: my ideas, not the maker's claims. Specs are **[fact]** when I read them on the maker's own page or datasheet, **[press]** when only trade press says so.

## New this week

**1. Orange Pi AIFLY** · board · orderable
- HiSilicon Hi3403V100: 4x A55, 10.4 TOPS INT8 NPU, 2-lane + 4-lane MIPI CSI for stereo, 4K60 encode, 5.2 W typical, 57.5 g **[press]**
- $154.50 (4GB) or $214.50 (8GB) on AliExpress **[press]**. Only an Ubuntu 22.04 image so far.
- **Use cases [inference]:** companion computer for stereo depth and detection on a 5–7 inch quad · 4K inspection payload that runs a detector on the same board · camera head for a ground robot
- [CNX](https://www.cnx-software.com/2026/12/10/orange-pi-aifly-hi3403v100-ai-vision-sbc-targets-drones-robots-battery-powered-camera-applications/) · maker page didn't load. HiSilicon sourcing may matter for some clients.

**2. Infineon TLV55624-1O** · TMR magnetic switch · orderable
- 7.0 nA typ. at 1.55 V, 1.1–3.6 V, ±1.0 mT operate, 50 mA push-pull out, 1.5 × 1.5 × 0.38 mm **[fact]** ([datasheet](https://www.infineon.com/assets/row/public/documents/30/49/infineon-tlv55624-1o-datasheet-en.pdf))
- Samples at 1.2 Hz, so up to about a second of latency.
- **Use cases [inference]:** wake-on-magnet for a coin-cell sensor node · lid, latch or payload-bay-closed detect in place of a reed switch
- "Available now" per [AAC](https://www.allaboutcircuits.com/news/infineon-spins-low-power-magnetic-switch-health-consumer-designs/) **[press]**

**3. M5Stack Stamp-S3 Mini** · ESP32-S3 module · orderable, $7.25
- 8 MB flash + 8 MB PSRAM, 27 GPIO, 17.6 × 19.1 × 3.3 mm, 2.5 g, IPEX antenna only, 9.18 µA deep sleep **[fact]** ([docs](https://docs.m5stack.com/en/core/Stamp-S3_Mini_DIP))
- **Use cases [inference]:** Wi-Fi/BLE telemetry or MAVLink bridge on a small drone · brain for compact robots that need PSRAM for a camera or display
- [M5Stack store](https://shop.m5stack.com/products/m5stamps3-mini)

**4. Dragon Labs CR-8** · 8-channel coherent SDR · crowdfunding, $650
- 8× R820T2, 8 MHz per channel, 25–1750 MHz, USB 3.0, 10 MHz/1PPS inputs **[press]**. Deliveries planned by April 2027.
- **Use cases [inference]:** direction finding for interference at a flight-test field (900 MHz is in range, 2.4 GHz isn't) · beamforming demos for the RF series
- [Crowd Supply](https://www.crowdsupply.com/dragon-labs/cr-8) · crowdfunding means delivery risk.

**5. Radxa CM-A7** · compute module, CM5 carrier compatible · orderable, $85.19
- Allwinner A733: 2× A76 + 6× A55, 3 TOPS NPU, up to 16 GB LPDDR5, Wi-Fi 6, PCIe Gen3 **[press]**. No second HDMI on CM5 boards.
- **Use cases [inference]:** add an NPU to an existing CM5 carrier with no respin · ROS 2 companion on a ground robot
- [CNX](https://www.cnx-software.com/2026/12/06/radxa-cm-a7-an-allwinner-a733-compute-module-compatible-with-raspberry-pi-cm5-carrier-boards/)

**6. M5Stack CoreP4X** · ESP32-P4 controller with touchscreen · orderable, $59
- 2.64 in 480×480 touch, MIPI CSI, H.264, Ethernet with PoE option, IMU **[press]**
- **Use cases [inference]:** bench HMI for a thrust stand or test rig · small ground-station status screen
- [M5Stack store](https://shop.m5stack.com/products/m5stack-corep4x-dev-kit-with-2-64-inch-display-esp32-p4)

**7. AMD EK-SCU200-G** · Spartan UltraScale+ eval kit · orderable, $2,599, 16-week lead
- XCSU200P **[fact]**; 219K logic cells, 384 DSP, PCIe Gen4 x8, 3 Pi camera connectors, Kria K24 controller **[press]**
- **Use cases [inference]:** multi-camera ingest and preprocessing for vision · learning a post-quantum secure-boot flow, a step up from the DE10-Lite
- [AMD product page](https://www.amd.com/en/products/adaptive-socs-and-fpgas/evaluation-boards/scu200.html)

## Late finds (announced before the window, first covered in it)

**ST VL53LBCA** · direct ToF sensor · announced Nov 24, no availability stated
- 5 mm to over 8 m, 4.0 × 1.8 × 1.0 mm, 25° FoV, I2C/I3C **[fact]** ([data brief](https://www.st.com/resource/en/data_brief/vl53lbca.pdf)); 46–59 mW ranging, 50 µW idle **[press]**
- **Use cases [inference]:** downward rangefinder for altitude hold and landing on a small drone · obstacle bumper ring on a small robot
- [ST release](https://newsroom.st.com/media-center/press-item.html/stmicroelectronics-introduces-vl53lb-its-smallest-time-of-flight-ranging-sensor-p4806.html)

**AMD Versal TR (2VE3358TR, 2VE3558TR, 2VE3858TR)** · tamper-resistant adaptive SoCs · sampling 2H 2027 **[fact]**
- Same resources as the standard Versal AI Edge Gen 2 parts, plus a backside sensor die and glitch detection **[press]**
- **Use cases [inference]:** edge AI boxes where someone can get at the board · start on today's standard part, swap later
- [AMD release](https://newsroom.amd.com/news/amd-advances-built-in-protection-physical-attacks-security-critical-systems/)

## Not logged
- **Microchip AVR SD:** IEC 60730 Class C recognition for parts launched in March 2025. Not a new part.
- **Espressif ESP32-S31:** Linux preview on the dev blog (Dec 10). The chip itself is from March 2026.
- **Skyworks audio DSPs, SECO SMARC IQ8:** outside your fields or not checked.
- **e-peas PMICs (Dec 4):** a day before the window; next run picks it up as a late find.

## Community
Quiet week. On HN, "Linux on the ESP32-S31" had 2 points; no component launch drew discussion. Reddit wasn't checked.

<sub>Sources that ran: All About Circuits (news + MCU), CNX Software, Hackster, Microchip IR, ST data brief, Infineon datasheet, AMD newsroom and product page, M5Stack docs, Espressif dev blog, HN (Algolia, via fetch). Didn't run: /last30days (this session isn't the research environment), RSS sweep (network blocked here), Mouser/DigiKey stock checks (DigiKey page was a stale copy). Electronics Weekly and eeNews pages showed no dates. Status comes from maker pages where marked, otherwise from press. Nothing ordered or contacted.</sub>
