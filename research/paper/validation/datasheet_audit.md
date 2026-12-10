# Datasheet and database audit for experiments E1-E4

Audit date 2026-12-04. Scope: every chip parameter in `research/experiments/e1_power_stage.py`, `e2_loadcell_adc.py`, `e3_imu_trigger.py` and `e4_encoder.py`, checked against the primary document. Each document was read online. Where its tables were scrambled as text, the page was rendered and read as an image; graph values are read off the plotted curve and are marked "graph". The experiment code and the research notes were not changed.

Status codes used below:

| Code | Meaning |
|---|---|
| VERIFIED | Seen in the document; the code value equals it. |
| VERIFIED-COND | The value matches, but the datasheet test condition differs from the exo's operating point. |
| MISMATCH | Seen in the document; the code value differs. |
| DERIVED | Not a datasheet number. Computed from datasheet numbers or reference designs. |
| ASSUMED | Not in any document read. |
| PAPER | Comes from a paper, not from a chip document. |
| NOT MODELLED | A datasheet spec the experiment ignores. |

---

## 1. Datasheets and databases used

These are the documents behind the paper's numbers. Highlight this table in the paper.

### 1a. Chip and sensor datasheets (primary)

| ID | Document | Manufacturer | Revision / date | URL | Technology | Used by |
|---|---|---|---|---|---|---|
| D1 | BSC035N10NS5 datasheet | Infineon | Rev 2.5, 2022-09-05 | https://www.infineon.com/assets/row/public/documents/24/49/infineon-bsc035n10ns5-datasheet-en.pdf | Si trench power MOSFET (OptiMOS 5), 100 V | E1 |
| D2 | CSD19531Q5A datasheet | Texas Instruments | SLPS406B (Sep 2013, rev. May 2014) | https://www.ti.com/lit/ds/symlink/csd19531q5a.pdf | Si power MOSFET (NexFET), 100 V | E1 |
| D3 | EPC2218 datasheet | EPC | revised 2026-02-20 | https://epc-co.com/epc/Portals/0/epc/documents/datasheets/EPC2218_datasheet.pdf | GaN enhancement-mode HEMT (eGaN), 100 V, chip-scale | E1 |
| D4 | EPC2302 datasheet | EPC | revised 2026-04-29 | https://epc-co.com/epc/Portals/0/epc/documents/datasheets/EPC2302_datasheet.pdf | GaN e-mode HEMT, 100 V, PQFN | E1 |
| D5 | DRV8353 datasheet | Texas Instruments | SLVSDY6A (Aug 2018, rev. Jun 2019) | https://www.ti.com/lit/ds/symlink/drv8353.pdf | 100 V three-phase gate driver (source of the Si dead time) | E1 |
| D6 | TIDA-010936 design guide (TIDUF68A) | Texas Instruments | Feb 2024, rev. Mar 2025 | https://www.ti.com/lit/pdf/tiduf68 | GaN motor inverter reference design (LMG2100R044) | E1 (GaN dead time) |
| D7 | TIDA-00909 design guide (TIDUCE7B) | Texas Instruments | Nov 2016, rev. Apr 2017 | https://www.ti.com/lit/pdf/tiduce7 | GaN motor inverter reference design (LMG5200) | E1 (GaN dead time) |
| D8 | LSB210 product drawing FI1318-D | FUTEK | drawing FI1318-D | https://media.futek.com/content/futek/files/pdf/productdrawings/lsb210.pdf | Submersible S-beam strain-gauge load cell (350 Ω bridge), IP68 | E2 |
| D9 | LSB210 store page, item FSH03943 | FUTEK | accessed 2026-12-04 | https://www.futek.com/store/load-cells/s-beam-load-cells/submersible-miniature-s-beam-LSB210/FSH03943 | product page (100 lb item) | E2 |
| D10 | HX711 datasheet | Avia Semiconductor | no revision printed (SparkFun-hosted copy) | https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf | 24-bit ΔΣ bridge ADC with PGA | E2 |
| D11 | NAU7802 datasheet | Nuvoton | Rev 1.7, Jan 2012 (SparkFun-hosted) | https://cdn.sparkfun.com/assets/e/c/8/7/6/NAU7802_Data_Sheet_V1.7.pdf | 24-bit ΔΣ bridge ADC with PGA, I2C | E2 |
| D12 | ADS1220 datasheet | Texas Instruments | SBAS501D (May 2013, rev. May 2026) | https://www.ti.com/lit/ds/symlink/ads1220.pdf | 24-bit ΔΣ ADC, PGA, sinc/FIR filters | E2 |
| D13 | ADS131M04 datasheet | Texas Instruments | SBAS890D (Mar 2019, rev. May 2021) | https://www.ti.com/lit/ds/symlink/ads131m04.pdf | 4-channel simultaneous-sampling 24-bit ΔΣ ADC, sinc3 | E2 |
| D14 | MTi-3 product leaflet | Movella (Xsens) | 2025-02-07 | https://www.xsens.com/hubfs/MTi%20product%20leaflet_07022025_MTi-3.pdf | MEMS AHRS module with on-board sensor fusion | E3 |
| D15 | ICM-42688-P datasheet | TDK InvenSense | DS-000347 Rev 1.2 (mirror; TDK lists v1.9 as current) | https://static.chipdip.ru/lib/617/DOC014617647.pdf | 6-axis MEMS IMU | E3 |
| D16 | LSM6DSV16X datasheet | STMicroelectronics | DS13510 Rev 4, May 2023 | https://www.st.com/resource/en/datasheet/lsm6dsv16x.pdf | 6-axis MEMS IMU | E3 |
| D17 | BMI270 datasheet | Bosch Sensortec | BST-BMI270-DS000-08, rev 1.6, Mar 2026 | https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bmi270-ds000.pdf | 6-axis MEMS IMU | E3 |
| D18 | MPU-6000/MPU-6050 product specification | InvenSense | PS-MPU-6000A-00 Rev 3.4, 2013-08-19 (mirror) | https://www.mikrocontroller.net/attachment/236856/MPU-6050.pdf | 6-axis MEMS IMU (legacy) | E3 |
| D19 | AS5047P datasheet | ams OSRAM (Infineon-hosted) | v2-00, 2021-07-22 | https://www.infineon.com/row/public/documents/24/49/infineon-as5047p-datasheet-en.pdf | 14-bit Hall-effect magnetic angle encoder | E4 |
| D20 | AS5600 datasheet | ams OSRAM (Infineon-hosted) | v1-06, 2018-06-20 | https://www.infineon.com/assets/row/public/documents/24/49/infineon-as5600-datasheet-en.pdf | 12-bit Hall-effect magnetic angle sensor | E4 |
| D21 | MA730 datasheet | MPS | Rev 1.1, 2022-08-08 (mirror; MPS PDF blocked) | https://cdn.eicom.ru/media/PDF/8025881.pdf (official: https://www.monolithicpower.com/pub/media/document/MA730_r1.1.pdf) | 14-bit Hall-effect magnetic angle sensor (MagAlpha) | E4 |
| D22 | MA732 datasheet | MPS | Rev 1.1 (RS-hosted) | https://docs.rs-online.com/8828/A700000013716090.pdf | MagAlpha with programmable filter | reference only |
| D23 | AK80-9 V3.0 KV100 product page | CubeMars | accessed 2026-12-04 | https://www.cubemars.com/product/ak80-9-v3-0-robotic-actuator.html | QDD actuator (BLDC + 9:1 planetary + driver + encoder) | Part B |
| D24 | AK70-10 KV100 product page | CubeMars | accessed 2026-12-04 | https://www.cubemars.com/goods-1031-AK70-10.html | QDD actuator | Part B |

### 1b. Papers used as parameter sources

| ID | Paper | Where | Used for |
|---|---|---|---|
| P1 | Wu X. et al., underwater knee exoskeleton, IEEE T-RO 41 (2025), doi 10.1109/TRO.2025.3621405 | https://ieeexplore.ieee.org/document/11202658 | E1: 48 V bus, 6:1 gear, 48 V × 2.6 Ah battery, as tagged [PAPER] in Sim D `exo_params.py`. The full text was not reopened in this audit. |
| P2 | Lee, Pan, Rouse: U8-KV100 motor and Dephy Actuator Package characterisation | https://par.nsf.gov/servlets/purl/10297861 | Part B: motor constants; Part C: Dephy drive chips |
| P3 | DiveMate, arXiv 2606.11704 / SmartBot 2026 | https://arxiv.org/html/2606.11704 | Part B class 1 |
| P4 | Shepherd et al., RA-L 2022 (ExoBoot) | https://par.nsf.gov/servlets/purl/10339662 | Part B class 2 |
| P5 | Nagaraja et al., Front. Bioeng. Biotechnol. 2025 (EB60) | https://www.frontiersin.org/journals/bioengineering-and-biotechnology/articles/10.3389/fbioe.2025.1533001/full | Part B class 2 |
| P6 | Joshi et al., arXiv 2610.41981 | https://arxiv.org/html/2610.41981 | Part B class 3 |
| P7 | Scheidl et al., Front. Robot. AI 2025 | https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2025.1732294/full | Part B class 3 |
| P8 | Nesler et al., M-BLUE, RA-L 2022 / arXiv 2110.01562 | https://arxiv.org/pdf/2110.01562 | Part B class 4 |
| P9 | OpenExo, Science Robotics 2025 supplementary materials | https://theopenexo.nau.edu/wp-content/uploads/wpforo/default_attachments/1758037360-sciroboticsadt1591_sm.pdf | Part B class 4, Part C |
| P10 | Bae et al., ICRA 2018 | https://sites.bu.edu/nrl/files/2022/06/0944.pdf | Part B class 5 |
| P11 | Lee et al., JNER 2018 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6044002/ | Part B class 5 |
| P12 | Bae et al., ICORR 2015 | https://sites.bu.edu/nrl/files/2022/06/2015_-_bae_-_icorr_-_a_soft_exosuit_for_patients_with_stroke._feasibility_study_with_a_mobile_off-board_actuation_unit.pdf | Part B class 5 |
| P13 | LunaDrive, arXiv 2609.21818v1 | https://arxiv.org/html/2609.21818v1 | Part C (GaN in practice) |

### 1c. Databases, repositories and simulation tools

| Name | Type | What it provided |
|---|---|---|
| arXiv | preprint database | P3, P6, P8, P13 |
| NSF Public Access Repository (par.nsf.gov) | paper repository | P2, P4 |
| PubMed Central | paper repository | P11 |
| Frontiers | journal site | P5, P7 |
| Crossref / IEEE Xplore | bibliographic database | P1 citation (via the research notes) |
| GitHub: mjbots/moteus `hw/controller/r4.11/controller.sch` | open hardware repository | moteus chip list (Part C) |
| GitHub: odriverobotics/ODriveHardware | open hardware repository | ODrive v3 history (Part C) |
| GitHub repository search API, query "exoskeleton hx711" | code database | 0 results (Part C, negative evidence) |
| ODrive, SimpleFOC, moteus, NuttX (ODrive v3.6 board) documentation | vendor and project docs | Part C chip lists |
| FlexSEA project site (flexsea.media.mit.edu) | project docs | Part C, Dephy FlexSEA electronics |
| MuJoCo (Simulation D) + NumPy/SciPy | physics simulation engine | closed-loop exo model behind E1-E4; E1 mission log `research/experiments/results/e1_mission.npz` |
| Sim D `MuJoCo Simulation/exo_params.py` | project parameter file | motor/battery constants, tagged [PAPER] or [ASSUMED] |

---

## 2. Per-parameter audit

Abbreviations: Tj = junction temperature; "graph" = read off a datasheet curve.

### E1: power stage (`e1_power_stage.py`, DEVICES and motor constants)

| # | Device | Parameter | Code value | Datasheet value (min / typ / max) and conditions | Location | Code used | Status |
|---|---|---|---|---|---|---|---|
| 1 | BSC035N10NS5 | rds | 3.5 mΩ | – / 2.9 / 3.5 mΩ at VGS 10 V, ID 50 A (3.5 / 4.7 at 6 V) | D1 Table 4, p.4 | max | VERIFIED |
| 2 | BSC035N10NS5 | tc (Rds rise per K) | 0.0048 (×1.48 at 125 °C) | graph: typ ≈2.93 → ≈4.45 mΩ (×1.52); max curve 3.5 → ≈5.75 (×1.64) | D1 Diagram 9, p.8 | ×1.48 applied to max Rds | MISMATCH (minor) |
| 3 | BSC035N10NS5 | qg | 70 nC | 70 / 87 nC at VDD 50 V, ID 50 A, VGS 0-10 V | D1 Table 6 | typ | VERIFIED |
| 4 | BSC035N10NS5 | qsw | 23 nC | Qsw 23 nC (Qgs 22, Qg(th) 14, Qgd 14 / 21) | D1 Table 6 | typ | VERIFIED (definition differs from rows 12, 20, 28) |
| 5 | BSC035N10NS5 | qoss | 91 nC | 91 / 121 nC at VDS 50 V | D1 Table 6 | typ | VERIFIED |
| 6 | BSC035N10NS5 | qrr | 122 nC | 122 / 244 nC at VR 50 V, IF 50 A, di/dt 100 A/µs (trr 62 / 124 ns) | D1 Table 7, p.5 | typ | VERIFIED-COND |
| 7 | BSC035N10NS5 | vrev | 0.82 V | VSD 0.82 / 1.1 V at IF 50 A, 25 °C | D1 Table 7 | typ | VERIFIED |
| 8 | BSC035N10NS5 | rth_jc | 0.8 K/W | RthJC bottom 0.5 / 0.8 K/W (top 20, RthJA 50) | D1 Table 3, p.3 | max | VERIFIED |
| 9 | CSD19531Q5A | rds | 6.4 mΩ | 5.3 / 6.4 mΩ at VGS 10 V, ID 16 A (6.0 / 7.8 at 6 V) | D2 Sec 5.1-5.2, p.3 | max | VERIFIED |
| 10 | CSD19531Q5A | tc | 0.0070 (×1.70) | graph ≈1.70-1.72 at 125 °C | D2 Fig. 8, p.6 | graph | VERIFIED |
| 11 | CSD19531Q5A | qg | 37 nC | 37 / 48 nC at VDS 50 V, ID 16 A | D2 Sec 5.2 | typ | VERIFIED |
| 12 | CSD19531Q5A | qsw = Qgd + Qgs/2 | 11.85 nC | Qgd 6.6, Qgs 10.5, Qg(th) 7.3 nC | D2 Sec 5.2 | typ | VERIFIED (formula is the code's) |
| 13 | CSD19531Q5A | qoss | 97 nC | 97 nC at VDS 50 V | D2 Sec 5.2 | typ | VERIFIED |
| 14 | CSD19531Q5A | qrr | 226 nC | 226 nC at VDS 50 V, IF 16 A, di/dt 300 A/µs (trr 148 ns) | D2 Sec 5.2 | typ | VERIFIED-COND |
| 15 | CSD19531Q5A | vrev | 0.8 V | VSD 0.8 / 1.0 V at ISD 16 A | D2 Sec 5.2 | typ | VERIFIED |
| 16 | CSD19531Q5A | rth_jc | 1.0 K/W | RθJC 1 max (RθJA 50 max) | D2 thermal table | max | VERIFIED |
| 17 | EPC2218 | rds | 3.2 mΩ | 2.4 / 3.2 mΩ at VGS 5 V, ID 25 A | D3 p.1 table | max | VERIFIED |
| 18 | EPC2218 | tc | 0.0067 (×1.67) | graph: linear, ≈1.7 at 125 °C | D3 Fig. 9 | graph | VERIFIED |
| 19 | EPC2218 | qg | 10.5 nC | 10.5 / 13.6 nC at VDS 50 V, ID 25 A | D3 table | typ | VERIFIED |
| 20 | EPC2218 | qsw = Qgd + Qgs/2 | 3.1 nC | QGD 1.5, QGS 3.2, QG(TH) 1.9 nC | D3 table | typ | VERIFIED |
| 21 | EPC2218 | qoss | 46 nC | 46 / 69 nC at VDS 50 V | D3 table | typ | VERIFIED |
| 22 | EPC2218 | qrr | 0 | QRR 0 | D3 table | – | VERIFIED |
| 23 | EPC2218 | vrev | 2.2 V | VSD 1.5 V at IS 0.5 A (table); graph ≈2.05-2.1 V at 25 A, 25 °C | D3 table + Fig. 8 | graph (slightly high) | VERIFIED |
| 24 | EPC2218 | rth_jc | 0.5 K/W | RθJC 0.5 typ (die top); RθJB 1.4 typ (board side); RθJA 53 | D3 thermal table | RθJC on a board-cooled path | MISMATCH (thermal path) |
| 25 | EPC2302 | rds | 1.8 mΩ | 1.4 / 1.8 mΩ at VGS 5 V, ID 50 A | D4 table | max | VERIFIED |
| 26 | EPC2302 | tc | 0.0067 (copied from EPC2218) | graph ≈1.75-1.78 at 125 °C → 0.0076 | D4 Fig. 9 | assumed | MISMATCH |
| 27 | EPC2302 | qg | 23 nC | 23 / 29 nC | D4 table | typ | VERIFIED |
| 28 | EPC2302 | qsw = Qgd + Qgs/2 | 5.8 nC (Qgs 7.0 assumed) | QGD 2.3, **QGS 8.9**, QG(TH) 6.3 nC → 6.75 nC | D4 table | assumed Qgs | MISMATCH |
| 29 | EPC2302 | qoss | 85 nC | 85 / 94 nC (COSS 1000 / 1200 pF) | D4 table | typ | VERIFIED |
| 30 | EPC2302 | qrr | 0 | QRR 0 | D4 table | – | VERIFIED |
| 31 | EPC2302 | vrev | 2.2 V | VSD 1.5 V at 0.5 A; graph ≈2.2-2.3 V at 25 A | D4 table + Fig. 8 | graph | VERIFIED |
| 32 | EPC2302 | rth_jc | 0.2 K/W | RθJC (top) 0.2; RθJB (bottom) 1.5; RθJA 45 JEDEC / 21 on EVB | D4 thermal table | top-side value on a board-cooled path | MISMATCH (thermal path) |
| 33 | all | vgs | 10 V Si / 5 V GaN | Rds specified at 10 V (Si) and 5 V (GaN); GaN VGS max +6 / −4 V | D1-D4 | drive condition | VERIFIED |
| 34 | Si | t_dead | 200 ns | DRV8353 SPI dead-time settings 50 / 100 / 200 / 400 ns; hardware variant fixed at 100 ns | D5 p.13 | a selectable setting | VERIFIED |
| 35 | GaN | t_dead | 15 ns | not a FET spec. TIDA-010936 uses 16.6 ns at 40 kHz; TIDA-00909 uses 12.5 ns at 100 kHz; EPC2302 text says it can run below 10 ns | D6, D7, D4 | reference-design value | DERIVED |
| 36 | all | ig (Miller-plateau gate current) | 1.0 A | not in any FET datasheet; set by the gate driver | – | – | ASSUMED |
| 37 | motor | VDC | 48 V | Wu et al. battery 48 V | P1 via exo_params | – | PAPER |
| 38 | motor | GEAR | 6 | Wu et al. | P1 via exo_params | – | PAPER |
| 39 | motor | OMEGA_NL_OUT | 78 rad/s | none (Sim D: 2× rated speed) | exo_params [ASSUMED] | – | ASSUMED |
| 40 | motor | KM2 | 1.6 (N·m)²/W | none | exo_params [ASSUMED] | – | ASSUMED |
| 41 | motor | L_PH | 100 µH | none. Class check: AK80-9 V3.0 116 µH phase-to-phase (D23); U8-KV100 138 µH (P2) | – | – | ASSUMED (plausible) |
| 42 | motor | POLE_PAIRS | 7 | none. AK80-9 and U8-KV100 class motors have 21 (D23, P2) | – | – | ASSUMED (affects only the modulation-index output, not losses) |
| 43 | system | P_IDLE | 3 W | none | exo_params | – | ASSUMED |
| 44 | system | battery | 124.8 Wh | 48 V × 2.6 Ah | P1 via exo_params | – | PAPER |
| 45 | thermal | TJ_TAU, R_BOARD, C_BOARD, C_CAPSULE, h | 3 ms, 2 K/W, 30 J/K, 900 J/K, 500 / 10 W/m²K | none | – | – | ASSUMED (5 values) |
| 46 | thermal | A_CAPSULE | 0.053 m² | from the project CAD capsule | – | – | DERIVED |

### E2: load cell and ADCs (`e2_loadcell_adc.py`)

| # | Device | Parameter | Code value | Datasheet value and conditions | Location | Code used | Status |
|---|---|---|---|---|---|---|---|
| 47 | LSB210 | capacity CAP_N | 445 N | 100 lb (445 N), item FSH03943 | D8, D9 | – | VERIFIED |
| 48 | LSB210 | rated output | 2.0 mV/V | 2 mV/V nominal | D8 | nominal | VERIFIED |
| 49 | LSB210 | excitation VEXC | 5 V | calibrated at 5 VDC; 10 V max; 350 Ω bridge | D8 | – | VERIFIED |
| 50 | LSB210 | sensitivity | 22.5 µV/N | 2 mV/V × 5 V / 445 N | arithmetic | – | DERIVED |
| 51 | LSB210 | nonlinearity / hysteresis (report: 0.9 N) | 0.9 N | ±0.2% RO each (0.89 N); zero return 0.2%; creep 0.2% RO | D8 | max | VERIFIED |
| 52 | LSB210 | zero tempco → COLD_ZERO_SHIFT_N | 0.0004 × 445 × 17 = 3.03 N | ±0.04% RO/°C (span ±0.08%/°C); compensated 15-72 °C, operating −17 to 72 °C | D8 | max ± spec | VERIFIED (10 °C water is below the 15 °C compensated range) |
| 53 | HX711 | rate | 10 SPS | 10 SPS (RATE = 0) | D10 Table 2, p.3 | – | VERIFIED |
| 54 | HX711 | rate | 80 SPS | 80 SPS (RATE = 1) | D10 Table 2 | – | VERIFIED |
| 55 | HX711 | noise | 50 nV | 50 nV rms, gain 128, RATE 0 | D10 Table 2 | typ | VERIFIED |
| 56 | HX711 | noise | 90 nV | 90 nV rms, gain 128, RATE 1 | D10 Table 2 | typ | VERIFIED |
| 57 | HX711 | filter order (settling in conversions) | 4 | settling 400 ms / 50 ms, defined after power-up, reset, or channel/gain change. The filter type is not published. | D10 Table 2 + footnote | 400 ms × 10 SPS | DERIVED |
| 58 | NAU7802 | rate | 320 SPS | CRS = 111 → 320 SPS | D11 CTRL2 register | – | VERIFIED |
| 59 | NAU7802 | noise at 320 SPS | 300 nV | only 50 nV at 10 SPS and 150 nV at 80 SPS (gain 128) are given | D11 | √4 scaling | ASSUMED |
| 60 | NAU7802 | filter order | 4 | not given. The datasheet asks for a 6-conversion wait after reset or power-up. | D11 | – | ASSUMED |
| 61 | ADS1220 | noise at 1000 SPS | 700 nV | 0.70 µVrms (4.01 µVpp), normal mode, gain 128 | D12 Table 7-1 | typ | VERIFIED |
| 62 | ADS1220 | noise at 2000 SPS turbo | 820 nV | 0.82 µVrms (5.81 µVpp) | D12 Table 7-5 | typ | VERIFIED |
| 63 | ADS1220 | filter order | 1 | the FIR/sinc output settles within a single cycle; −3 dB bandwidth 483.8 Hz at 1000 SPS | D12 Sec 8.3.6, Table 8-4 | – | VERIFIED |
| 64 | ADS131M04 | noise at 4 kSPS | 1200 nV | 1.20 µVrms, OSR 1024, gain 128 | D13 Table 7-1 | typ | VERIFIED |
| 65 | ADS131M04 | filter order | 3 | sinc3, settles in three data periods | D13 | – | VERIFIED |
| 66 | all ADCs | LSB | CAP_N / 2^23 | treats the cell's full scale as the ADC full scale. HX711 full scale is ±0.5·AVDD/gain (±19.5 mV at 5 V, gain 128), so the true LSB is about 2× coarser. | D10 | – | DERIVED (simplification; still below the noise) |

### E3: IMUs (`e3_imu_trigger.py`)

| # | Device | Parameter | Code value | Datasheet value and conditions | Location | Code used | Status |
|---|---|---|---|---|---|---|---|
| 67 | MTi-3 | gyro noise density | 0.003 °/s/√Hz | 0.003 °/s/√Hz; in-run bias 6 °/h; BW 230 Hz; range 2000 °/s | D14 | typ | VERIFIED |
| 68 | MTi-3 | accel noise density | 70 µg/√Hz | 70 µg/√Hz; in-run bias 40 µg | D14 | typ | VERIFIED |
| 69 | MTi-3 | bias instability | 6 °/h | 6 °/h (in-run) | D14 | typ | VERIFIED |
| 70 | ICM-42688-P | gyro noise density | 0.0028 | 0.0028 °/s/√Hz at 10 Hz; 0.028 °/s rms total at 100 Hz | D15 Table 1, p.11 | typ | VERIFIED |
| 71 | ICM-42688-P | accel noise density | 70 µg/√Hz | 65 (X, Y) / 70 µg/√Hz | D15 Table 2 | worst axis | VERIFIED |
| 72 | ICM-42688-P | bias instability | 10 °/h | not published | – | – | ASSUMED |
| 73 | ICM-42688-P | ZRO tempco → COLD_BIAS_DPS | 0.005 °/s/°C × 17 | ±0.005 °/s/°C over 0-70 °C; initial ZRO ±0.5 °/s | D15 Table 1 | ± spec | VERIFIED |
| 74 | LSM6DSV16X | gyro noise density | 0.0028 | Rn 2.8 mdps/√Hz (high-performance mode) | D16 Table 3, p.12 | typ | VERIFIED |
| 75 | LSM6DSV16X | accel noise density | 60 µg/√Hz | An 60 µg/√Hz high-performance (100 normal) | D16 Table 3 | typ | VERIFIED |
| 76 | LSM6DSV16X | bias instability | 10 °/h | not published (G_OffDr ±0.006 dps/°C, G_TyOff ±1 dps are) | D16 | – | ASSUMED |
| 77 | BMI270 | gyro noise density | 0.007 | 0.007 dps/√Hz performance mode (0.010 normal) | D17 p.14 | typ | VERIFIED |
| 78 | BMI270 | accel noise density | 160 µg/√Hz | 0.16 mg/√Hz (normal mode, ±8 g) | D17 p.12 | typ | VERIFIED |
| 79 | BMI270 | bias instability | 10 °/h | not published (TCO_G ±0.015 dps/K) | D17 | – | ASSUMED |
| 80 | MPU-6050 | gyro noise density | 0.005 | 0.005 °/s/√Hz at 10 Hz; 0.05 °/s rms (100 Hz) | D18 gyro table | typ | VERIFIED |
| 81 | MPU-6050 | accel noise density | 400 µg/√Hz | 400 µg/√Hz at 10 Hz | D18 accel table | typ | VERIFIED |
| 82 | MPU-6050 | bias instability | 20 °/h | not published (ZRO ±20 °/s initial and over −40 to 85 °C) | D18 | – | ASSUMED |

### E4: encoders (`e4_encoder.py`)

| # | Device | Parameter | Code value | Datasheet value and conditions | Location | Code used | Status |
|---|---|---|---|---|---|---|---|
| 83 | AS5047P | resolution | 14 bit | 14-bit core | D19 | – | VERIFIED |
| 84 | MA730 | resolution | 14 bit | effective 13.0 / 13.8 / 14.5 bits (3σ noise); 16-bit output word | D21 General characteristics | nominal | VERIFIED (typ 13.8 bits) |
| 85 | AS5600 | resolution | 12 bit | 12-bit | D20 | – | VERIFIED |
| 86 | AS5047P | angle noise | 0 (not in model) | 0.068° rms (1σ), larger than 12-bit quantisation rms 0.025°; INL ±0.8 / ±1 / ±1.2° | D19 | – | NOT MODELLED |
| 87 | AS5047P | latency | 0 | SPI system propagation delay 90-110 µs | D19 | – | NOT MODELLED |
| 88 | AS5600 | noise and filter | 0 | 0.015° rms with the slowest filter (2.2 ms settling); 0.043° rms with the fastest (286 µs); INL ±1° | D20 | – | NOT MODELLED |
| 89 | MA730 | filter and latency | 0 | noise 0.003 / 0.004 / 0.007° rms; filter cutoff 23 Hz typ; constant-speed latency 8-10 µs; refresh 850 / 980 / 1100 kHz | D21 General characteristics | – | NOT MODELLED |

### Tally (89 rows; row 45 bundles 5 assumed constants)

| Status | Rows |
|---|---|
| VERIFIED | 59 (incl. 2 VERIFIED-COND: rows 6, 14) |
| MISMATCH | 5 (rows 2, 24, 26, 28, 32) |
| DERIVED | 5 (rows 35, 46, 50, 57, 66) |
| ASSUMED | 13 rows (36, 39-43, 45, 59, 60, 72, 76, 79, 82); 17 values counting row 45 as 5 |
| PAPER | 3 (rows 37, 38, 44) |
| NOT MODELLED | 4 (rows 86-89) |
| Total | 59 + 5 + 5 + 13 + 3 + 4 = 89 |

Restricted to the 73 chip-level parameters the code uses (rows 1-36 and 47-85, excluding the arithmetic rows 50 and 66), the split is:

- 59 verified;
- 5 mismatched;
- 2 derived (rows 35, 57);
- 7 assumed (rows 36, 59, 60, 72, 76, 79, 82).

---

## 3. Mismatches, unverified values and their impact

I checked impact by re-running the affected model in memory with the corrected value. The experiment code was not changed. The scratch scripts sit outside the project: E1 offline on the cached mission (pool water, 27 °C); E2 and E4 closed-loop in Sim D, same seed as the report, 120 s for E2 and 60 s for E4.

### 3a. Could change a conclusion

| Flag | What is wrong | Sensitivity result | Effect on the report |
|---|---|---|---|
| **Reverse-recovery charge Qrr (rows 6, 14)** | Datasheet Qrr is specified at IF 50 A, 100 A/µs (BSC035) and 16 A, 300 A/µs (CSD19531). The exo's mean phase current is a few A, peaking at 30 A. Qrr is the largest Si loss term. | Inverter-loss ratio Si/GaN at 40 kHz: 3.72× baseline; 3.08× with BSC035 Qrr halved; 4.83× at the BSC035 max Qrr (244 nC); 2.42× with Si Qrr = 0 (lower bound). Best battery power Si vs GaN: 19.04 vs 17.66 W baseline; 18.43 vs 17.66 W with Qrr = 0. | The ranking (GaN < Si) holds in every case. The "3-5×" factor should read "about 2.4-4.8× depending on Si reverse recovery". The battery saving narrows from 1.4 W to 0.8-1.1 W. |
| **HX711 filter order (row 57)** | The HX711 does not publish its digital filter. Order 4 comes from the 400 ms settling spec, which is defined for reset or channel change, not for a step input. | Cable peak at 10 SPS: order 1 → 171.1 N (err rms 31.4 N), order 2 → 189.1 N (41.5), order 4 → 259.4 N (103.3). Ideal ADC 154.2 N (29.7). 80 SPS order 1 → 155.2 N. | "10 SPS breaks force control" holds qualitatively: at least +11% overshoot for any order. The 259 N figure is an upper bound tied to the assumed order. Report it as 171-259 N. |
| **Encoder noise and latency (rows 86-89)** | E4 models quantisation only. The datasheet noise for AS5047P (0.068° rms) is larger than 12-bit quantisation. The AS5600 filter adds 0.3-2.2 ms of lag. | Excess torque chatter over the 1.364 N·m reference, root-sum-square as in the report. 14-bit ideal 0.03. 14-bit + 0.068° noise 0.29 N·m. Adding one 0.5 ms control-step delay gives 0.65 N·m and +4.6% energy. 12-bit + 0.043° (fast filter) 0.22 N·m. 12-bit + 0.015° + 2 ms delay 0.30 N·m and +9.8% energy. For comparison, 10-bit quantisation 0.58 and 8-bit +13% energy. | Changes the E4 message. Above 12 bits, the encoder's noise and filter lag dominate, not its bit count. "14 bits is free" is true only for quantisation. A realistic AS5047P's chatter falls between that of an ideal 12-bit and an ideal 10-bit encoder. A slow-filtered AS5600 costs about 10% energy. Force tracking is still unaffected (143.1-143.3 N). |

### 3b. Real but do not change a conclusion

| Flag | Sensitivity result |
|---|---|
| EPC2302 Qgs 8.9 nC (not 7.0), tc 0.0076, RθJB 1.5 K/W (rows 26, 28, 32), applied together | Best battery 17.84 → 17.86 W; Tj 29.0 → 29.8 °C. |
| EPC2218 board-side RθJB 1.4 K/W (row 24) | Same class as above: under 1 K at these losses. The code should use RθJB for both GaN parts, because the network cools through the board. |
| BSC035 tc ×1.64 (max curve, row 2) | Si best 19.04 W unchanged; Tj +0.1 K. |
| Qsw definition: Infineon Qsw for BSC035 vs Qgd + Qgs/2 for the rest (row 4) | Using Qgd + Qgs/2 = 25 nC for BSC035: +0.01 W. |
| GaN dead time 15 ns (row 35). LunaDrive, a real GaN joint drive, uses 100 ns plus a Schottky. | GaN best 17.66 → 17.76 W; ratio at 40 kHz 3.72 → 3.12. |
| Si dead time 100 ns, the DRV8353 hardware default (row 34) | −0.03 W. |
| Gate current ig 0.5 A or 2 A instead of 1 A (row 36) | Si best 19.19 / 18.96 W; GaN 17.70 / 17.64 W. |
| Typical instead of max Rds for all four FETs | −0.04 to −0.05 W. |
| Motor L, pole pairs, ω_NL, KM2, P_IDLE, thermal constants (rows 39-45) | Not chip parameters. Pole pairs do not enter the losses. L sets ripple loss only. The thermal constants set absolute Tj. Every water case stays at or below 55 °C (worst: CSD19531 at 200 kHz in the pool); the still-air bench case reaches 105 °C. These are assumed-network values, not datasheet-backed. These would need a real motor datasheet; Wu et al.'s motor model is unidentified. |
| NAU7802 noise and order at 320 SPS (rows 59, 60) | Noise is irrelevant (E2 finding 3). Order 4 at 320 SPS gives a 12.5 ms window; even order 6 (18.75 ms) is well under the 50 ms window that costs only +2% at 80 SPS. Not run. |
| Consumer-IMU bias instability (rows 72, 76, 79, 82) | E3 found the error is set by the leg's own acceleration, not by chip noise or bias. A 2× change in assumed bias does not move it. Not re-run. |
| LSB210 tempco below its 15 °C compensated range (row 52) | The 3.03 N cold shift uses the ±spec outside its compensated range, so it is an estimate, not a bound. Effect in E2 is −3.6 N of cable peak (150.4 vs 154.0 N). |
| ADC LSB simplification (row 66) | About 2× coarser real LSB is still about 1e-4 N, far below noise. |

### 3c. Document and revision flags

- **ICM-42688-P:** audited against the Rev 1.2 mirror. TDK lists v1.9 as current. The noise and tempco values should be rechecked in v1.9 before citing.
- **MA730 and MPU-6050:** audited from third-party mirrors because the official PDFs were blocked or unavailable. The revision numbers match the official ones.
- **HX711:** no revision or date is printed. Cite as "Avia Semiconductor HX711 datasheet (undated)".
- **LSB210:** the research notes link item FSH04018. The drawing lists FSH03943 for the 100 lb (445 N) version that the code uses, so the citation should use FSH03943.
- **LSB210 immersion rating:** fresh water to 50 ft (about 15 m) for under one week. The Wu et al. device is rated to 0.5 MPa (about 50 m). The submersible cell is not rated for the device's depth. This is a hardware-validity point for the paper, not a simulation input.
- **Wu et al. paper constants (rows 37, 38, 44):** taken from Sim D's [PAPER] tags. The T-RO text was not reopened here.

---

## 4. Bottom line for the paper

- **Verified:** 59 of 89 audited rows match their datasheets (59 of the 73 chip-level parameters). That includes every FET Rds(on), gate charge and Coss value; every ADC rate, noise figure and the ADS settling orders; every IMU noise density; and all encoder resolutions.
- **Mismatches:** five, all minor and all in E1 thermal or switching detail. They are the EPC2302 Qgs and tc, the thermal path for both GaN parts, and the BSC035 tc.
- **Three modelling assumptions** carry the conclusions and should be stated as such in the paper:
  1. Si reverse recovery at datasheet test conditions sets the GaN advantage factor.
  2. The undocumented HX711 filter order sets the 259 N magnitude.
  3. Encoder noise and lag, which E4 omits, dominate over bit count above 12 bits.
