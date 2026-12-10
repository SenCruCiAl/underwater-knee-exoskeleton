# Electronics and semiconductor parameters for the underwater knee exoskeleton (E1-E4 parameterisation)

Scope: datasheet values and published comparisons for the 48 V (13S) BLDC inverter (Si vs GaN), the load-cell bridge ADC, the thigh/shank MEMS IMUs, the motor encoder, the STM32H743, the 18650 cells and the water-side thermal path. Researched 2026-12-04.

Method note: Most numbers below were read from manufacturer PDFs, downloaded and converted to text. Tables with jumbled columns were checked against rendered page images. Values marked "(graph)" were read off datasheet plots by eye, with roughly ±5 % reading error. Values marked "(search snippet)" come from search-engine summaries of the cited page, not from the PDF itself, so they have lower confidence.

---

## 1. Power devices for a 48 V, 10-30 A three-phase inverter (Si MOSFET vs GaN FET), plus gate drivers and dead time

### Takeaway
At 100 V, the GaN FETs (EPC2218, EPC2302, EPC2619, EPC2045, Infineon IGC033S10S1, TI LMG2100R044) have about the same Rds(on) as the best Si parts (OptiMOS 5/6, TI NexFET): 1.4-4.4 mΩ typ. The GaN parts have 5-10x lower Qg (6-23 nC at 5 V vs 37-118 nC at 10 V), Qgd of about 1-2.6 nC vs 6.6-17 nC, and Qrr = 0 vs 56-548 nC. Their Rds(on) rises with temperature about as much as Si does: roughly 1.5-1.7x at 125 °C for both EPC2218 and CSD19531Q5A. The costs of GaN are a higher reverse-conduction voltage (≈1.5-2.2 V vs ≈0.8 V for the Si body diode) and a 5 V gate with a +6 V absolute maximum.

### Cited findings

**Table 1a - GaN FETs (100 V class). All Rds(on) at VGS = 5 V, Tj = 25 °C.**

| Part | Rds(on) typ / max | Qg typ (max) | Qgs | Qgd | Qoss typ | Qrr | Coss typ | VGS(th) min/typ/max | VGS abs max | VSD (reverse cond.) | RθJC / RθJB / RθJA | Package |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EPC2218 [ds](https://epc-co.com/epc/Portals/0/epc/documents/datasheets/EPC2218_datasheet.pdf) | 2.4 / 3.2 mΩ (ID = 25 A) | 10.5 (13.6) nC @ VDS 50 V, ID 25 A | 3.2 nC | 1.5 nC | 46 nC @ 50 V | 0 | 562 pF @ 50 V; Coss(ER) 740, Coss(TR) 925 pF | 0.8 / 1.1 / 2.5 V | +6 / −4 V; VDS(tr) 120 V | 1.5 V @ IS 0.5 A; ≈2.2 V @ 25 A, 25 °C (graph Fig. 8) | 0.5 / 1.4 / 53 °C/W (RθJA on 1 in² 2 oz Cu, 1-layer FR4) | bumped die 3.5 × 1.95 mm |
| EPC2302 [ds](https://epc-co.com/epc/Portals/0/epc/documents/datasheets/EPC2302_datasheet.pdf) | 1.4 / 1.8 mΩ (ID = 50 A) | 23 (29) nC @ VDS 50 V, ID 50 A | not cleanly parsed | 2.3 nC | 85 (94) nC | 0 | ≈1000 pF (parsed; verify) | 0.8 / 1.3 / 2.5 V | +6 / −4 V | 1.5 V @ 0.5 A | RθJC(top) 0.2, RθJB(bottom) 1.5, RθJA 45 (JEDEC 51-2), 21 on EPC90142 EVB °C/W | 3 × 5 mm QFN, exposed top; datasheet says it "can operate with deadtime less than 10 ns" |
| EPC2619 [ds](https://epc-co.com/epc/Portals/0/epc/documents/datasheets/EPC2619_datasheet.pdf) | 3.3 / 4.2 mΩ (ID = 16 A) | 8.5 (10.3) nC | 2.2 nC | 1.0 nC | 27 nC | 0 | 350 pF; Coss(ER) 400, Coss(TR) 530 pF | 0.8 / 1.1 / 2.5 V | +6 / −4 V | 1.6 V @ 0.5 A | RθJC(top) 1, RθJB 2.6, RθJA 66 (JEDEC) / 46 (EPC90153 EVB) | die 2.5 × 1.5 mm; ID 29 A cont., 164 A pulsed. Datasheet: "Recommended dead time (half-bridge circuit) 30 ns for best efficiency"; lists "Motor drive", "Robots", "DC servo" as applications |
| EPC2045 [ds](https://epc-co.com/epc/Portals/0/epc/documents/datasheets/EPC2045_datasheet.pdf) | 5.6 / 7 mΩ (ID = 16 A) | 6 (7.8) nC | 1.9 nC | 0.8 nC | 25 nC | 0 | 295 pF; Coss(ER) 383, Coss(TR) 500 pF | 0.8 / 1.4 / 2.5 V | +6 / −4 V | 1.7 V @ 0.5 A | 1.4 / 8.5 / 64 °C/W | die 2.5 × 1.5 mm; ID 16 A cont., 130 A pulsed |
| Infineon CoolGaN 100 V G3 IGC033S10S1 [ds](https://www.infineon.com/assets/row/public/documents/24/49/infineon-igc033s10s1-datasheet-en.pdf) (Rev 1.1, 2025-04-22) | 2.4 / 3.3 mΩ (ID = 20 A) | — | 2.8 nC (Qg(th) 2.1) | 2.6 nC (Qsw 3.3) @ VDS 50 V, ID 20 A, VGS 0-5 V | 43 (47) nC | 0 | 540 (590) pF; Ciss 1200 (1400); Crss 6.1 (8.0) pF | 1.2 / 1.9 / 2.9 V | recommended VGS −4 … 5.0 (typ) … 5.5 V; pulsed ±6.5 V | not extracted | RθJC top 0.5 (0.6), bottom 1.9 (2.8); RθJA 60 (1s0p) / 38 (2s2p) °C/W | PG-TSON-6 3 × 5 mm, exposed die top; ID 76 A @ TC 25 °C; lists "Robotics and drones", "48V servo drive" |
| TI LMG2100R044 half-bridge + driver [ds](https://www.ti.com/lit/ds/symlink/lmg2100r044.pdf) (SNOSDF9B, Mar 2024) | HS FET 4.4 / 6.0 mΩ (I = 16 A, 25 °C) | QG 9.3 nC per FET (VDS 50 V, ID 16 A, VGS 5 V) | — | — | 55 (80) nC (HS + LS) | 0 (excl. bootstrap diode, 2 nC) | Ciss 1046 (1348) pF; Coss ≈364 (441) pF (parsed; verify) | integrated driver, 5 V bias | 90 V continuous / 100 V pulsed; 35 A | — | Thermal table garbled; plausible parse RθJA ≈ 29, RθJC(top) ≈ 0.7, RθJB ≈ 6.2 °C/W (verify) | 5.5 × 4.5 × 0.89 mm VQFN; propagation delay 33 ns typ / 50 max; HS-LS matching 2 ns; up to 10 MHz; app example uses 8 ns dead time; lists "Motor drives" |

- Rds(on) vs temperature for GaN: EPC2218 normalised Rds(on) ≈ 1.0 at 25 °C, ≈1.5 at 100 °C, ≈1.67 at 125 °C and ≈1.88 at 150 °C (graph, Fig. 9, ID = 25 A, VGS = 5 V). Fig. 8 shows reverse conduction starting at ≈1.7 V; at 125 °C the reverse I-V is less steep than at 25 °C. The datasheet notes that "Negative gate drive voltage increases the reverse drain-source voltage. EPC recommends 0 V for OFF." — [EPC2218 datasheet](https://epc-co.com/epc/Portals/0/epc/documents/datasheets/EPC2218_datasheet.pdf)
- Rise and fall times are not specified in EPC datasheets. They depend on the layout and gate loop. EPC recommends a vertical inner-layer "flux cancellation" layout (EPC90153 for EPC2619). — [EPC2619 datasheet](https://epc-co.com/epc/Portals/0/epc/documents/datasheets/EPC2619_datasheet.pdf)

**Table 1b - Si MOSFETs (100 V class). Rds(on) at Tj = 25 °C.**

| Part | Rds(on) typ / max | Qg typ (max) | Qgs | Qgd | Qoss | Qrr (conditions) | Coss / Ciss / Crss typ | VGS(th) min/typ/max | td(on) / tr / td(off) / tf | VSD typ / max | RθJC / RθJA | Package |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Infineon BSC035N10NS5 (OptiMOS 5) [ds](https://www.infineon.com/assets/row/public/documents/24/49/infineon-bsc035n10ns5-datasheet-en.pdf) (Rev 2.5, 2022-09-05) | 2.9 / 3.5 mΩ @ VGS 10 V, ID 50 A; 3.5 / 4.7 mΩ @ VGS 6 V, ID 25 A | 70 (87) nC @ VDD 50 V, ID 50 A, VGS 0-10 V | 22 nC (Qg(th) 14) | 14 (21) nC; Qsw 23 nC; Vplateau 4.5 V | 91 (121) nC @ 50 V | 122 (244) nC; trr 62 (124) ns @ VR 50 V, IF 50 A, di/dt 100 A/µs | 770 (1000) / 5000 (6500) / 34 (60) pF @ 50 V | 2.2 / 3.0 / 3.8 V | 22 / 13 / 47 / 15 ns (VDD 50 V, VGS 10 V, ID 50 A, RG,ext 3 Ω) | 0.82 / 1.1 V @ IF 50 A | RthJC (bottom) 0.5 typ / 0.8 max K/W; RthJC (top) 20 K/W; RthJA 50 K/W (PCB, 6 cm² Cu) | PG-TDSON-8 (SuperSO8 5 × 6); RG 1.5 Ω |
| Infineon ISC030N10NM6 (OptiMOS 6) [ds](https://www.infineon.com/assets/row/public/documents/24/49/infineon-isc030n10nm6-datasheet-en.pdf) (Rev 2.2, 2023-02-14) | 2.6 / 3.0 mΩ @ VGS 10 V, ID 50 A; 3.1 / 4.0 mΩ @ VGS 8 V, ID 25 A | 55 (69) nC @ VDD 50 V, ID 25 A | 18 (24) nC (Qg(th) 11) | 9.1 (14) nC; Qsw 16 nC; Vplateau 4.6 V | 101 (126) nC @ 50 V | 56 (84) nC, trr 46.5 ns @ 100 A/µs; 266 (399) nC, trr 25.5 ns @ 1000 A/µs (VR 50 V, IF 25 A) | 900 (1100) / 4000 (5200) / 15 (22) pF | 2.3 / 2.8 / 3.3 V | 11 / 4.5 / 22.5 / 5.3 ns (ID 25 A, RG,ext 1.6 Ω) | 0.82 / 1.0 V @ 50 A | RthJC 0.36 / 0.72 °C/W (bottom); 20 (top); RthJA 50 °C/W | PG-TDSON-8 FL; RG 1.05 Ω |
| TI CSD19531Q5A (NexFET) [ds](https://www.ti.com/lit/ds/symlink/csd19531q5a.pdf) (SLPS406B, 2014) | 5.3 / 6.4 mΩ @ VGS 10 V; 6.0 / 7.8 mΩ @ VGS 6 V (ID 16 A) | 37 (48) nC @ 10 V | 10.5 nC (Qg(th) 7.3) | 6.6 nC | 97 nC | 226 nC, trr 148 ns (VDS 50 V, IF 16 A, di/dt 300 A/µs) | 560 (728) / 2980 (3870) / 13 (16.9) pF | 2.2 / 2.7 / 3.3 V | 6.0 / 5.8 / 18.4 / 5.2 ns (VDS 50 V, VGS 10 V, IDS 16 A, RG 0 Ω) | 0.8 / 1.0 V | RθJC 1.0 max; RθJA 50 max (1 in² 2 oz Cu) °C/W | SON 5 × 6 mm |
| TI CSD19536KCS [ds](https://www.ti.com/lit/ds/symlink/csd19536kcs.pdf) | 2.3 / 2.7 mΩ @ VGS 10 V; 2.5 / 3.2 mΩ @ 6 V (ID 100 A) | 118 (153) nC | 37 nC (Qg(th) 24) | 17 nC | 335 nC | 548 nC, trr 110 ns (IF 100 A, 300 A/µs) | 1820 (2370) / 9250 (12000) / 47 (61) pF | 2.1 / 2.5 / 3.2 V | 14 / 8 / 38 / 5 ns | 0.9 / 1.1 V | RθJC 0.4; RθJA 62 °C/W | TO-220 |
| onsemi NTMFSC4D2N10MC [ds](https://www.onsemi.com/download/data-sheet/pdf/ntmfsc4d2n10mc-d.pdf) | 3.7 / 4.3 mΩ @ VGS 10 V, ID 44 A (front page also states "12 mΩ @ 6 V") | table columns garbled, not reliably extracted | — | — | — | trr 65.5 ns (IS 44 A, 100 A/µs) | — | 2.0-4.0 V | — | 0.85 V | RθJC 1.23 °C/W (as parsed) | DFN8 5 × 6.15 mm Dual Cool, 175 °C TJ |

- Si Rds(on) vs temperature: for CSD19531Q5A the normalised Rds(on) is ≈1.3 at 75 °C, ≈1.5 at 100 °C, ≈1.7 at 125 °C and ≈1.95 at 150 °C, almost the same at VGS 6 V and 10 V (graph, Fig. 8, ID 16 A). Fig. 9 shows the body-diode VSD falling as temperature rises. — [CSD19531Q5A datasheet](https://www.ti.com/lit/ds/symlink/csd19531q5a.pdf)
- For BSC035N10NS5 (Diagram 9, ID 50 A, VGS 10 V), the typ curve reads ≈2.6-2.9 mΩ at 25 °C, ≈3.6-3.8 mΩ at 100 °C, ≈4.3 mΩ at 125 °C and ≈5.3 mΩ at 150 °C. The max curve reads ≈6.5 mΩ at 150 °C (graph). Diagram 10: VGS(th) falls from ≈3.0 V at 25 °C to ≈2.2 V at 125 °C. — [BSC035N10NS5 datasheet](https://www.infineon.com/assets/row/public/documents/24/49/infineon-bsc035n10ns5-datasheet-en.pdf)

**Gate drivers and dead time**
- TI LMG1210 (GaN/MOSFET half-bridge driver): 200 V, 1.5 A peak source / 3 A peak sink, 10 ns typical propagation delay, 3.4 ns HS-LS matching, 4 ns minimum pulse, up to 50 MHz, 300 V/ns CMTI. Dead time is set by resistor from 0 to 20 ns per edge; minimum dead time is 0.8 ns typ (−0.55 to 3.1 ns) with Rext = 1.78 MΩ. An internal LDO provides a 5 V gate drive. — [LMG1210 datasheet](https://www.ti.com/lit/ds/symlink/lmg1210.pdf)
- TI DRV8353 (Si, three-phase "smart gate driver", 9-100 V): 50 mA-1 A peak source and 100 mA-2 A peak sink (IDRIVE). The SPI device offers dead time of 50 / 100 / 200 / 400 ns (DEAD_TIME 00b-11b); the hardware variant is fixed at 100 ns. It has optional triple low-side current-shunt amplifiers and a VGS handshake. — [DRV8353 datasheet](https://www.ti.com/lit/ds/symlink/drv8353.pdf)
- LMG2100R044 has an integrated driver: propagation delay 33 ns typ (50 ns max), 2 ns matching. The datasheet says the matched paths make dead times "< 10 ns" possible and shows 8 ns in an example. — [LMG2100R044 datasheet](https://www.ti.com/lit/ds/symlink/lmg2100r044.pdf)
- Reference designs use 12.5 ns dead band (TIDA-00909, LMG5200) and 16.6 ns (TIDA-010936, LMG2100R044). EPC motor demos use 14-50 ns, while the EPC webinar's MOSFET-style comparison point is 500 ns. — [TIDA-00909 guide](https://www.ti.com/lit/pdf/tiduce7); [TIDA-010936 guide](https://www.ti.com/lit/pdf/tiduf68); [EPC motor-drive webinar 2022](https://epc-co.com/epc/Portals/0/epc/documents/presentations/Motor%20Drive%20Webinar%2008172022.pdf)

### Inferences
- **Bus margin.** A 13S pack is 54.6 V at full charge. 100 V parts give about 1.8x margin. 80 V GaN parts (LMG5200, EPC2065) give only about 1.47x and are tighter during regenerative braking. LMG2100R044 is rated 90 V continuous.
- **E1 losses are tiny at this operating point (my first-order estimates, not from a source).** The operating point is ~0.3 A average and ~10 A peaks.
  - Si (BSC035N10NS5, about 3.8 mΩ at 100 °C): I²R at a 10 A instantaneous peak is ≈0.4 W per conducting FET.
  - Qrr loss: Qrr·Vbus·fsw = 122 nC × 48 V × 20 kHz ≈ 0.12 W per leg. This is an upper bound, because Qrr was specified at 50 A and 100 A/µs.
  - Qoss loss: ≈ 91 nC × 48 V × 20 kHz ≈ 0.09 W per leg.
  - GaN (EPC2218): Qrr = 0 and Qoss loss is ≈0.04 W per leg at 20 kHz.
  - Dead-time conduction at 10 A, 20 kHz: GaN ≈ 2 V × 10 A × 2 × 20 ns × 20 kHz ≈ 0.016 W, vs Si body diode ≈ 0.8 V × 10 A × 2 × 200 ns × 20 kHz ≈ 0.064 W.
  - So the whole inverter likely dissipates well under 1-2 W average with either technology. With RθJC ≈ 0.2-1 K/W, the junction-to-case rise is under 1 K. Junction temperature will be set by the PCB → TIM → capsule → water path, not by the die (see section 8).
- **Simulator parameters.** Model Rds(on)(T) ≈ Rds(on),25 × (1 + α(T − 25)) with α ≈ 0.5-0.7 %/K for both GaN and Si, from the 1.5-1.7x at 125 °C curves above. Use Qrr = 0 for GaN and Qrr ∝ IF for Si. Use VSD,GaN ≈ 1.7-2.2 V vs VSD,Si ≈ 0.8 V during the dead time.
- **E1 sweep values.** Sweep dead time from 10 to 500 ns and fsw over 20, 40, 100 kHz. The literature values below suggest GaN's system-level benefit comes from low dead time and high fsw, which reduce motor current ripple, torque ripple and DC-link capacitance, rather than from lower inverter loss at this low power.

### Gaps
- EPC datasheets give no rise/fall-time specs, so these must be modelled from Qgd/Igate or taken from EPC application notes.
- onsemi NTMFS 100 V charges (Qg, Qgd, Qoss, Qrr) could not be extracted cleanly; check the PDF directly.
- The ISC030N10NM6 Rds(on)-vs-Tj graph (page 8) was not read. Assume it behaves like BSC035N10NS5.
- The LMG2100R044 thermal-resistance table and Coss values came out garbled; verify them against the PDF.
- Infineon CoolGaN Qg total and VSD were not extracted.
- EPC2218 continuous and pulsed ID were not reliably parsed.

---

## 2. Published comparisons of GaN vs Si in 48 V motor drives (efficiency vs switching frequency, dead time), and GaN in exoskeletons or legged robots

### Takeaway
Vendor reference designs at 48 V show board-level GaN inverter efficiencies of 98.5-99.3% and losses that barely change between 40 and 100 kHz. The largest published "GaN benefit" is at system level: running at 100 kHz with 14 ns dead time, instead of 20 kHz with 500 ns, raised motor-plus-inverter efficiency from 65.3% to 71.8% in an EPC test. No exoskeleton paper using GaN inverters was found. The closest robotics work is a 2026 IROS paper on a GaN driver for dynamic robots and TI's humanoid-joint GaN notes.

### Cited findings
- **TI TIDA-00909** (LMG5200 80 V/10 A GaN half-bridges; 12-60 V; 7 Arms/10 A peak per phase):
  - Board losses at 7 Arms: 4.95 W at 40 kHz PWM and 5.65 W at 100 kHz.
  - Efficiency driving a Teknic servo at 83 W output: 94.3% at 40 kHz and 93.6% at 100 kHz.
  - Theoretical maximum at 48 V / 400 W: 98.7% at 40 kHz and 98.5% at 100 kHz.
  - Dead band 12.5 ns. Switch-node slew rate 50 V/ns, reduced to 5 V/ns at the motor terminals.
  - Efficiency was tested at 27 °C with 3.2 m/s fan airflow.
  - The guide states that "With a traditional low-voltage 48-V Si-FET inverter, the switching losses at 40-kHz PWM may already be significantly higher than the conduction losses".
  - [TIDA-00909 design guide (TIDUCE7)](https://www.ti.com/lit/pdf/tiduce7); [TIDA-00909 page](https://www.ti.com/tool/TIDA-00909)
- **TI TIDA-010936** (3 × LMG2100R044; 12-60 V; "up to 16 Arms continuous" at 25 °C ambient without heat sink; tested at 20-80 kHz PWM; dead time 16.6 ns):
  - Board losses at 14.8 Arms: 9.66 W at 40 kHz and 10.5 W at 80 kHz.
  - Calculated peak efficiency at 48 V: 99.3% at 40 kHz and 99.2% at 80 kHz.
  - The guide notes that "while the PWM switching frequency increases, the power losses of the board do not increase significantly".
  - Listed applications: humanoid robot joints, DC servo, surgical robots.
  - [TIDA-010936 guide (TIDUF68)](https://www.ti.com/lit/pdf/tiduf68); [TIDA-010936 page](https://www.ti.com/tool/TIDA-010936)
- **EPC system-level comparison** (36 V-class test, 400 rpm, 5 Arms):
  - "Inverter" at 20 kHz with 500 ns dead time, 660 µF electrolytic DC-link and 2.7 µH input filter: input 121.3 W, inverter output 119.6 W (98.5%), mechanical output 79.3 W, total efficiency 65.3% (motor 66.3%).
  - "GaN inverter" at 100 kHz with 14 ns dead time, 44 µF ceramic and no filter: input 113.3 W, inverter output 111.3 W (98.2%), mechanical output 81.4 W, total 71.8% (motor 73.1%).
  - The same deck shows that reducing dead time from 500 ns to 21 ns removes the 6th-harmonic torque ripple at 36 V, 5 Arms, 20 kHz.
  - Vendor presentation, not peer-reviewed. — [EPC Motor Drive Webinar, 17 Aug 2022](https://epc-co.com/epc/Portals/0/epc/documents/presentations/Motor%20Drive%20Webinar%2008172022.pdf)
- **EPC9167 / EPC9167HC** (6 or 12 × EPC2065 80 V eGaN):
  - At 48 VDC it delivers 18 Arms per phase without a heatsink, with a 50 °C rise from eGaN FET case to ambient.
  - With a heatsink: 25 Arms continuous and 35 Arms peak.
  - PWM frequencies up to 250 kHz.
  - Includes a FET-temperature sensor characterisation (case temperature vs sensor) and ΔT plots at 20/50/100 kHz with and without heatsink.
  - [EPC How2AppNote028 (e-bike inverter with EPC9167)](https://epc-co.com/epc/Portals/0/epc/documents/application-notes/How2AppNote028-How%20to%20Design%20an%20e-bike%20Motor%20Drive%20Inverter%20Using%20EPC9167%20and%20EPC9167HC.pdf)
- **EPC9173** (6 × EPC23101 GaN ICs): 48 V, 1.5 kW, up to 25 Arms per leg and up to 250 kHz with a passive heatsink. A later EPC deck lists 35 Arms, 20-250 kHz and 20-85 V, so the sources conflict (search snippet). The same search summary reports EPC's claim that Si MOSFET inverter losses rise with frequency "about five times faster" than GaN. — [DigiKey article](https://www.digikey.ca/en/articles/how-to-use-gan-power-devices-for-superior-mid-range-motor-inverters); [Würth/EPC 2024 motors-EMI slides](https://we-online.com/files/pdf1/epc_wurth-day_boston_part2_motors-emi_2024-10-22-boston-2024.pdf)
- **TI SNOAAB3, "Application of GaN FET in Humanoid Robots" (Jan 2025):** raising switching frequency from 10 to 20 kHz increases overall loss of a MOSFET-based driver by 20-30%; GaN's low switching loss addresses this (search snippet; the page body would not load). — [SNOAAB3](https://ti.com/document-viewer/lit/html/snoaab3)
- **Trade press:** TI GaN power stages for humanoid joints run PWM above 100 kHz and reduce footprint by more than 50% vs MOSFET alternatives (search snippet). — [Electronic Design](https://www.electronicdesign.com/technologies/power/video/55360272/electronic-design-ti-pushes-gan-power-devices-to-drive-motor-joints-in-humanoid-robots)
- **Robotics paper:** "LunaDrive: A Delay-Compensated High-Voltage GaN FET-Based Motor Driver for Dynamic Robots with Flat BLDC Motors" by Yuzaki, Suzuki, Tada, Konishi, Kawaharazuka and Okada (arXiv 2609.21818, submitted 18 Sep 2026, accepted IROS 2026). It runs at 96 V bus (≈100 V from 24S LiPo in the load-lifting test), 30 A continuous with heat sink, 80 A peak, and 3110 Hz maximum electrical frequency. The GaN part number, switching frequency and efficiency are not given in the abstract. — [arXiv abstract](https://arxiv.org/abs/2609.21818)

### Inferences
- **Average power is low.** The paper's assist profile (~0.3 A average, ~10 A peaks at 48 V) is far below the 7-16 Arms these boards are rated for, so the inverter-efficiency difference (≈98.5% vs ≈99%) is worth fractions of a watt.
- **Better metrics for E1.** A more defensible comparison for the paper is torque ripple from dead time, DC-link capacitor volume (ceramic vs electrolytic) and capsule ΔT, using the EPC 500 ns vs 14-21 ns data as the anchor.
- **Exoskeleton novelty.** Using a GaN inverter in an exoskeleton appears unreported, so it could be stated as a novelty, but only with the caveat that the search was not exhaustive.

### Gaps
- No peer-reviewed IEEE/arXiv paper giving a head-to-head 48 V Si-vs-GaN motor-inverter efficiency curve was retrieved. All quantitative comparisons above are vendor documents.
- EPC9145 specifications were not found.
- "TIDA-010936" exists (confirmed). The brief's suggested "TIDA-00909" turned out to be LMG5200-based, not a Si comparison.
- No exoskeleton paper using GaN drivers was found.

---

## 3. MEMS IMUs: noise, bias stability, ODR, orientation accuracy, and knee-angle accuracy from two IMUs

### Takeaway
Raw gyro noise density is 0.0028-0.008 °/s/√Hz for the listed parts and in-run bias stability is 6-8 °/h for Xsens and ADIS. At a 200 Hz loop this noise is negligible against a 1°-per-two-samples trigger slope. Trigger timing will instead be limited by sensor-fusion roll error (Xsens 0.2-0.5° RMS; BNO08x 1.5-2.5° non-heading) and by soft-tissue and mounting error. Two-IMU knee-angle RMSD vs optical motion capture is about 4-6° in walking.

### Cited findings

| IMU | Gyro noise density | Gyro bias stability / offset | Accel noise density | ODR / bandwidth | Fused orientation accuracy | Source |
|---|---|---|---|---|---|---|
| Xsens MTi-3 (AHRS) | 0.003 °/s/√Hz | in-run 6 °/h; range 2000 °/s; BW 230 Hz | 70 µg/√Hz (range 16 g) | up to 1 kHz | roll/pitch 0.5° RMS, yaw 2° RMS | [MTi-3 leaflet 2025](https://www.xsens.com/hubfs/MTi%20product%20leaflet_07022025_MTi-3.pdf) |
| Xsens MTi-630 (AHRS) | 0.007 °/s/√Hz | in-run 8 °/h; 2000 °/s; BW 520 Hz | 60 µg/√Hz; accel in-run 10 (x,y) / 15 (z) µg; BW 500 Hz | up to 2 kHz (400 Hz SDI) | roll/pitch 0.2° RMS, heading 1° RMS; IP51, −40 to 85 °C | [MTi-630 leaflet 2025](https://www.xsens.com/hubfs/MTi%20product%20leaflet_07022025_MTi-630.pdf) |
| Xsens MTi-680 (RTK GNSS/INS) | 0.007 °/s/√Hz | 8 °/h | 60 µg/√Hz | — | roll/pitch 0.2° RMS, yaw 0.5° RMS | [MTi-680 leaflet 2025](https://www.xsens.com/hubfs/MTi%20product%20leaflet_07022025_MTi-680.pdf) |
| Bosch BMI270 | 0.007 °/s/√Hz (performance mode "typ. < 7 mdps/√Hz") | — | 160 µg/√Hz (0.16 mg/√Hz, ±8 g, normal mode) | gyro 25-6400 Hz; accel 0.78-1600 Hz | n/a (raw IMU) | [BMI270 datasheet](https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bmi270-ds000.pdf) |
| CEVA/Hillcrest BNO085/BNO086 | — | — | — | rotation vector up to 1 kHz (gyro RV) | Rotation Vector: dynamic 3.5°, static 2.0°. Game RV: dynamic non-heading 2.5°, static 1.5°, heading drift 0.5°/min. Gravity static 1.5°. Gyro dynamic 3.1 °/s. Figures were generated by simulation over 210 characterised devices; "In practice the rotation vector is typically accurate to 5°" | [BNO08X datasheet v1.17](https://www.ceva-ip.com/wp-content/uploads/BNO080_085-Datasheet.pdf) |
| TDK ICM-42688-P | 2.8 mdps/√Hz | — | 70 µg/√Hz | ranges ±15.6 to ±2000 dps | n/a | [TDK product page](https://invensense.tdk.com/products/motion-tracking/6-axis/icm-42688-p/) |
| TDK ICM-45686 | 3.8 mdps/√Hz (search snippet) | — | 70 µg/√Hz (70-110 depending on FS) | — | n/a | [ICM-456xy product brief](https://invensense.tdk.com/wp-content/uploads/2023/05/pb-000109_icm-456xy-product-brief.pdf); [TDK page](https://adm.invensense.tdk.com/icm-45686) |
| ST LSM6DSV16X | 2.8 mdps/√Hz (high-performance mode, independent of ODR/FS up to ±2000 dps); LP-mode RMS 60 mdps | — | 60 µg/√Hz HP mode; 100 µg/√Hz normal mode | — | n/a (has on-chip sensor fusion) | [LSM6DSV16X datasheet](https://www.st.com/resource/en/datasheet/lsm6dsv16x.pdf) |
| ST ISM330DHCX | 5 typ / 8 max mdps/√Hz; LP RMS 70 mdps | zero-rate ±1 typ / ±3 max dps; tempco ±0.005 dps/°C typ | 60 typ / 100 max µg/√Hz; zero-g ±10 typ / ±65 max mg | ±125 to ±4000 dps | n/a | [ISM330DHCX datasheet](https://www.st.com/resource/en/datasheet/ism330dhcx.pdf) |
| ADI ADIS16470 | 0.008 °/s/√Hz rms | in-run 8 °/h (search snippet) | not found | — | n/a | [ADIS16470 page](https://www.analog.com/en/products/adis16470.html) |

- Two-IMU knee flexion vs optical/markerless capture: a 2025 study of 10 healthy adults with thigh and shank IMUs reported RMSD 4.4-6.0° for walking and 5.4-9.4° for running, with correlation R ≥ 0.9. The values come from the abstract via search snippet; the full text was behind a bot check. The title is "Body-worn inertial measurement units track knee flexion angles with similar accuracy to optical motion capture" (medRxiv DOI 10.1101/2025.10.20.25338317). — [PMC12633563](https://pmc.ncbi.nlm.nih.gov/articles/PMC12633563/)
- Reviews that tabulate IMU-vs-optical knee-angle accuracy: Weygers et al. 2020, Sensors 20(3):673, on lower-limb kinematics, uses optical capture as the reference. Poitras et al. 2019, Sensors 19(7):1555, covers validity and reliability for joint angles. Neither table could be opened (MDPI 403). — [Weygers 2020](https://www.mdpi.com/1424-8220/20/3/673); [Sensors 19:1555](https://www.doi.org/10.3390/S19071555)

### Inferences
- **Trigger slope.** The trigger "slope < 1° over two samples at 200 Hz" equals |dθ/dt| < 100 °/s if two samples span 10 ms, or < 200 °/s if they span one 5 ms interval.
- **Gyro noise is negligible.** At 0.003-0.008 °/s/√Hz and a 100 Hz bandwidth, rate noise is ≈0.03-0.08 °/s rms per IMU and ≈√2 times larger for the thigh-minus-shank difference. The angle noise integrated over 5-10 ms is under 0.001°, which is negligible.
- **Dominant E3 noise.** The main noise source in E3 should be the fusion filter's roll error: 0.2-0.5° RMS per Xsens unit (≈0.3-0.7° for the difference) and 1.5-2.5° for BNO08x game RV. Its step-like accelerometer corrections during swing are what could fire false "slope" triggers.
- **Offsets.** The 4-6° walking RMSD is mostly offset or soft-tissue error. That matters for the 45-75° window check, not for the slope.
- **Suggested E3 model.** Model the knee angle as θ_true + bias (σ ≈ 3-5°) + coloured fusion noise (σ ≈ 0.3-2.5°, bandwidth ≈ 1-10 Hz) + white gyro-integrated noise from the table. Then measure trigger-time jitter.
- **Underwater caution.** The MTi-630 is IP51, so underwater it needs its own housing. Magnetometer-based heading (BNO08x Rotation Vector) is unreliable near the motor and aluminium, so use game or non-heading modes. Roll is what the paper uses, so this is acceptable.

### Gaps
- MTi-3 accelerometer in-run bias was not cleanly parsed.
- ADIS16470 angle random walk and accelerometer noise density, and all ADIS16500 numbers, were not retrieved (analog.com timed out).
- No ODR figures were retrieved for the ST parts.
- No underwater IMU knee-angle validation was found.
- Which Xsens model the Wu et al. 2025 paper used is not confirmed here.

---

## 4. Bridge ADCs (data rate, noise vs rate, filter settling) and the Futek LSB210 load cell

### Takeaway
The plan's "HX711-class, ≥200 samples/s" cannot be met by the HX711, which offers only 10 or 80 SPS and settles in 50 ms at 80 SPS. The NAU7802 reaches 320 SPS. ADS1220 (≤2 kSPS, single-cycle settling), ADS1261 (≤40 kSPS) and ADS131M04 (≤64 kSPS, simultaneous) all exceed 200 SPS with sub-µV noise at gain 128. With the LSB210 100 lb (445 N) cell at 2 mV/V, ADC noise maps to only about 0.003-0.05 N rms. Force accuracy will be limited by the load cell itself: 0.2% RO nonlinearity and hysteresis (≈0.9 N), plus a zero tempco of 0.04% RO/°C, at 10 °C water, which is below its 15-72 °C compensated range.

### Cited findings

**Futek LSB210 "Submersible Jr." miniature S-beam** — [FUTEK LSB210 datasheet (copy)](https://www.labima.unifi.it/upload/sub/Strumentazione/Manuali/MiniCellaFutek-lsb210.pdf); [FUTEK store page](https://www.futek.com/store/load-cells/s-beam-load-cells/submersible-miniature-s-beam-LSB210/FSH04018)
- Capacities and accuracy:
  - 100 g (1 N): 1 mV/V, NL 3% RO, hysteresis 5% RO.
  - 2 lb (8.9 N): 2 mV/V, NL 0.5%, hysteresis 1%.
  - 10 lb (44.5 N): 2 mV/V, NL 0.2%, hysteresis 0.2%.
  - **100 lb (445 N, item FSH03943): 2 mV/V rated output, nonlinearity 0.2% RO, hysteresis 0.2% RO, zero return 0.2% RO, creep (10 min) 0.2% RO.**
- Environmental: IP68. "Up to 50 ft in fresh water for less than one week." Operating temperature −17 to 72 °C. Compensated range only 15 to 72 °C. Zero tempco ±0.04% RO/°C; span tempco ±0.08% of load/°C.
- Electrical: excitation 10 VDC max; calibrated at 5 VDC; bridge 350 Ω nominal (1000 Ω for the 100 g version); safe overload 1000% RO.
- Mechanical: material is anodised aluminium (100 g-10 lb) or 17-4 PH stainless steel (100 lb); weight 9 g (100 g-10 lb) or 26 g (100 lb). The store page gives capacities from 100 g to 100 lb.
- Natural frequency is not listed.

**ADC table (noise is input-referred at PGA gain 128 unless noted)**

| ADC | Max data rate | Noise vs rate | Settling / filter | Source |
|---|---|---|---|---|
| Avia HX711 | 10 or 80 SPS (pin-selected); fclk/1,105,920 or fclk/138,240 with external clock | 50 nV rms @ 10 SPS; 90 nV rms @ 80 SPS (gain 128); offset drift ±6 nV/°C, gain drift ±5 ppm/°C | output settling 400 ms @ 10 SPS, 50 ms @ 80 SPS; full-scale ±0.5(AVDD/gain) | [HX711 datasheet](https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf) |
| Nuvoton NAU7802 | CRS = 10/20/40/80/**320** SPS | 50 nV rms @ 10 SPS; 150 nV rms @ 80 SPS (gain 128); up to 23-bit ENOB; −3 dB BW 18.17 Hz (10 SPS) | FIR filter with 50/60 Hz notch; 320 SPS noise and settling not found | [NAU7802 datasheet v1.7](https://cdn.sparkfun.com/assets/e/c/8/7/6/NAU7802_Data_Sheet_V1.7.pdf) |
| TI ADS1220 | 2 kSPS (turbo) | Normal mode, int. ref 2.048 V, gain 128, µVrms (µVpp): 20 SPS 0.09 (0.41); 45 SPS 0.12; 90 SPS 0.18; 175 SPS 0.26; 330 SPS 0.34 (1.99); 600 SPS 0.55; 1000 SPS 0.70 (4.01). Turbo mode, gain 128: 40 SPS 0.09; 180 SPS 0.24; 660 SPS 0.41; 1200 SPS 0.57; 2000 SPS 0.82 (5.81). Effective resolution 18.5 bits @ 20 SPS, 15.5 bits @ 1000 SPS | single-cycle-settling digital filter (latency ≈ 1 conversion period) | [ADS1220 datasheet](https://www.ti.com/lit/ds/symlink/ads1220.pdf) |
| TI ADS1232 / ADS1234 (ADS123x) | 10 or 80 SPS | 17 nV rms @ 10 SPS and 44 nV rms @ 80 SPS (gain 128); 19.2 noise-free bits @ gain 64; gains 1/2/64/128 | — | [ADS1232 datasheet](https://www.ti.com/lit/ds/symlink/ads1232.pdf) |
| TI ADS131M04 (4-ch simultaneous) | up to 64 kSPS | gain 128, fCLKIN 8.192 MHz, µVrms: 0.25 kSPS 0.42; 0.5 kSPS 0.57; 1 kSPS 0.77; 2 kSPS 1.00; 4 kSPS 1.20; 8 kSPS 1.69; 16 kSPS 2.40; 32 kSPS 3.42; 64 kSPS 5.58 | sinc3 (+ sinc1 averager) and fast-settling path; group delay not extracted | [ADS131M04 datasheet](https://www.ti.com/lit/ds/symlink/ads131m04.pdf) |
| TI ADS1261 | 2.5 SPS - 40 kSPS | headline 30 nVrms @ 20 SPS, gain 128. Table (int. 2.5 V ref), gain 128, µVrms: 100 SPS sinc4 0.039; 400 SPS sinc4 0.077 (0.57 pp); 1200 SPS sinc4 0.13; 2400 SPS sinc4 0.19; 4800 SPS sinc4 0.27; 7200 SPS sinc4 0.32 | sinc1-sinc4 / FIR; single-cycle-settling mode; offset drift 1 nV/°C, gain drift 0.5 ppm/°C | [ADS1261 datasheet](https://www.ti.com/lit/ds/symlink/ads1261.pdf) |
| TI ADS1263 | 2.5 - 38,400 SPS, 32-bit (plus aux 24-bit) | 7 nVrms @ 2.5 SPS, gain 32 | single-cycle settled conversions | [ADS1263 datasheet](https://www.ti.com/lit/ds/symlink/ads1263.pdf) |
| ADI AD7124-4 | 9.38 - 19,200 SPS (full power) | 23 nV rms @ 9.4 SPS, gain 128 (full power); 24 / 20 nV rms quoted for low and mid power (search snippet) | sinc4 / sinc3 / post-filters; single-cycle settling at 25 SPS with 50/60 Hz rejection | [AD7124-4 page](https://www.analog.com/en/products/ad7124-4.html) |

### Inferences
- **Scale factor.** At 5 V excitation, the 445 N LSB210 outputs 10 mV full scale, which is ≈22.5 µV/N. The 160 N target gives ≈3.6 mV and the 250 N design load ≈5.6 mV.
- **ADC noise expressed in force (rms):**

  | ADC and rate | Noise (rms) | Force noise (rms) |
  |---|---|---|
  | HX711 @ 80 SPS | 90 nV | ≈0.004 N |
  | ADS1220 @ 1 kSPS | 0.70 µV | ≈0.031 N |
  | ADS1220 @ 2 kSPS (turbo) | 0.82 µV | ≈0.036 N |
  | ADS1261 @ 1200 SPS | 0.13 µV | ≈0.006 N |
  | ADS131M04 @ 4 kSPS | 1.2 µV | ≈0.053 N |

  All of these are far below the cell's 0.2% RO nonlinearity and hysteresis of ≈0.89 N each. For E2, the resolution axis matters much less than the sample-rate and latency axis.
- **Latency.** HX711 delivers one sample every 12.5 ms at 80 SPS, so the 200 Hz loop sees stale force data for 2-3 cycles, and it takes 50 ms to settle. NAU7802 at 320 SPS gives ≈3.1 ms. ADS1220 or ADS1261 at ≥1 kSPS with single-cycle settling gives ≤1 ms.
- **Suggested E2 sweep.** Use rates of 10, 80, 320, 1000 and 2000 SPS with latency = 1/DR for single-cycle filters and settling = 4/DR as the HX711 case. Add a load-cell error model of NL 0.2%, hysteresis 0.2%, creep 0.2%, plus temperature terms.
- **Temperature error dominates.** Going from 27 °C pool to 10 °C open water (ΔT = 17 K), the zero shift is ≈0.04% × 445 N × 17 ≈ 3.0 N unless the cell is re-zeroed. Span error is ≈0.08% × 17 ≈ 1.4% of load, or ≈2.2 N at 160 N. Both are extrapolated, because 10 °C is outside the 15-72 °C compensated range. Thermal drift is therefore the dominant force error underwater, not ADC resolution. The fresh-water rating of 50 ft for under one week also does not cover sea-water use.

### Gaps
- No noise figure for NAU7802 at 320 SPS, and no filter settling time.
- No ADS131M04 group-delay number.
- No AD7190 data was retrieved (analog.com PDFs timed out). AD7124-4 noise at high data rates was not obtained.
- No ADS1231 datasheet was fetched (assumed similar to ADS1232).
- LSB210 natural frequency and sea-water/IP68 test depth are not stated beyond the fresh-water line.

---

## 5. Magnetic motor encoders: resolution, INL, latency, maximum speed

### Takeaway
14-bit on-axis sensors (AS5047P, MA730) give 0.022° per LSB at the motor, or 0.0037° at the 6:1 output. INL of about ±0.8-1.2° at the motor becomes about ±0.13-0.2° at the output. SPI latency of about 0.1 ms is negligible against a 5 ms loop.

### Cited findings
- **ams/Infineon AS5047P:**
  - 14-bit core resolution. ABI output programmable from 100 to 4096 steps per revolution (up to 4000 steps / 1000 pulses in binary mode).
  - Up to 28 krpm, with DAEC dynamic angle error compensation "with almost 0 latency".
  - INL: optimum ±0.8°; ±1° over temperature; ±1.2° assuming an N35H magnet (D 8 mm, H 3 mm) with 500 µm x/y displacement.
  - RMS output noise (1σ) 0.068° on SPI and also 0.068° on PWM.
  - System propagation delay 90-110 µs for an SPI read; 1.5-1.9 µs at the ABI/UVW outputs.
  - Ambient temperature −40 to 125 °C.
  - [AS5047P datasheet (Infineon-hosted legacy ams)](https://www.infineon.com/row/public/documents/24/49/infineon-as5047p-datasheet-en.pdf)
  - Dynamic angle error (search snippet of datasheet v2-00): 0.02° at 1700 rpm, 0.18° at 14,500 rpm, 0.175° at 25k rad/s² constant acceleration. — [ams AS5047P page](https://ams-osram.com/as5047p)
- **AS5600:** 12-bit programmable contactless sensor with 12-bit DAC/PWM output, i.e. 0.088° per LSB. — [AS5600 datasheet](https://www.infineon.com/assets/row/public/documents/24/49/infineon-as5600-datasheet-en.pdf)
- **MPS MA730:** 14-bit digital contactless angle sensor with ABZ and PWM (and SPI) outputs, rated for 0-60,000 rpm. One distributor table lists "Latency (µs): 10" (unverified, distributor). The datasheet PDF's specification tables are images and could not be extracted. — [EPS Global listing](https://www.epsglobal.com/products/semiconductors/motor-drivers/position-sensors/ma730-14-bit,-digital,-contactless-angle-sensor-wi); [MA730 r1.1 PDF](https://www.monolithicpower.com/pub/media/document/MA730_r1.1.pdf)

### Inferences
- **E4 quantisation.** 14-bit gives 360/16384 = 0.022° at the motor. Finite-difference velocity at 200 Hz then has a quantisation step of 4.4 °/s at the motor (0.73 °/s at the output).
- **E4 velocity noise.** AS5047P noise of 0.068° rms gives ≈√2 × 0.068 / 0.005 ≈ 19 °/s rms of velocity noise at the motor if differentiated over 5 ms, or ≈3.2 °/s at the output. Velocity estimation therefore needs filtering or a higher-rate encoder loop (e.g. 10-20 kHz in the FOC driver).
- **INL harmonic.** INL repeats once per motor revolution, so it appears 6 times per output revolution through the 6:1 gear.
- **Sweep values.** Sweep 10, 12, 14 and 16 bits (AS5600, AS5047P/MA730, higher-resolution iC-Haus).

### Gaps
- MA730/MA732 INL, latency and effective resolution were not confirmed.
- AS5048A was not retrieved (the URL returned HTML).
- No iC-Haus part was researched.

---

## 6. MCU: STM32H743

### Takeaway
The STM32H743 is a 480 MHz Cortex-M7 with a double-precision FPU and three 16-bit ADCs (up to 3.6 MSPS). A 200 Hz outer loop gives a budget of 2.4 million cycles per period, which is ample.

### Cited findings
- 32-bit Arm Cortex-M7 at up to 480 MHz, 1027 DMIPS (2.14 DMIPS/MHz, Dhrystone 2.1).
- Double-precision FPU and L1 cache (16 KB data + 16 KB instruction).
- Up to 2 MB flash and up to 1 MB RAM, including 192 KB TCM (64 KB ITCM + 128 KB DTCM) and up to 864 KB user SRAM.
- Analog: 3× ADCs with 16-bit maximum resolution (up to 36 channels, up to 3.6 MSPS); 2× 12-bit DACs (1 MHz).
- [STM32H743 datasheet](https://www.st.com/resource/en/datasheet/stm32h743zi.pdf)

### Inferences
- At 480 MHz a 5 ms period is 2.4 × 10⁶ cycles. Fusion, the trigger logic and a force PID together use a negligible fraction of this. The FOC current loop (10-40 kHz) is usually run on the driver MCU or in the same H7 timer ISR.
- The on-chip 16-bit SAR ADC is not suitable for the load cell without an instrumentation amplifier. A dedicated ΔΣ bridge ADC (section 4) is the better choice.

### Gaps
- No published timing budget for exoskeleton loops on the H743 was found.
- ADC ENOB at 16 bits was not extracted.

---

## 7. Li-ion 18650 cells for the 13S pack

### Takeaway
Only partial data was found. Molicel P28A is specified at 2800 mAh, 35 A maximum discharge and 20 mΩ DC internal resistance (10 A, 1 s). Samsung 30Q and Sony VTC6 measured about 12.8 mΩ AC IR in a forum test. No 10 °C performance data was retrieved.

### Cited findings
- Molicel P28A: 2800 mAh, 35 A maximum continuous discharge, DC internal resistance 20 mΩ (at 10 A for 1 s) (retailer listing of manufacturer spec, search snippet). — [18650BatteryStore P28A](https://www.18650batterystore.com/products/molicel-p28a)
- An independent reviewer reports the P28A "got hot at 30 A" and stopped the test early. — [lygte-info P28A review](https://lygte-info.dk/review/batteries2012/Molicel%20INR18650-P28A%202800mAh%20(Gray)%20UK.html)
- Forum AC-IR measurements: Sony VTC6 12.83 mΩ, Samsung 30Q 12.78 mΩ. Method not stated, so not comparable with DCIR. — [BudgetLightForum IR thread](https://budgetlightforum.com/t/test-many-high-drain-batteries-internal-resistance/47767)

### Inferences
- **Capacity mismatch.** The brief's 13S, 2600 mAh, ~125 Wh pack (13 × 3.6 V × 2.6 Ah ≈ 122 Wh) does not match the 2800-3000 mAh cells listed. Either a 2600 mAh cell was used or capacity is derated.
- **Sag.** With 20 mΩ DCIR per cell, a 13S1P string has ≈0.26 Ω plus interconnects. A 10 A peak therefore sags ≈2.6 V, which is negligible for the inverter but relevant for E1 bus-voltage modelling.
- **Cold water.** Cold water (10 °C) will raise DCIR. No numbers were found, so treat this as a parameter to sweep (e.g. ×1.3-×2).

### Gaps
- No manufacturer datasheets for P30B, 30Q, 35E or VTC6 were retrieved.
- No DCIR or capacity data at 10 °C was found.
- Maximum continuous current for 30Q, 35E and VTC6 was not verified from primary sources.

---

## 8. Thermal: water-side heat transfer coefficient, TIMs, underwater electronics thermal studies

### Takeaway
Textbook ranges for water are h ≈ 50-1000 W/m²K for free convection and 100-20,000 W/m²K for forced convection. Even at the low end, the water side of an aluminium capsule is a small thermal resistance compared with the internal air gap and PCB spreading path. One subsea study found that spreading resistance in the mounting plate and cabinet walls is a significant part of the total.

### Cited findings
- Incropera (6th ed.) typical h, as reproduced in a course handout: free convection, liquids 50-1000 W/m²K; forced convection, liquids 100-20,000 W/m²K; free convection, gases 2-25 W/m²K. — [Michigan Tech handout](https://pages.mtu.edu/~fmorriso/cm3120/typical_values_heat_transfer_coefficient.pdf)
- ASHRAE Fundamentals gives free convection in liquids as 10-1000 W/m²K and forced as 50-20,000 W/m²K (search snippet). — [ASHRAE Handbook Ch. 4](https://handbook.ashrae.org/Handbooks/F21/SI/F21_Ch04/F21_Ch04_si.aspx)
- Use vertical-plate (Churchill-Chu) correlations with h = Nu·k/H; water has Pr ≈ 6. — [SFU natural convection notes](https://www.sfu.ca/~mbahrami/ENSC%20388/Notes/Natural%20Convection.pdf); [COMSOL HTC docs](https://doc.comsol.com/6.4/doc/com.comsol.help.heat/heat_ug_theory.07.100.html)
- A TU Delft analytical thermal model for submerged power electronics, validated experimentally, found that thermal spreading resistance in the mounting plate and cabinet walls contributes significantly to the total thermal resistance, and argued for passive cooling subsea (search snippet). — [TU Delft repository](https://repository.tudelft.nl/file/File_dfa43572-47fe-4604-b326-a813f0b8c461)
- A UConn UUV communications-housing design (acetal) kept electronics within 7 °C of ambient at 200 m (search snippet). — [UConn senior design 2021](https://seniordesignday.engr.uconn.edu/seniorprojectpt/senior-design-2021-mechanical-engineering-team-21)
- Blue Robotics practitioners report that aluminium tubes with good thermal contact to heat sources dissipate large amounts of heat. — [Blue Robotics forum](https://discuss.bluerobotics.com/t/heat-from-electronic-parts-inside-watertight-enclosure/168)
- EPC9167 reached a 50 °C case-to-ambient rise at 18 Arms in air without a heatsink. — [EPC How2AppNote028](https://epc-co.com/epc/Portals/0/epc/documents/application-notes/How2AppNote028-How%20to%20Design%20an%20e-bike%20Motor%20Drive%20Inverter%20Using%20EPC9167%20and%20EPC9167HC.pdf)

### Inferences
- **Water side.** For a capsule wetted area of ~0.03 m², R_water = 1/(hA) ≈ 0.03-0.7 K/W across h = 50-1000 W/m²K. Even 5 W of loss raises the wall by under 3.5 K above the water.
- **Internal path.** If the inverter board is not clamped to the wall, internal air convection (2-25 W/m²K) dominates the junction temperature. E1 should therefore model R_jc → R_board/TIM → R_wall → R_water in series and sweep the TIM/contact term.
- **Cold-water benefit.** At 10 °C water, Si vs GaN junction-temperature differences will be a few kelvin at most for this duty cycle.
- **Rds(on) feedback.** The 1.5-1.7x Rds(on) rise at 125 °C will not be reached. At the likely Tj of 15-40 °C, Rds(on) stays within about 0.9-1.1x of its 25 °C value.

### Gaps
- No measured h for a wearable capsule in slowly moving water (0.1-1 m/s) was found. Use cylinder crossflow or mixed-convection correlations.
- No thermal-interface-material datasheet values were retrieved; typical gap pads would need a vendor datasheet.
- No underwater-exoskeleton electronics thermal study was found.

---
Skipped / not verified: analog.com PDFs (ADIS16470/16500, AD7124, AD7190) and the MPS MA730 tables could not be downloaded or parsed. Graph-read values (Rds(on)(T), VSD) carry about ±5% reading error. Search-snippet items are lower confidence than PDF-extracted values.
