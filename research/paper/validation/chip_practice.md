# Chip practice in exoskeleton and robot motor drives (Part C)

Research date 2026-12-04. Sources were read online. In the confidence column:
- "doc" means the manufacturer's or project's own documentation or schematic.
- "paper" means a peer-reviewed or preprint text.
- "forum/snippet" means a community post or a search-result snippet that was not opened. Treat those as leads, not facts.
- "not stated" means the sources read do not name the part.

## 1. Motor drives: MCU, gate driver, power switches, current sense

| Drive | MCU | Gate driver | Power switches (technology) | Current sense | Bus / current | Loop rates | Source | Confidence |
|---|---|---|---|---|---|---|---|---|
| ODrive v3.6 | STM32F405RG | TI DRV8301 | Si MOSFET; part not official (a forum post names NTMFS4935N, a 30 V part, which does not fit the 56 V variant) | 0.5 mΩ shunts + DRV8301 internal dual amps (gain 10/20/40/80) | 24 or 56 V variants; comparison page: 48 V, 40 A cont. / 120 A peak | not recorded | https://nuttx.apache.org/docs/12.5.1/platforms/arm/stm32f4/boards/odrive36/index.html ; https://docs.odriverobotics.com/v/latest/hardware/odrive-comparison.html ; https://raw.githubusercontent.com/odriverobotics/ODriveHardware/master/v3/CHANGELOG.md | doc (MCU, driver, shunt); FET forum only. Hardware files are closed after v3.5. |
| ODrive Pro | not stated | not stated | not stated | not stated | 15-58 V; 70 A cont. / 120 A peak | 24 kHz PWM, 8 kHz control (snippet) | https://docs.odriverobotics.com/v/latest/hardware/pro-datasheet.html | doc (ratings); rates snippet |
| ODrive S1 | not stated | not stated | not stated | not stated | 12-50.5 V; 40 A cont. / 80 A peak; brake resistor | not recorded | https://docs.odriverobotics.com/v/latest/hardware/s1-datasheet.html | doc |
| VESC 6 | not verified | TI DRV8301 | Si MOSFET (part not confirmed) | ADI AD8418 in-line amps on all three phases; later community designs use TI INA240 | not recorded | not recorded | https://vesc-project.com/node/4814 | forum |
| mjbots moteus r4.11 | ST STM32G474CEU6 | TI DRV8353S | Toshiba TPH1R204PL (Si MOSFET, 40 V class) | DRV8353 amplifiers (inferred from the part; not traced in the schematic) | 10-44 V; 100 A peak | PWM 15-60 kHz (30 kHz default); control at PWM rate | https://raw.githubusercontent.com/mjbots/moteus/main/hw/controller/r4.11/controller.sch ; https://mjbots.github.io/moteus/reference/hardware/ | doc (schematic, first 100 k characters read) |
| mjbots moteus n1 | not stated | not stated | not stated | not stated | 10-54 V; 100 A peak | 20 kHz default PWM | https://mjbots.github.io/moteus/reference/hardware/ | doc |
| SimpleFOC Shield v4.1 | host board | TI DRV8316 (integrated FETs) | integrated Si | TI INA240 | 35 V, 8 A peak | user firmware | https://docs.simplefoc.com/boards | doc |
| SimpleFOC DriveShield v1.8 | host board | TI DRV8320H | Infineon BSZ0904NSI (Si MOSFET) | TI INA240 | 30 V, 30 A peak | user firmware | https://docs.simplefoc.com/boards | doc |
| SimpleFOC Mini v2.3 / QtFOC / Microspora v1.7 | host board / on-board | TI DRV8316 | integrated Si | DRV8316 internal | ~8 A class | user firmware | https://docs.simplefoc.com/boards | doc |
| SimpleFOC Nano | host board | TI DRV8313 | integrated Si | none listed | 2.5 A | user firmware | https://docs.simplefoc.com/boards | doc |
| Dephy FlexSEA-Execute 0.1 / 0.2 | Cypress PSoC 5LP CY8C5888AXI-LP096 + PSoC 4 CY8C4245LQI-483 | not recorded | not recorded | 5 mΩ (v0.1) / 3 mΩ (v0.2) shunts; PSoC 12-bit SAR and 8-20-bit ΔΣ ADCs | 15-24 V (v0.1) / 18-48 V (v0.2); 8 A cont., 25 A pulsed | PWM 20 kHz; PI current loop 20 kHz | https://flexsea.media.mit.edu///2016/05/15/flexsea-execute-0-1-specifications ; Duval & Herr, BioRob 2016 | doc |
| Dephy Actuator Package (DAP; drive behind ExoBoot-era actuators) | not stated | not stated | not stated | 12-bit line-current sensor | 36 V bench bus; 7.7 A cont., 28.7 A peak for 20 s | PWM 20 kHz; current loop 10 kHz; position loop 1 kHz; FOC; current bandwidth > 320 Hz | https://par.nsf.gov/servlets/purl/10297861 | paper |
| CubeMars / T-Motor AK-series integrated driver | not published | not published | not published | not published | AK80-9 V3.0: 48 V, 12 A rated / 28 A peak | FOC; Servo and MIT modes; CAN / CAN-FD | https://www.cubemars.com/product/ak80-9-v3-0-robotic-actuator.html ; https://www.cubemars.com/product/driver-board-v3-0.html | doc (no chip list) |
| MAB Robotics MD80 v2.1 (used on AK80-9 by Scheidl et al.) | not checked | not checked | not checked | not checked | 18 N·m peak / 9 N·m cont. with AK80-9 | position, velocity, impedance modes | https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2025.1732294/full | paper |
| Harvard soft exosuit (Bae 2018) | Atmel SAME70N21 (custom board) | inside Elmo Gold Twitter servo drives | not stated | inside Elmo drive | 50 V, 60 A peak drives; 48 V battery | low level 1 kHz | https://sites.bu.edu/nrl/files/2022/06/0944.pdf | paper |
| OpenExo (NAU) | Teensy 4.1 + Arduino Nano 33 BLE | inside AK-series actuator | not stated | inside actuator | 22.2 V LiPo | CAN to actuators | https://theopenexo.nau.edu/wp-content/uploads/wpforo/default_attachments/1758037360-sciroboticsadt1591_sm.pdf | paper (SM) |

Pattern: every open or research drive whose power switch is named uses Si MOSFETs (TPH1R204PL, BSZ0904NSI, DRV831x/DRV8316 integrated Si). The common gate drivers are the TI DRV83xx family: DRV8301, DRV8320H, DRV8353S, DRV8313 and DRV8316. Current sensing is either the gate driver's built-in amplifiers or a TI INA240 / ADI AD8418 in-line amplifier.

## 2. Encoders and IMUs in these systems

| System | Encoder | IMU | Source | Confidence |
|---|---|---|---|---|
| ODrive v3.6 | external only (none on board) | none | https://docs.odriverobotics.com/v/latest/hardware/odrive-comparison.html | doc |
| ODrive Pro / S1 | on-board magnetic encoder (IC not stated) | none | ODrive Pro / S1 datasheet pages | doc |
| moteus r4.11 | on-board AS5047P per docs; the schematic symbol is labelled AS5147 (the automotive variant of the same family) | none | moteus schematic + https://mjbots.github.io/moteus/reference/hardware/ | doc (label discrepancy noted) |
| moteus n1 | external: AS5047x, AS5048B, AS5600, AksIM-2, AMT21x/22x, MA600, MA732, BiSS-C, iC-PZ, RLS Orbis | none | https://mjbots.github.io/moteus/reference/encoders | doc |
| SimpleFOC Microspora v1.7 | on-board MT6701 | none | https://docs.simplefoc.com/boards | doc |
| Dephy DAP | AS5047P 14-bit absolute (motor) | InvenSense MPU-9250 (9-axis) | https://par.nsf.gov/servlets/purl/10297861 | paper |
| Dephy FlexSEA-Execute | not recorded | 6-axis IMU (MPU-6500 per a Hackaday log) | FlexSEA spec page; Hackaday log | doc (6-axis) / snippet (part) |
| Dephy ExoBoot (research, Model 504) | 14-bit absolute ankle encoder | built-in shank IMU (model not stated) | https://par.nsf.gov/servlets/purl/10339662 | paper |
| CubeMars AK80-9 V3.0 / AK70-10 | integrated magnetic encoder, 16-bit / 14-bit (IC not stated) | none | CubeMars product pages | doc |
| LunaDrive (GaN joint drive) | ams AS5147U | not recorded | https://arxiv.org/html/2609.21818v1 | paper |
| DiveMate (underwater hip) | not stated | Xsens MTi-3 per thigh | https://arxiv.org/html/2606.11704 | paper |
| Joshi knee QDD | AK80-9 integrated | 2× TDK ICM-20948 (SPI) | https://arxiv.org/html/2610.41981 | paper |
| M-BLUE hip/knee | absolute motor encoders | LORD MicroStrain 3DM-GX5-25 | https://arxiv.org/pdf/2110.01562 | paper |
| Scheidl knee | MD80 integrated | Ceva/Hillcrest BNO08X (offline only) | Scheidl 2025 | paper |
| Harvard soft exosuit | Maxon 16 EASY (motor) | Xsens MTi-3 | https://sites.bu.edu/nrl/files/2022/06/0944.pdf ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6044002/ | paper |
| OpenExo | Hall-effect joint angle sensors; AS5600 for bench tests | not recorded | OpenExo SM | paper (SM) |

Pattern: on-axis Hall-effect magnetic encoders are standard on robot drives, either the ams AS5x47 family or MPS MagAlpha. Research exoskeletons use module IMUs (Xsens MTi-3, LORD 3DM-GX5) when a phase estimate drives assistance. They use consumer MEMS parts (ICM-20948, MPU-9250, BNO08X) in low-cost or drive-embedded roles.

## 3. Load-cell / torque-sensor front ends: is the HX711 used?

| System | Torque or force sensing | Front end / ADC | Source | Confidence |
|---|---|---|---|---|
| Harvard soft exosuit | Futek LSB200 load cells in series with the Bowden cables | not stated in any paper read | Bae 2018; Lee 2018 | paper |
| Dephy FlexSEA-Execute | strain-gauge input | on-board amplifier (two-stage gain 500-10000 in v0.1; single-stage 5-1000 in v0.2; INA2331 per a Hackaday log) into the PSoC ADC | FlexSEA spec page | doc / snippet (part) |
| Dephy DAP test rig (not wearable) | Futek TRS605 shaft torque sensor | TI ADS1115 16-bit ADC on a Raspberry Pi | https://par.nsf.gov/servlets/purl/10297861 | paper |
| OpenExo | custom strain-gauge torque transducer; FSRs | Teensy 4.1 on-chip ADC (amplifier not recorded) | OpenExo SM | paper (SM) |
| DiveMate, Joshi, M-BLUE, ExoBoot, Scheidl | no load cell; torque from motor current or open-loop current command | drive current sensor | Part B sources | paper |
| EduExo personal build (BnZel blog, Feb 2026) | load cell on the arm exo | **HX711** with an Adafruit Feather M0 and a modified MG995R servo; sample rate not given | https://bnzel.github.io/2026-02-02-EduExo | blog (personal build from EduExo Maker material) |
| GitHub search "exoskeleton hx711" (repository names/descriptions) | – | 0 repositories | https://api.github.com/search/repositories?q=exoskeleton+hx711 | database query, negative evidence only |

Answer:
- **Research exoskeletons:** none of the surveyed research or commercial exoskeletons uses an HX711. They use either a dedicated instrumentation amplifier into the MCU's ADC (FlexSEA, OpenExo) or motor-current torque estimates (all QDD devices). The Harvard suits do not name their load-cell front end.
- **Maker builds:** the HX711 appears in educational and maker builds, for example a personal EduExo arm build. That fits E2: the HX711's 10/80 SPS rates suit static weighing, not a force loop.

## 4. Is any exoskeleton or widely used robot drive GaN-based?

| Item | GaN part | Gate driver / controller | Ratings | Notes | Source | Confidence |
|---|---|---|---|---|---|---|
| LunaDrive (open joint drive, arXiv 2609.21818) | EPC2305 eGaN FETs | ST STDRIVEG212; Microchip PIC32MK1024MCM064 | 96-100 V; 30 A cont., 80 A peak | FOC at 25 kHz; dead time 100 ns with a Schottky diode; AS5147U encoder | https://arxiv.org/html/2609.21818v1 | paper |
| EPC91118 reference design | EPC23104 (integrated GaN half-bridge IC) | – | 15-55 V; 15 Arms; 32 mm inverter | announced for robotics/humanoid joints, July 2025; about 66% smaller footprint claimed | https://www.semiconductor-today.com/news_items/2025/jul/epc-100725.shtml | press |
| EPC91122 evaluation board | EPC GaN | – | up to 20 Arms | for humanoid joint motors; sized to fit inside the motor housing (Mar 2026) | https://eepower.com/new-industry-products/epc-intros-gan-based-inverter-board-for-robotics-e-mobility/ | snippet |
| TI TIDA-010936 | LMG2100R044 GaN half-bridge | – | reference design | dead band 16.6 ns at 40 kHz | https://www.ti.com/lit/pdf/tiduf68 | doc |
| TI TIDA-00909 | LMG5200 GaN module | – | 48 V class | dead band 12.5 ns at 100 kHz | https://www.ti.com/lit/pdf/tiduce7 | doc |
| TI GaN for humanoid joints (Electronic Design, Feb 2026) | TI GaN power stages | – | > 100 kHz switching | article cites 10-20 ns dead time vs about 1 µs for MOSFET drives | https://www.electronicdesign.com/technologies/power/video/55360272/electronic-design-ti-pushes-gan-power-devices-to-drive-motor-joints-in-humanoid-robots | press |
| TI app note SNOAAB3 (Jan 2025) | LMG2100R026 / R044 | – | humanoid servo | going from 10 to 20 kHz raises MOSFET-drive loss 20-30% | https://ti.com/document-viewer/lit/html/snoaab3 | snippet |
| Politecnico di Torino thesis (2025/26) | EPC91132 inverter board | – | low voltage | validated on humanoid-joint and drone motors | https://webthesis.biblio.polito.it/40539/1/tesi.pdf | snippet |
| Dephy (FlexSEA, DAP, ExoBoot) | – | – | – | power-switch technology not published | FlexSEA spec page; DAP paper | not stated |
| ODrive, VESC, moteus, SimpleFOC, CubeMars | – | – | – | named switches are Si; CubeMars does not publish its chips | Section 1 | doc |

Answer:
- **Exoskeletons:** no exoskeleton in this survey uses a GaN motor drive.
- **Drives in wide use:** none of ODrive, VESC, moteus, SimpleFOC or FlexSEA uses GaN; every one whose switches are documented uses Si.
- **Where GaN does appear:** an open research joint drive (LunaDrive, EPC2305) and vendor reference designs aimed at humanoid joints (EPC91118/91122, TI TIDA-010936 / TIDA-00909 and the LMG2100 family).
- **What this means for the paper:** an exo with a GaN inverter, as simulated in E1, would be a first in the exoskeleton literature surveyed. The vendor dead-time claims (10-20 ns) and LunaDrive's 100 ns bracket E1's 15 ns assumption.
