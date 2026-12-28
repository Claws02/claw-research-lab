---
title: "Components watch: Dec 12 – Dec 28, 2026"
date: 2026-12-28
window: 2026-12-12 → 2026-12-28 (catch-up of the Dec 21 and Dec 28 runs; late finds back to 2026-11-12)
tags: [research-brief, components-watch, electronics, components]
deliverable: weekly components digest (log in components/log.jsonl, table in components/INDEX.md)
rigor: light (trade-press discovery, one maker or seller page per part where it rendered)
---

# Components watch: Dec 12 – Dec 28

**Pick of the week:** the Synaptics SYN4780, a dual-band L1/L5 GNSS receiver in a 2.0 × 2.2 mm package that tracks L1 on as little as 2.5 mW. It's announced only: no samples or price yet.

6 new parts, 3 late finds, 0 status changes, 0 repriced. This run covers two weeks because the Dec 21 run couldn't save. Use cases are **[inference]**: my ideas, not the maker's claims. Specs are **[fact]** when I read them on the maker's or seller's own page, **[press]** when only trade press says so.

## New this week

**1. Synaptics SYN4780** · GNSS receiver IC · announced Dec 15, price unknown
- L1 + L5 with integrated LNAs; GPS, GLONASS, Galileo, BeiDou, NavIC, QZSS, SBAS; 2.5 mW L1 tracking; 2.0 × 2.2 mm 24-pin eWLB; SPI up to 50 MHz or UART **[fact]**
- Synaptics claims about 30% lower 95th-percentile error in dense cities than the SYN4778.
- **Use cases [inference]:** GNSS for a small drone or rover flying near buildings, where L5 cuts multipath · low-power position logger on a coin-cell budget
- [Synaptics release](https://www.synaptics.com/company/news/synaptics-brings-dual-frequency-location-positioning-to-wearables-with-ultra-low-power-consumption-and-a-compact-footprint)

**2. Seeed XIAO CH32X035** · RISC-V USB-C board · orderable (pre-order), $1.00 at Seeed, Dec 28
- WCH CH32X035G8U6 at 48 MHz, 62 KB flash, 20 KB SRAM, 18 GPIO, 21.0 × 17.8 mm **[fact]**; LiPo charging, no wireless **[press]**
- **Use cases [inference]:** throwaway controller for test jigs and button boxes · wired sensor or LED node with no radio
- [Seeed store](https://www.seeedstudio.com/Seeed-Studio-XIAO-CH32X035-p-7083.html) · the first 1,000 sold out.

**3. Unexpected Maker FeatherS31[D]** · ESP32-S31 Feather · orderable, $27, out of stock Dec 28
- ESP32-S31 dual-core RISC-V up to 320 MHz, 16 MB flash + 16 MB PSRAM, Wi-Fi 6, BT 5.4, Thread/Zigbee, 21 GPIO **[fact]**; LiPo charger and MAX17048 fuel gauge **[press]**
- **Use cases [inference]:** Feather controller for a robot or ground station that wants Wi-Fi 6 and Thread · battery project that reports charge
- [Unexpected Maker store](https://unexpectedmaker.com/shop/feathers31d)

**4. LILYGO T-CAN485 C5** · ESP32-C5 I/O board · orderable, $27.04, sold out at LILYGO Dec 28
- ESP32-C5 (16 MB flash, 8 MB PSRAM), SN65HVD251DR CAN at 1 Mbps, MAX13487E RS485, W5500 Ethernet **[fact]**; 2.4/5 GHz Wi-Fi 6, 7–24 V input **[press]**. About $31 on Amazon and AliExpress per CNX.
- **Use cases [inference]:** CAN logger or Wi-Fi bridge for a robot, or a drone's DroneCAN bus on the bench · Modbus RTU to Wi-Fi gateway for a test rig
- [LILYGO store](https://lilygo.cc/products/t-can485-c5)

**5. Arduino UNO UWB Shield (ASX00087)** · UWB ranging shield · orderable, €36.72, Dec 21
- Truesense DCU150 with 3 antennas, two-way ranging and TDoA RTLS **[fact]**; 802.15.4z HRP, channels 5 and 9, needs an UNO Q host **[press]**
- **Use cases [inference]:** indoor positioning testbed for ground robots or indoor drone flights (Arduino claims centimeter-level) · distance-to-operator check with a UWB phone as the tag
- [Arduino store](https://store.arduino.cc/products/uno-uwb-shield)

**6. YoupSpace AstroNav Nano** · RP2350A flight computer · orderable (pre-order), $89 on Tindie, Dec 18, 5 left
- RP2350A, ICM-45686 IMU + BMP581 barometer, 16 × 13.6 mm, under 10 g with battery, 1S/2S LiPo, under 20 mA **[fact]**. Ships by end of January 2027; CNX quoted $79.
- **Use cases [inference]:** strap-on logger for drone test flights (20 samples/s per CNX, so not for high-rate vibration) · open-hardware layout reference for the ICM-45686 and BMP581
- [Tindie](https://www.tindie.com/products/youpspace/astronav-nano-rocket-flight-computer/)

## Late finds (announced before the window, first covered in it)

**Nordic nRF93M1-LABA** · LTE Cat 1 bis module · orderable (volume production Dec 10), price unknown
- 10 Mbps down / 5 Mbps up, 15.8 × 17.7 × 2.4 mm, 2.3 µA PSM, no GNSS **[fact]**
- This variant has no North American bands. The global nRF93M1-LACA is sampling, Q1 2027.
- **Use cases [inference]:** cellular telemetry and image link for a drone (for US use, wait for the LACA) · add cellular to an MCU design over UART
- [Nordic product page](https://www.nordicsemi.com/Products/nRF93M1)

**Nordic nRF91M1** · LTE-M / NB-IoT module with GNSS · orderable (volume production Dec 10), price unknown
- One global variant, 12 × 11 mm, built-in GNSS, UART AT commands or PPP, 23 dBm class 3 **[fact]**
- **Use cases [inference]:** lost-drone or rover tracker that reports GNSS over LTE-M, US included · sensor node that wakes, sends and sleeps
- [Nordic release](https://www.nordicsemi.com/Nordic-news/2026/12/Nordic-nRF93M1-and-nRF91M1-smart-modem-modules-now-in-mass-production)

**Efinix TI125F225C-DK** · Titanium Edge Ti125 FPGA kit · orderable, $312.50 at DigiKey, 87 in stock, 13-week lead, Dec 28
- Ti125F225C4, 2× 2.5 Gbps + 2× 1.5 Gbps 4-lane MIPI, DDR3, USB 3.2 **[fact]**; 112,792 logic elements, 288 DSP **[press]**
- **Use cases [inference]:** two-camera front end for drone or robot vision before an AI processor · image pre-processing trials before a custom board
- [DigiKey](https://www.digikey.com/en/products/detail/efinix-inc/TI125F225C-DK/30417657)

## Not logged
- **Silicon Labs Find Ecosystem (Dec 8):** software and certification for existing BG24/BG27 chips.
- **Waveshare ESP32-P4-WIFI6-DB, M5Stamp Stamp-C6, connectors roundup (Samtec, Hirose, Harwin):** not checked this run.
- **Infineon 4T4R radar, Congatec Pico-ITX, Nuvoton MA35 board:** outside your fields.
- **VIEWE DeskNob, LILYGO T-Deck Max, Mini Pupper 4, reComputer J6015:** finished devices.
- **Status checks:** no change for AMD Versal TR, Dragon Labs CR-8 or ST VL53LBCA.

## Quiz yourself
Which two GNSS bands does the SYN4780 track?
<details><summary>Answer</summary>L1 + L5, with an integrated LNA for each.</details>

<sub>Sources that ran: CNX Software (page and feed), All About Circuits news, Hackster news, Synaptics release and product brief, Nordic release and product pages, Seeed, Arduino, Unexpected Maker, LILYGO, Tindie and Efinix pages, DigiKey (Efinix kit). Failed: the whole RSS and HN sweep (this session's network blocks those hosts), the AAC Efinix article. Not run: /last30days, maker newsrooms other than Synaptics and Nordic, Mouser/DigiKey stock for most parts. Several pages were stored copies, dated where shown. Nothing ordered or contacted.</sub>
