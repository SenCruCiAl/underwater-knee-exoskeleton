# Device classes (Part B)

Machine-readable copy: `device_classes.json` (same content). Each parameter is {value, unit, source, tag}. Tags: datasheet, paper, press, estimate. A blank value means the sources read do not publish it; nothing was invented. Research date 2026-12-04.

## Underwater hip exoskeleton (DiveMate class)

References: Zhou et al., DiveMate, arXiv 2606.11704 (v2 Oct 2026); SmartBot 2026, doi 10.1002/smb2.70066

| Parameter | Value | Unit | Tag | Source | Note |
|---|---|---|---|---|---|
| motor_model | custom brushless stator/rotor with integrated driver |  | paper | [link](https://arxiv.org/html/2606.11704) |  |
| motor_kt | null |  | unpublished | [link](https://arxiv.org/html/2606.11704) | not stated in the paper |
| motor_kv | null |  | unpublished | [link](https://arxiv.org/html/2606.11704) | not stated in the paper |
| phase_resistance | null |  | unpublished | [link](https://arxiv.org/html/2606.11704) | not stated in the paper |
| phase_inductance | null |  | unpublished | [link](https://arxiv.org/html/2606.11704) | not stated in the paper |
| pole_pairs | null |  | unpublished | [link](https://arxiv.org/html/2606.11704) | not stated in the paper |
| rotor_inertia | null |  | unpublished | [link](https://arxiv.org/html/2606.11704) | not stated in the paper |
| gear_ratio | 9 | :1 | paper | [link](https://arxiv.org/html/2606.11704) | single-stage reducer; output drives a carbon-fibre thigh rod directly |
| bus_voltage | 24 | V | paper | [link](https://arxiv.org/html/2606.11704) | battery nominal voltage; separate bus value not stated |
| battery | 24 V, 3000 mAh LiPo, about 1 h of diving |  | paper | [link](https://arxiv.org/html/2606.11704) |  |
| battery_wh | 72 | Wh | estimate | [link](https://arxiv.org/html/2606.11704) | 24 V x 3.0 Ah, my arithmetic |
| peak_torque_actuator | 30 | N*m | paper | [link](https://arxiv.org/html/2606.11704) | rated 22 N*m; no-load speed 12.5 rad/s |
| assist_torque_used | 22 | N*m | paper | [link](https://arxiv.org/html/2606.11704) | peak assist chosen by all participants |
| assist_timing | 10, 60, 0, 30 | % of kick cycle | paper | [link](https://arxiv.org/html/2606.11704) | trigonometric profile parameters as listed (offset, rise, hold, fall) |
| task_frequency | cycle duration 1.0-2.5 s (normal range) | s | paper | [link](https://arxiv.org/html/2606.11704) | mean cycle ~1.59 s (~0.63 Hz) back-calculated from MAE 0.09 s = 5.67% (estimate) |
| joint_angular_velocity | null |  | unpublished | [link](https://arxiv.org/html/2606.11704) | absolute kick velocity not in the main text; only +29.9% / +23.9% peak-velocity changes with assist; actuator no-load speed 12.5 rad/s bounds it |
| torque_sensing | motor-current based torque estimate, low-level PID |  | paper | [link](https://arxiv.org/html/2606.11704) |  |
| imu | Xsens MTi-3, one per thigh |  | paper | [link](https://arxiv.org/html/2606.11704) |  |
| encoder | null |  | unpublished | [link](https://arxiv.org/html/2606.11704) | not stated in the paper |
| control_loop_rates | PID torque loop 20 kHz; kinematics/phase 100 Hz; Wi-Fi link 100 Hz |  | paper | [link](https://arxiv.org/html/2606.11704) |  |
| communication | UART/RS-422 to surface buoy; Wi-Fi |  | paper | [link](https://arxiv.org/html/2606.11704) |  |
| enclosure_cooling | lip seal + O-rings, aluminium battery housing; seal held to 30 m |  | paper | [link](https://arxiv.org/html/2606.11704) | no depth rating or cooling design given |
| mass | 4.86 | kg | paper | [link](https://arxiv.org/html/2606.11704) | actuator 1.12 kg each; battery 1.22 kg |

## Land ankle exoskeleton (Dephy ExoBoot class, research versions)

References: Shepherd et al., IEEE RA-L 2022 (ExoBoot Model 504, fw v7.1); Lee, Pan, Rouse, Dephy Actuator Package (DAP) + T-motor U8-KV100 characterisation (NSF PAR 10297861); Nagaraja et al., Front. Bioeng. Biotechnol. 2025 (ExoBoot EB60)

| Parameter | Value | Unit | Tag | Source | Note |
|---|---|---|---|---|---|
| motor_model | T-motor U8-KV100 with Dephy Actuator Package (class proxy) |  | paper | [link](https://par.nsf.gov/servlets/purl/10297861) | the ExoBoot papers read do not name the ExoBoot motor; DAP is the same vendor's drive |
| motor_kt | 0.14 | N*m/A (q-axis) | paper | [link](https://par.nsf.gov/servlets/purl/10297861) | Table I; measured 0.141 |
| motor_kv | 100 | rpm/V | paper | [link](https://par.nsf.gov/servlets/purl/10297861) | from the motor designation U8-KV100 |
| phase_resistance | 186 | mOhm (terminal) | paper | [link](https://par.nsf.gov/servlets/purl/10297861) | Table I |
| phase_inductance | 138 | uH (terminal) | paper | [link](https://par.nsf.gov/servlets/purl/10297861) | Table I, value reported by Dephy |
| pole_pairs | 21 |  | paper | [link](https://par.nsf.gov/servlets/purl/10297861) |  |
| rotor_inertia | 0.12 | g*m^2 | paper | [link](https://par.nsf.gov/servlets/purl/10297861) |  |
| gear_ratio | null |  | unpublished | [link](https://par.nsf.gov/servlets/purl/10339662) | nonlinear unidirectional belt transmission; ratio not stated (Shepherd); 'flat cable transmission' (Nagaraja) |
| bus_voltage | 44.4 | V | estimate | [link](https://par.nsf.gov/servlets/purl/10339662) | two 22.2 V LiPo in series (paper); DAP bench bus 36 V (paper, DAP) |
| battery | two 22.2 V LiPo in series; capacity not stated |  | paper | [link](https://par.nsf.gov/servlets/purl/10339662) |  |
| battery_wh | null |  | unpublished | [link](https://exoskeletonreport.com/product/exoboot/) | not published for the research ExoBoot; consumer Sidekick quoted at ~8 km per charge (press) |
| peak_torque_actuator | 30 | N*m | paper | [link](https://par.nsf.gov/servlets/purl/10339662) | ~30 N*m plantarflexion; Nagaraja set max 35 N*m |
| assist_torque_used | 18-24 | N*m (average) | paper | [link](https://www.frontiersin.org/journals/bioengineering-and-biotechnology/articles/10.3389/fbioe.2025.1533001/full) |  |
| assist_timing | 3 N*m bias to 33% stance, peak at 84% stance; toe-off at 62% of stride |  | paper | [link](https://par.nsf.gov/servlets/purl/10339662) |  |
| task_frequency | null |  | unpublished | [link](https://par.nsf.gov/servlets/purl/10339662) | stride frequency not stated; walking 0.9-1.5 m/s (Shepherd), 1.34 m/s (Nagaraja) |
| joint_angular_velocity | null |  | unpublished | [link](https://par.nsf.gov/servlets/purl/10297861) | not stated; DAP rated for ~300 rad/s motor speed |
| torque_sensing | open-loop torque control via motor current; 12-bit drive current sensor |  | paper | [link](https://par.nsf.gov/servlets/purl/10339662) | current sensor detail from DAP paper |
| imu | built-in shank IMU (model not stated); DAP drive carries an MPU-9250 |  | paper | [link](https://par.nsf.gov/servlets/purl/10297861) |  |
| encoder | 14-bit absolute ankle encoder; AS5047P 14-bit motor encoder in DAP |  | paper | [link](https://par.nsf.gov/servlets/purl/10339662) |  |
| control_loop_rates | main loop 200 Hz (Raspberry Pi 4B); drive PWM 20 kHz, current 10 kHz, position 1 kHz |  | paper | [link](https://par.nsf.gov/servlets/purl/10297861) | 200 Hz from Shepherd; drive rates from DAP paper; current bandwidth > 320 Hz |
| communication | null |  | unpublished | [link](https://par.nsf.gov/servlets/purl/10339662) | not recorded |
| enclosure_cooling | null |  | unpublished | [link](https://par.nsf.gov/servlets/purl/10339662) | not stated |
| mass | 1.4 | kg per boot | paper | [link](https://par.nsf.gov/servlets/purl/10339662) | waist pack 1.9 kg |

## Land knee QDD exoskeleton on CubeMars AK80-9

References: Joshi et al., arXiv 2610.41981 (AK80-9 V3.0); Scheidl et al., Front. Robot. AI 2025, doi 10.3389/frobt.2025.1732294 (FAU Erlangen; one DLR co-author); CubeMars AK80-9 V3.0 KV100 product datasheet page

| Parameter | Value | Unit | Tag | Source | Note |
|---|---|---|---|---|---|
| motor_model | CubeMars AK80-9 V3.0 KV100 |  | paper | [link](https://arxiv.org/html/2610.41981) |  |
| motor_kt | 0.095 | N*m/A (motor side) | datasheet | [link](https://www.cubemars.com/product/ak80-9-v3-0-robotic-actuator.html) | convention differs from the DAP q-axis 0.14 N*m/A; do not mix |
| motor_kv | 100 | rpm/V | datasheet | [link](https://www.cubemars.com/product/ak80-9-v3-0-robotic-actuator.html) | KE 10 V/krpm |
| phase_resistance | 160 | mOhm (phase-to-phase) | datasheet | [link](https://www.cubemars.com/product/ak80-9-v3-0-robotic-actuator.html) |  |
| phase_inductance | 116 | uH (phase-to-phase) | datasheet | [link](https://www.cubemars.com/product/ak80-9-v3-0-robotic-actuator.html) |  |
| pole_pairs | 21 |  | datasheet | [link](https://www.cubemars.com/product/ak80-9-v3-0-robotic-actuator.html) | 36 slots, delta winding |
| rotor_inertia | 1118.3 | g*cm^2 | datasheet | [link](https://www.cubemars.com/product/ak80-9-v3-0-robotic-actuator.html) |  |
| gear_ratio | 9 | :1 | datasheet | [link](https://www.cubemars.com/product/ak80-9-v3-0-robotic-actuator.html) | Joshi says only 'low gear ratio'; Scheidl states 9:1 |
| bus_voltage | 22.2 | V | paper | [link](https://arxiv.org/html/2610.41981) | LiPo nominal; actuator rated 48 V (datasheet) |
| battery | 22.2 V LiPo, ~2 h estimated run time; capacity not stated |  | paper | [link](https://arxiv.org/html/2610.41981) |  |
| battery_wh | null |  | unpublished | [link](https://arxiv.org/html/2610.41981) | capacity not stated |
| peak_torque_actuator | 22 | N*m | datasheet | [link](https://www.cubemars.com/product/ak80-9-v3-0-robotic-actuator.html) | rated 9 N*m; Joshi clamps at 18 N*m (stock driver); Scheidl MD80 18 peak / 9 cont., 16 N*m ceiling |
| assist_torque_used | 15.7 +/- 1.7 | N*m | paper | [link](https://arxiv.org/html/2610.41981) | at 60.1% of the squat cycle |
| assist_timing | peak at 60.1 +/- 5.6% of squat cycle |  | paper | [link](https://arxiv.org/html/2610.41981) |  |
| task_frequency | squat 40 bpm metronome (each beat = direction change); sit-to-stand 20 bpm | bpm | paper | [link](https://arxiv.org/html/2610.41981) | 20 bpm from Scheidl; squat cycle ~3 s if one cycle = two beats (estimate) |
| joint_angular_velocity | null |  | unpublished | [link](https://arxiv.org/html/2610.41981) | not stated; knee ROM 0-120 deg; actuator no-load 570 rpm output (datasheet) |
| torque_sensing | none (no load cell); torque commanded through the stock driver |  | paper | [link](https://arxiv.org/html/2610.41981) |  |
| imu | 2x TDK ICM-20948 over SPI (thigh, shank) |  | paper | [link](https://arxiv.org/html/2610.41981) | Scheidl: BNO08X, offline only |
| encoder | integrated 16-bit magnetic encoder |  | datasheet | [link](https://www.cubemars.com/product/ak80-9-v3-0-robotic-actuator.html) | papers do not state model/resolution |
| control_loop_rates | Teensy 4.1 low level 1 kHz (~80 us); Jetson Orin Nano high level 100 Hz; round trip < 0.5 ms |  | paper | [link](https://arxiv.org/html/2610.41981) |  |
| communication | CAN to motor; CAN-FD low-high level; SPI to IMU |  | paper | [link](https://arxiv.org/html/2610.41981) |  |
| enclosure_cooling | null |  | unpublished | [link](https://arxiv.org/html/2610.41981) | not stated; structure printed in PAHT-CF; actuator has NTC (datasheet) |
| mass | 3.5 | kg bilateral | paper | [link](https://arxiv.org/html/2610.41981) | actuator 0.49 kg (datasheet 490 g) |

## Land hip QDD research exoskeleton (M-BLUE; OpenExo as alternate)

References: Nesler, Thomas, Divekar, Rouse, Gregg, M-BLUE, IEEE RA-L 2022 / arXiv 2110.01562; OpenExo, Science Robotics 2025 supplementary materials (alternate hip build)

| Parameter | Value | Unit | Tag | Source | Note |
|---|---|---|---|---|---|
| motor_model | T-Motor AK80-9 (motor ~ U8-KV100) with Dephy FASTER driver |  | paper | [link](https://arxiv.org/pdf/2110.01562) | original AK80-9, not V3.0 |
| motor_kt | 0.14 nominal; measured 0.147 falling to 0.125 at 20 A | N*m/A (q-axis, motor side) | paper | [link](https://arxiv.org/pdf/2110.01562) |  |
| motor_kv | 100 | rpm/V | paper | [link](https://par.nsf.gov/servlets/purl/10297861) | U8-KV100 designation; M-BLUE calls it nearly identical |
| phase_resistance | 186 | mOhm (terminal) | paper | [link](https://par.nsf.gov/servlets/purl/10297861) | U8-KV100 value; AK80-9 V3.0 datasheet 160 mOhm |
| phase_inductance | 138 | uH (terminal) | paper | [link](https://par.nsf.gov/servlets/purl/10297861) | U8-KV100, Dephy-reported |
| pole_pairs | 21 |  | paper | [link](https://par.nsf.gov/servlets/purl/10297861) |  |
| rotor_inertia | 0.12 | g*m^2 | paper | [link](https://par.nsf.gov/servlets/purl/10297861) | U8-KV100 |
| gear_ratio | 9 | :1 | paper | [link](https://arxiv.org/pdf/2110.01562) | single-stage planetary |
| bus_voltage | null |  | unpublished | [link](https://arxiv.org/pdf/2110.01562) | not stated; two LiPo batteries, spec not given |
| battery | null |  | unpublished | [link](https://arxiv.org/pdf/2110.01562) | two LiPo batteries, spec not stated |
| battery_wh | null |  | unpublished | [link](https://theopenexo.nau.edu/wp-content/uploads/wpforo/default_attachments/1758037360-sciroboticsadt1591_sm.pdf) | not stated; OpenExo uses 22.2 V 1800 mAh LiPo (~40 Wh, estimate) |
| peak_torque_actuator | 30 | N*m | paper | [link](https://arxiv.org/pdf/2110.01562) | benchtop; saturated at 25 N*m extension in use |
| assist_torque_used | null |  | unpublished | [link](https://theopenexo.nau.edu/wp-content/uploads/wpforo/default_attachments/1758037360-sciroboticsadt1591_sm.pdf) | gravity-compensation ratio, no single value recorded; OpenExo hip comfort 5 / 5.5 N*m flexion / extension |
| assist_timing | trajectory-free gravity-compensation control (no fixed % timing) |  | paper | [link](https://arxiv.org/pdf/2110.01562) |  |
| task_frequency | null |  | unpublished | [link](https://arxiv.org/pdf/2110.01562) | not recorded |
| joint_angular_velocity | null |  | unpublished | [link](https://arxiv.org/pdf/2110.01562) | not recorded |
| torque_sensing | motor current (q-axis) through FASTER driver |  | paper | [link](https://arxiv.org/pdf/2110.01562) | OpenExo: strain-gauge torque transducer into Teensy ADC |
| imu | LORD MicroStrain 3DM-GX5-25 on thigh |  | paper | [link](https://arxiv.org/pdf/2110.01562) |  |
| encoder | absolute motor encoder (hip encoder used for belt angle) |  | paper | [link](https://arxiv.org/pdf/2110.01562) | model not stated; DAP family uses AS5047P (paper) |
| control_loop_rates | Raspberry Pi 3B+ over USB, 300 Hz real-time loop |  | paper | [link](https://arxiv.org/pdf/2110.01562) |  |
| communication | USB to Raspberry Pi |  | paper | [link](https://arxiv.org/pdf/2110.01562) | OpenExo: CAN to AK-series |
| enclosure_cooling | null |  | unpublished | [link](https://arxiv.org/pdf/2110.01562) | not stated |
| mass | 584 | g per actuator module | paper | [link](https://arxiv.org/pdf/2110.01562) | AK80-9 alone 485 g |

## Cable-driven soft exosuit with load-cell force control (Harvard style)

References: Bae et al., ICRA 2018 (portable paretic-ankle exosuit); Lee et al., JNER 2018 (multi-articular + hip-extension suit, PMC6044002); Bae et al., ICORR 2015 (tethered/off-board unit)

| Parameter | Value | Unit | Tag | Source | Note |
|---|---|---|---|---|---|
| motor_model | 2x Maxon EC-4pole 22, 90 W |  | paper | [link](https://sites.bu.edu/nrl/files/2022/06/0944.pdf) | Lee 2018 uses an Emoteq frameless motor |
| motor_kt | null |  | unpublished | [link](https://sites.bu.edu/nrl/files/2022/06/0944.pdf) | winding variant not stated; Maxon catalog not opened |
| motor_kv | null |  | unpublished | [link](https://sites.bu.edu/nrl/files/2022/06/0944.pdf) | winding variant not stated |
| phase_resistance | null |  | unpublished | [link](https://sites.bu.edu/nrl/files/2022/06/0944.pdf) | winding variant not stated |
| phase_inductance | null |  | unpublished | [link](https://sites.bu.edu/nrl/files/2022/06/0944.pdf) | winding variant not stated |
| pole_pairs | 2 |  | estimate | [link](https://sites.bu.edu/nrl/files/2022/06/0944.pdf) | from the product name 'EC-4pole'; Maxon datasheet not opened |
| rotor_inertia | null |  | unpublished | [link](https://sites.bu.edu/nrl/files/2022/06/0944.pdf) | not stated |
| gear_ratio | 123 | :1 | paper | [link](https://sites.bu.edu/nrl/files/2022/06/0944.pdf) | Maxon GP 32 HP; Lee 2018: 38:1 / 36:1 spiroid, 55 mm pulley |
| bus_voltage | 48 | V | paper | [link](https://sites.bu.edu/nrl/files/2022/06/0944.pdf) | drivers rated 50 V, 60 A peak |
| battery | 48 V, 1450 mAh (Bae 2018); 48 V, 8 Ah (Lee 2018) |  | paper | [link](https://sites.bu.edu/nrl/files/2022/06/0944.pdf) |  |
| battery_wh | 69.6 | Wh | estimate | [link](https://sites.bu.edu/nrl/files/2022/06/0944.pdf) | 48 V x 1.45 Ah; Lee 2018 pack 384 Wh (estimate) |
| peak_torque_actuator | 300 | N cable force (design max) | paper | [link](https://sites.bu.edu/nrl/files/2022/06/0944.pdf) | Lee 2018 peaks 400 N multi-articular / 300 N hip extension; ~40 / 30 N*m with a 10 cm lever arm (estimate) |
| assist_torque_used | 400 / 300 | N cable force | paper | [link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6044002/) |  |
| assist_timing | ankle retraction onset 43.75-46.25% GC, duration 13.75-22.5% GC, force ~35-65% GC; hip extension 0/7/28/34% (max-hip-flexion cycle) |  | paper | [link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6044002/) |  |
| task_frequency | high-level update once per stride |  | paper | [link](https://sites.bu.edu/nrl/files/2022/06/0944.pdf) | ~1 Hz stride is my estimate; walking 1.5 m/s (Lee), <= 1.4 m/s design (Bae) |
| joint_angular_velocity | null |  | unpublished | [link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6044002/) | not stated; cable speeds 394-800 mm/s (Lee 2018) |
| torque_sensing | Futek LSB200 load cells in series with the Bowden cables |  | paper | [link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6044002/) | load-cell amplifier/ADC not stated in any paper read |
| imu | Xsens MTi-3 (shoe in Bae 2018; thigh, shank, foot in Lee 2018) |  | paper | [link](https://sites.bu.edu/nrl/files/2022/06/0944.pdf) |  |
| encoder | Maxon 16 EASY |  | paper | [link](https://sites.bu.edu/nrl/files/2022/06/0944.pdf) |  |
| control_loop_rates | low-level 1 kHz; high-level once per stride |  | paper | [link](https://sites.bu.edu/nrl/files/2022/06/0944.pdf) | ICORR 2015: PID 1 kHz on xPC Target; Asbeck RAM 2014: 20 Hz force bandwidth at 200 N p-p (search snippet only, not opened) |
| communication | null |  | unpublished | [link](https://sites.bu.edu/nrl/files/2022/06/0944.pdf) | not recorded |
| enclosure_cooling | aluminium chassis with integrated heatsink fins |  | paper | [link](https://sites.bu.edu/nrl/files/2022/06/0944.pdf) |  |
| mass | 3.8 | kg total | paper | [link](https://sites.bu.edu/nrl/files/2022/06/0944.pdf) | Lee 2018: actuation 5.9 kg incl. cables, suit 1.1 kg |

## Coverage

| Class | Parameters with a value (of 23) |
|---|---|
| Underwater hip exoskeleton (DiveMate class) | 15 |
| Land ankle exoskeleton (Dephy ExoBoot class, research versions) | 17 |
| Land knee QDD exoskeleton on CubeMars AK80-9 | 20 |
| Land hip QDD research exoskeleton (M-BLUE; OpenExo as alternate) | 16 |
| Cable-driven soft exosuit with load-cell force control (Harvard style) | 16 |

## Notes for the paper

- Motor electrical constants (Kt, R, L, pole pairs, inertia) are published only for the AK80-9 (CubeMars datasheet) and the U8-KV100/Dephy DAP (Lee, Pan, Rouse). DiveMate and the Harvard suits do not publish them. Use the AK80-9 or U8 set as the class proxy for any GaN/Si inverter run on classes 2-4, and flag the proxy.
- Kt conventions differ: CubeMars 0.095 N*m/A (motor side) vs Dephy/Rouse 0.14 N*m/A (q-axis). The ratio is about 1.5, which matches a peak-vs-q-axis or line-vs-phase convention change. State the convention before using either.
- Bus voltages span 22.2 V (Joshi) to 48 V (Harvard, AK80-9 rating, Wu et al.). The 100 V FETs in E1 are oversized below 48 V; 40-60 V parts would be the fair comparison for the 22-24 V classes.
- Only the Harvard suits use a load cell in the force loop; their ADC is not published. Every other class estimates torque from motor current, so the E2 ADC result transfers only to cable-driven, load-cell-controlled designs.
- All five classes that name an IMU use a module or consumer MEMS part (MTi-3, ICM-20948, 3DM-GX5-25, MPU-9250, BNO08X).
