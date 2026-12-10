# Underwater and swimming exoskeletons, and the biomechanics, energetics and hydrodynamics of fin swimming (flutter kick)

Scope: findings beyond what the project's literature review already covers (Wu 2025 T-RO, Sawicki 2020, Dembia 2017, Malcolm 2018, Etenzi 2020, Franks 2021, Monteiro 2024, Sridar 2018). Research date 2026-12-04. Where a number comes from a press release, a search-engine snippet or a secondary citation rather than the primary full text, this is stated.

Bibliographic notes on the base paper (Wu 2025):
- Crossref lists the first author as **Xianda Wu**. Co-authors are M. Xu, Zhihao Zhou, W. Lou, T. Zhang, Y. Zhou, J. Mai and Qining Wang (PKU School of Advanced Manufacturing and Robotics / Institute for AI). Crossref gives the pages as **41:6364–6383**, not 6364–6381 as the project cites. Check this before submission. — [Crossref record, doi 10.1109/TRO.2025.3621405](https://doi.org/10.1109/TRO.2025.3621405)
- The PKU press release reports six experienced divers. Air consumption fell 22.7%, quadriceps activation 20.9% and calf activation 20.6%. The device is described as "bilateral, cable-driven" and "the world's first portable underwater exoskeleton system" for the knee. — [EurekAlert / PKU release](https://www.eurekalert.org/news-releases/1106353); [PKU news](https://newsen.pku.edu.cn/news_events/news/research/15306.html)

---

## 1. DiveMate (arXiv 2606.11704): authors, device, controller, participants, results

### Takeaway
DiveMate comes from the same PKU Wang Qining lab and is the hip-joint successor to the Wu 2025 knee exoskeleton. It is a 4.86 kg, untethered, bilateral, gear-motor hip exoskeleton with a 30 N·m peak and a 22 N·m assistance level. In 7 male divers it cut net gas consumption rate by 47.0% and cost of transport by 31.4%, and increased distance per tank by 42.9% and dive duration by 54.9%. Swimming speed did not change. Open-water feasibility was shown at 30 m. It is now peer-reviewed in *SmartBot* (2026). The authors argue explicitly that hip assistance beats knee or ankle assistance underwater.

### Cited Findings
**Bibliography**
- Title (v2): "Improving Human Diving Endurance with a Field-Deployable Exoskeleton". The v1 title was "...with a Field-Deployable, Untethered Exoskeleton". v1 was submitted 10 Jun 2026 and v2 revised 10 Oct 2026. cs.RO, CC BY 4.0. — [arXiv abs](https://arxiv.org/abs/2606.11704); [arXiv HTML v1](https://arxiv.org/html/2606.11704v1)
- Published version: Zhou Z., Ju Z., Zhang C., Xu M., Zheng E., Ruan L., Wang Q., *SmartBot* (Wiley), online 2026-10-20, doi 10.1002/smb2.70066. — [Crossref/Wiley](https://doi.org/10.1002/smb2.70066)

**Affiliations**
- Zhihao Zhou: PKU Institute for Artificial Intelligence.
- Zhenmeng Ju, Chenxi Zhang, Ming Xu, Lecheng Ruan: PKU School of Advanced Manufacturing and Robotics.
- Enhao Zheng: State Key Lab of Multimodal AI Systems, Institute of Automation, CAS.
- Qining Wang (corresponding): PKU School of Advanced Manufacturing and Robotics and PKU Institute for AI.
- Source: [arXiv HTML](https://arxiv.org/html/2606.11704)

**Device**
- Joints: bilateral hip, assisting both the downward kick (hip flexion) and the upward kick (hip extension).
- Actuator: custom brushless stator/rotor with a single-stage 9:1 gear reducer and integrated driver. The output shaft drives a carbon-fibre (T700) thigh rod directly; no cable or Bowden transmission.
- Torque and speed: peak 30 N·m, rated 22 N·m, no-load speed 12.5 rad/s.
- Source: [arXiv HTML](https://arxiv.org/html/2606.11704)

**Mass (Table I)**
- Waist structure 0.96 kg; each joint actuator 1.12 kg; each thigh structure 0.22 kg; battery 1.22 kg.
- Total 4.86 kg.
- Battery: 24 V 3000 mAh LiPo in an aluminium housing, giving "about 1 hour" of diving.
- Sealing: lip seal plus O-rings. No depth rating is given, but the seal held to 30 m. Buoyancy is discussed only qualitatively.
- Source: [arXiv HTML](https://arxiv.org/html/2606.11704)

**Controller**
- Sensing: one Xsens MTi-3 IMU per thigh.
- Phase estimation: a phase portrait of the bilateral thigh-angle difference against the angular-velocity-difference, Kalman-filtered, with phase φ = atan2(ω̂, θ̂) + π. A motion/stationary classifier uses linear-fit R² against a threshold of 0.8.
- Kick events: max-hip-extension and max-hip-flexion events detected with 99.6 ± 0.2% accuracy and 53.2 ± 2.1 ms delay (7-person pilot).
- Torque profile: predefined trigonometric rise/fall with timing [10, 60, 0, 30] % of the cycle.
- Cycle-duration prediction: weighted mean of the last three cycles (weights 0.500 / 0.333 / 0.167). Mean absolute error about 0.09 s (5.67%).
- Low-level loop: PID torque control at 20 kHz, tracking within ±2.5%.
- Assistance level: peak assist 22 N·m, chosen by all participants during familiarisation.
- Source: [arXiv HTML](https://arxiv.org/html/2606.11704)

**Participants and protocol**
- 7 healthy males, first-time underwater-exoskeleton users: age 27.9 ± 5.4 y, height 174.3 ± 10.9 cm, mass 86.0 ± 13.4 kg. Dive certification level is not reported.
- Pool: 25 × 13.3 × 1.6 m at 26 ± 0.5 °C, octagonal lap of 56.06 m.
- Conditions: W-Assist vs Wo-Assist. In Wo-Assist the device is still worn with the thigh harness unfastened, to keep mass and buoyancy matched.
- Each trial ends after about 150 bar is used from a 2 L tank.
- Gas is metered with a modified Bluetooth CRESSI gauge using V·Ps = ΔP·V_tank.
- EMG: rectus femoris, biceps femoris and semitendinosus.
- Open water: Fuxian Lake, 30 m depth, 100 m swim, 2 divers.
- Source: [arXiv HTML](https://arxiv.org/html/2606.11704)

**Results (mean ± SEM, n = 7)**
- Travel distance per gas +42.9%; dive duration +54.9%; cost of transport −31.4%.
- Gross gas consumption rate −35.5%; net gas consumption rate (minus rest) −47.0%. All p < 0.05.
- Speed: no significant change (p = 0.265).
- EMG RMS: rectus femoris −28.2% (p = 0.0504), semitendinosus −28.4%, biceps femoris −27.0%.
- Peak EMG: RF −28.2%.
- Thigh range of motion +23.4% (trend, p = 0.078). Peak downward kick velocity +29.9% and peak upward kick velocity +23.9% (both p < 0.05).
- Usability: SUS 78.9 ± 6.5.
- Source: [arXiv HTML](https://arxiv.org/html/2606.11704)

**Comparison with earlier devices and choice of joint**
- DiveMate cites "Wang et al." (the SIAT soft exosuit: 29.7% reduction, about 10 N·m estimated assist, handrail-based setup) and "Wu et al." (knee, 20.9%) as prior work.
- The authors argue that distal (ankle) assistance raises leg inertia and loads the proximal joints. Because the flutter kick starts at the hip, the hip is the main thrust contributor, so hip assistance is favoured underwater.
- The paper presents no drag equations or coefficients.
- Source: [arXiv HTML](https://arxiv.org/html/2606.11704)

**Stated limitations**
- Single session; small all-male cohort.
- Gas use is only an indirect metabolic proxy.
- No coupling-matched zero-torque control.
- Assistance profile not optimised.
- No long-term endurance data.
- Source: [arXiv HTML](https://arxiv.org/html/2606.11704)

### Inferences
- **Normalised assist level.** 22 N·m on a mean mass of 86 kg is about 0.26 N·m/kg per hip (my calculation). That is far below the project's 79–123 N·m knee extension demand. A real device delivering about 20 N·m at the hip produced larger benefits (−47% net gas) than the knee device did (−22.7%). This supports using a partial-assist level (a fraction of the biological moment) in the project's simulations, not full-moment replacement.
- **Implied kick period.** MAE 0.09 s equals 5.67% of the cycle, which implies a mean kick cycle of about 1.59 s (≈0.63 Hz) at self-selected speed (my back-calculation). The project's 2.18 s period (0.46 Hz) is therefore slower than DiveMate's divers.
- **Assistance changed the kick.** With assistance, divers kicked bigger and faster (thigh ROM +23%, peak velocity +24–30%) at the same speed. Any simulation that holds kinematics fixed between assisted and unassisted conditions will miss this adaptation.

### Gaps
- Absolute values are not in the main text: gas per metre, speed in m/s, kick frequency, knee and ankle ROM. They may be in figures or supplements that were not read; the final ~7.5k characters of the HTML were also not read.
- No hip joint-moment estimate for unassisted flutter kicking is given, so the 22 N·m cannot be expressed as a percentage of the biological moment.

---

## 2. Other swimming / diving exoskeletons, exosuits and wearable assist devices (2004–2026)

### Takeaway
Since 2018 the field has grown from one-off concepts into two Chinese groups with peer-reviewed metabolic results:
- **PKU (Wang Qining):** soft breaststroke suit 2018/2020 → knee exo (AIM 2025 design paper, T-RO 2025) → DiveMate hip exo (SmartBot 2026) → J Biomech 2026 flutter-kick biomechanics.
- **SIAT-CAS (Wu Xinyu / Wang Xiangyang):** PEAKED soft hip exosuit, T-RO 2025, −29.77% air consumption in flutter kick. A phase-estimation paper followed in T-MECH 2026, and a *Science Robotics* Focus in Oct 2026.

Other work:
- **Vanderbilt (Johnson & Goldfarb):** a hip-powered finned-swimming exoskeleton with the only measured hip torque–thrust scaling laws.
- **Hunan University (Chen & Hu 2024):** a cable-driven hip swimming exoskeleton.
- **Pre-2018 concepts:** IHMC 2004 and a 2016 hydraulic robot.

Every group with metabolic data assists the hip or knee, never the ankle.

### Cited Findings
**SIAT-CAS soft hip exosuit (PEAKED)**
- Primary journal paper: Wang X., Chen C., Sun J., Du S., Ma Y., Wu X., "System Design of a Soft Underwater Exosuit to Reduce Metabolic Cost Across Multiple Aquatic Movements During Diving", *IEEE T-RO* 41:2127–2143 (2025), doi 10.1109/TRO.2025.3543264. — [Crossref](https://doi.org/10.1109/TRO.2025.3543264); [IEEE Xplore 10891852](https://ieeexplore.ieee.org/document/10891852/)
- Air consumption rate fell by 29.77 ± 7.68% in flutter kick, 25.70 ± 5.99% in breaststroke kick and 18.35 ± 4.53% in underwater walking. These come from the IEEE abstract as returned in a search snippet; the full text was not accessed. — [IEEE Xplore 10891852](https://ieeexplore.ieee.org/document/10891852/)
- *Science Robotics* item: Wang X., Ma Y., Wang Xufei, Luan M., Li Y., Hong Y., Sun J., Du S., Xu T., Chen C., Wu X., "Reducing energy and air consumption in scuba diving with underwater exoskeletons", *Sci. Robot.* 11(119), 21 Oct 2026, doi 10.1126/scirobotics.aed7305. It is a **Focus** (perspective) article, and its one-line abstract is "Assisting underwater locomotion with exoskeletons could reduce energy and air consumption during scuba diving." — [Crossref](https://doi.org/10.1126/scirobotics.aed7305)
- The press release names the device PEAKED: a soft, compliant hip exosuit assisting both flexion and extension, for flutter kick, frog kick and underwater walking. It reports respiratory-minute-volume reductions of 29.77% (flutter), 25.70% (frog) and 18.35% (walking). Participant count and actuation are not stated. — [EurekAlert](https://www.eurekalert.org/news-releases/1150427); [TechXplore](https://techxplore.com/news/2026-11-underwater-exoskeletons-divers-air-efficiently.html)
- **Conflict on the metric:** the T-RO abstract calls it "air consumption rate", while the 2026 press calls it "respiratory minute volume". The numbers are identical, so this appears to be the same dataset. Some outlets report "40% less oxygen", which is not backed by the primary record. — [EurekAlert](https://www.eurekalert.org/news-releases/1150427); [Interesting Engineering](https://interestingengineering.com/innovation/robotic-exoskeleton-slashes-oxygen-use)
- DiveMate's authors describe the SIAT suit as giving "~10 N·m estimated assist" in a "handrail-based setup". — [arXiv HTML](https://arxiv.org/html/2606.11704)

**SIAT phase estimation (URAO)**
- Wang X., Ma Y., Hong Y., Wang Xufei, Wang Z., Sun J., Chen C., Wu X., "Ultrarobust Underwater Kicking Phase Estimation for Robotic Exosuit-Assisted Diving", *IEEE/ASME T-MECH* 31(5):5089–5099 (2026), doi 10.1109/TMECH.2025.3650487. — [Crossref](https://doi.org/10.1109/TMECH.2025.3650487)
- PEAKED stands for "Performance-Enhancing Assistive Kicking Exosuit for Diving". The URAO adaptive-oscillator method needs no training data and works for flutter and breaststroke kicks. It cut estimation error by 49.5% compared with existing methods and synchronises within one kick cycle. Testing was done in an indoor pool and a 70 m outdoor pool. — [CAS news](https://english.cas.cn/newsroom/research-news/202603/t20260324_1153237.shtml)

**SIAT land/water hip exoskeleton**
- Wang S., Yao Y., Lu X., Qin P., Wang X., Sun J., Chen C., Wu X., "Walking and scuba diving assisted amphibious exoskeleton robots...", *Front. Neurosci.* 18:1472184 (2024). An adaptive-oscillator plus TCN-LSTM hip controller.
- Its EMG fatigue experiments were land treadmill tests on 7 subjects. The underwater swimming training data came from a Tokyo Tech swimming fluid-simulation platform (Liew et al. 2023), not from in-water trials.
- Source: [Europe PMC / doi 10.3389/fnins.2024.1472184](https://doi.org/10.3389/fnins.2024.1472184)

**PKU (Wang Qining lab) lineage**
- Zhang Z., Zhou Z., Zheng E., Zhou Y., Zhang S., Mai J., Wang Q., "Concept and Prototype Design of an Underwater Soft Exoskeleton", IEEE CBS 2018, pp. 139–143. — [doi 10.1109/CBS.2018.8612270](https://doi.org/10.1109/CBS.2018.8612270)
- Wang Q., Zhou Z., Zhang Z., Lou Y., Zhou Y., Zhang S., Chen W., Mao C., Wang Z., Lou W., Mai J., "An Underwater Lower-Extremity Soft Exoskeleton for Breaststroke Assistance" ("Powered Swimsuit"), *IEEE T-MRB* 2(3):447–462 (2020). — [Crossref doi 10.1109/TMRB.2020.2993360](https://doi.org/10.1109/TMRB.2020.2993360)
  - Design: actuators sit in a waterproof back cabin, and cables pull the fin soles to assist ankle plantarflexion during breaststroke with fins.
  - Results: in 3 competitive swimmers, peak sweep-phase sEMG fell 49.13% (gastrocnemius) and 74.51% (soleus).
  - These results come from an abstract snippet, not the full text. — [ResearchGate listing](https://www.researchgate.net/publication/341260053_An_Underwater_Lower-Extremity_Soft_Exoskeleton_for_Breaststroke_Assistance)
- Ju Z., Yang R., Xu M., Zhou Z., Wang Q., "On the Design of an Assistive Knee Exoskeleton for Flutter Kick of Diving", IEEE/ASME AIM 2025, pp. 1–6, 14 Jul 2025. This is the conference precursor to the knee exo in Wu 2025. — [doi 10.1109/AIM64088.2025.11175772](https://doi.org/10.1109/AIM64088.2025.11175772)
- Zhang C., Yang R., Xu M., Zhou Z., Wang Q., "Adaptive Oscillators Based Real-Time Estimation of Diving Phase in Flutter Kick", ICARM 2025, pp. 1014–1019. — [doi 10.1109/ICARM65671.2025.11293689](https://doi.org/10.1109/ICARM65671.2025.11293689)

**Vanderbilt finned-swimming exoskeleton**
- Johnson B., Goldfarb M., "Towards a Finned-Swimming Exoskeleton: A Robotic Flutter Kicking Testbed and its Corresponding Thrust Generation", ICRA 2023, pp. 10471–10477. — [doi 10.1109/ICRA48891.2023.10161195](https://doi.org/10.1109/ICRA48891.2023.10161195)
- Johnson B., Goldfarb M., "Torque, speed, and power requirements for the design of a lower limb exoskeleton to augment human finned swimming", *Robotica* 42(9):3005–3018 (2024). — [doi 10.1017/S0263574724001231](https://doi.org/10.1017/S0263574724001231)
  - Testbed: two submersible hip drives, each a frameless BLDC motor (Allied Motion MF0095020) with a 3-stage 90:1 chain drive (≈150 N·m continuous). Leg links about 1.0 m, knee and ankle held extended passively. Powered by a 45 V LiPo.
  - Test matrix: amplitudes 10–40° peak-to-peak, frequencies from 0.25 Hz upward. Fins were long/stiff ScubaPro Jet Fins (19 trials) and short/flexible Tyr Split Fins (16 trials).
  - Thrust: 50 N at 0.5 / 0.7 / 1.1 Hz for 40 / 30 / 20° amplitude.
  - Source: [Cambridge Core reader](https://www.cambridge.org/core/product/8A001ECC640016B6C9D238E2507E8497/core-reader)
- Key Robotica results:
  - The water load seen at the hip behaves like a **simple viscous load** (torque ∝ angular velocity), with a coefficient that depends on the fin.
  - For a given fin, torque and velocity scale with amplitude × frequency, and power and thrust with (amplitude × frequency)².
  - Power-specific thrust (N per W of hip power) is roughly the same for every fin, amplitude and frequency.
  - In-phase and anti-phase kicking give the same thrust.
  - Source: [Robotica abstract via Crossref](https://doi.org/10.1017/S0263574724001231)
- Johnson's 2023 PhD thesis reports that the exoskeleton could reach the torque and power range of human finned swimming. Two human-in-the-loop controllers were tested: implicit hip torque control and near-effortless swimming. Both gave "substantial thrust augmentation", described as "the first demonstration" of exoskeleton thrust augmentation. No numbers are in the abstract, and the full text is embargoed until 2027-10-31. — [Vanderbilt IR](https://ir.vanderbilt.edu/items/a8c8db71-2e8a-4aa5-ade3-aca03b627174)
- The thesis design uses powered hips and passive knees/ankles, on the reasoning that knee motion adds drag. This comes from a search-result summary. — [Vanderbilt IR](https://ir.vanderbilt.edu/xmlui/handle/1803/18643)

**Hunan University cable-driven hip exoskeleton**
- Chen L., Hu D., "Study of a Cable-Driven Hip Swimming-Assisted Exoskeleton Utilizing Adaptive Active Control Strategy", *J. Field Robotics* 42(5):1874–1886 (online Dec 2024).
- Control: an AM-Dconvbilstm network (CNN + BiLSTM + attention) predicts hip motion intention and generates thigh guiding trajectories, which cables then impose.
- Testing: 3 elite swimmers, with assistance effect judged only from sports-watch heart rate and "average energy consumption". No numeric results are in the abstract.
- Source: [Crossref abstract, doi 10.1002/rob.22484](https://doi.org/10.1002/rob.22484)

**Other devices and reviews**
- **RADMCS (non-exoskeleton diver assist).** Kutzke D.T., Sattar J., "Towards Physical Underwater Robotic Assistance for Scuba Diver Movement in Confined Spaces", arXiv 2610.01906 (1 Oct 2026).
  - Design: two Blue Robotics T200 thrusters clamped to an AL80 tank, steered by monocular-vision distance estimation, giving haptic guidance.
  - Results: 8 divers detected thrust at about 10% of maximum. In the ocean, the unit shifted and pinched at about 80% thrust.
  - Its related-work section also lists Zeng 2016, a back-mounted hydraulic swimming-assist robot that tracked knee/hip trajectories but takes the tank's place.
  - Source: [arXiv HTML](https://arxiv.org/html/2610.01906)
- **IHMC 2004 concept.** Neuhaus P.D., O'Sullivan M.O., Eaton D., Carff J., Pratt J.E., "Concept designs for underwater swimming exoskeletons", ICRA 2004, pp. 4893–4898. Kutzke & Sattar attribute it to "Neuhaus & Kazerooni"; Crossref shows the authors are IHMC/Pratt. — [doi 10.1109/ROBOT.2004.1302493](https://doi.org/10.1109/ROBOT.2004.1302493)
- **Survey.** Xia H., Khan M.A., Li Z., Zhou M., "Wearable Robots for Human Underwater Movement Ability Enhancement: A Survey", *IEEE/CAA J. Autom. Sinica* 9:967–977 (2022). — [doi 10.1109/JAS.2022.105620](https://doi.org/10.1109/JAS.2022.105620)
- **Wading knee exoskeleton (not diving).** Pathak L.K., Mittal H., Gopaliya S.M., Narayanan V.L., Narayan J., "Design, Modeling, and Control of a Knee Exoskeleton for Underwater Load Assistance", *EPJ Web Conf.* 355:01007 (2026).
  - Simulation-only (MATLAB Simscape) knee exo for carrying a 51 kg load through waist-deep water, with a buoyancy + drag torque model and PID control (RMSE 4.65°).
  - Required peak torque: **34.76 N·m**.
  - Source: [Crossref abstract](https://doi.org/10.1051/epjconf/202635501007)

### Inferences
**How the published devices compare** (numbers from the citations above):

| Device | Group, year | Joint | Actuation | Assist | n | Best metabolic result |
|---|---|---|---|---|---|---|
| Powered Swimsuit | PKU 2020 | ankle | soft cable | — | 3 swimmers | EMG only (−49% to −75%) |
| Knee exo | PKU 2025 | knee | cable-driven | — | 6 | −22.7% air |
| PEAKED | SIAT 2025 | hip | soft suit | ≈10 N·m | n.s. | −29.8% air (flutter) |
| DiveMate | PKU 2026 | hip | rigid 9:1 gear motor | 22 N·m | 7 | −35.5% gross / −47.0% net gas |
| SAE | Hunan 2024 | hip | cable | — | 3 swimmers | heart rate only |
| Vanderbilt exo | 2023–24 | hip | 90:1 chain | up to ≈150 N·m capability | — | thrust only |

- **Hip versus knee.** The evidence trend favours hip actuation over knee actuation for scuba. A knee-only paper therefore needs to justify the knee choice, for example by the lower added inertia of a knee device or by quadriceps fatigue. A further argument is that SIAT and PKU both found the quadriceps to be a main power source (J Biomech 2026, see Q4).
- **Torque scale.** Real underwater devices assist with about 10–22 N·m. The project's modelled knee demand of 79–123 N·m is 4–10× larger than any torque a real underwater device has applied.

### Gaps
- Full texts of the SIAT T-RO 2025 paper were not accessible (IEEE pages are JS-rendered), nor of the AIM 2025 knee design paper, the ICARM 2025 paper, or the T-MECH 2026 paper. Device mass, torque, participant numbers and controller details of PEAKED are therefore unverified.
- The *Science Robotics* Focus full text was not read; it may describe further SIAT devices.
- No swimming prosthesis, aquatic-rehabilitation exoskeleton or human-worn powered fin with metabolic data was found in 2015–2026 searches. The only aquatic-rehab-relevant item is the 2020 soft breaststroke suit (framed as rehabilitative swimming).
- No ankle-assist diving device with metabolic outcomes was found.

---

## 3. Fin-swimming energetics: cost of transport, efficiency, kick frequency, air consumption, drag at 0.4–0.6 m/s

### Takeaway
A finned scuba diver at about 0.45–0.6 m/s has:
- gross VO₂ ≈ 1.0–1.5 L/min;
- energy cost C ≈ 0.8–0.9 kJ/m (30–50 L O₂/km);
- overall (mechanical/metabolic) efficiency ≈ 0.10;
- Froude (propelling) efficiency of the fins ≈ 0.66–0.76;
- active drag D ≈ 115.7·v^1.57 N, about 30–50 N, i.e. 34 N and 15.5 W of drag power at the project's 0.457 m/s.

Fins lower kick frequency by about 40–60% versus barefoot and raise distance per kick to about 0.9–1.2 m. Ventilation is about 20× VO₂.

### Cited Findings
**Energy balance of water locomotion**
- Pendergast D., Zamparo P., di Prampero P.E., Capelli C., Cerretelli P., Termin A., et al., "Energy balance of human locomotion in water", *Eur J Appl Physiol* 90:377–386 (2003). — [doi 10.1007/s00421-003-0919-y](https://doi.org/10.1007/s00421-003-0919-y)
  - At a metabolic power of 0.5 kW (1.43 L/min VO₂), C is **0.88 kJ/m for SCUBA at 0.6 m/s**, versus 0.22 kJ/m for rowing at 2.4 m/s.
  - Overall efficiency η_o = W_tot/E is **0.10 for SCUBA** and 0.29 for rowing.
  - Definitions: C = E/v, η_P = W_d/W_tot, η_d = W_d/E.
- **Diver drag equation from that paper: D = 115.7·V^1.57** (D in N, V in m/s), as quoted by Wojtków & Nikodem (2017), who cite Pendergast et al. 2003. — [Wojtków & Nikodem, Acta Bioeng Biomech 19(4) 2017, doi 10.5277/ABB-00998-2017-01](https://doi.org/10.5277/ABB-00998-2017-01)

**SCUBA swimming energetics**
- Pendergast D.R., Tedesco M., Nawrocki D.M., Fisher N.M., "Energetics of underwater swimming with SCUBA", *Med Sci Sports Exerc* 28:573–580 (1996). — [doi 10.1097/00005768-199605000-00006](https://doi.org/10.1097/00005768-199605000-00006)
  - VO₂ rises linearly with speed. VO₂ per distance is **30–50 L/km** (women and men respectively); fin type changes it across **25–50 L/km**.
  - Poor gear location or density can raise cost **30% at slow speed**. Extra tanks or a dry suit add **25%**.
  - Experienced men use less O₂ than beginners. A large flexible fin was cheapest and a large rigid fin most expensive.

**Fin comparisons (University at Buffalo, 1.25 m depth, 60 m annular pool)**
- Men: Pendergast D.R., Mollendorf J., Logue C., Samimy S., "Evaluation of fins used in underwater swimming", *Undersea Hyperb Med* 30:57–73 (2003). 10 male divers, 8 fins. — [PubMed 12841609](https://pubmed.ncbi.nlm.nih.gov/12841609/)
  - VO₂ (L/min) is quadratic in v. For the average fin, **VO₂ = 0.25 + 1.03·V + 1.83·V²**. The abstract's other two fits (least and most economical fins) are garbled in the PubMed text and should be checked against the PDF.
  - Kick frequency rises linearly with v, with a unique slope for each fin.
  - **Virtually all thrust comes from the downward power stroke.** Rigid fins are kicked deep (high drag); flexible fins are kicked shallower and at higher frequency.
- Women: Pendergast et al., "Underwater fin swimming in women with reference to fin selection", UHM 30:75–85 (2003). 8 female divers. — [PubMed 12841610](https://pubmed.ncbi.nlm.nih.gov/12841610/)
  - Fits: VO₂ = 0.52 − 0.485V + 2.85V² (high group) and 0.12 + 1.52V + 1.275V² (low group).
  - VO₂max 1.46 ± 0.05 L/min.
  - Highest aerobically sustainable speed 0.60 ± 0.02 m/s (0.71 m/s with the most flexible fin).
  - Maximum speed 0.87 ± 0.03 m/s. **Maximal thrust 104 ± 9 N**, the same for all fins.

**Surface finned swimming (Zamparo and colleagues)**
- Zamparo P., Pendergast D.R., Termin B., Minetti A.E., "How fins affect the economy and efficiency of human swimming", *J Exp Biol* 205:2665–2676 (2002). — [doi 10.1242/jeb.205.17.2665](https://doi.org/10.1242/jeb.205.17.2665)
  - Fins lower C by about 40% at the same speed, or add about 0.2 m/s at the same metabolic power.
  - Kick **amplitude falls only about 10%**, but **kick frequency falls about 40%**. Internal work rate falls about 75% and kinetic-energy loss about 40%.
  - Froude efficiency η_F is **0.70 with fins and 0.61 without**. Mechanical efficiency is **0.13 ± 0.02 with fins and 0.11 ± 0.02 without**.
- Zamparo P., Pendergast D.R., Termin A., Minetti A.E., "Economy and efficiency of swimming at the surface with fins of different size and stiffness", *Eur J Appl Physiol* 96:459–470 (2006). — [doi 10.1007/s00421-005-0075-7](https://doi.org/10.1007/s00421-005-0075-7)
  - Barefoot C is **10.6 ± 1.8 "kJ m⁻¹ kg⁻¹" at 0.8 m/s**, as printed in the PubMed abstract. The unit is almost certainly J·m⁻¹·kg⁻¹: for a 70 kg swimmer that gives about 0.74 kJ/m, consistent with the other values here. Check this in the full text. Fins cut C by about 50% (large stiff), 55% (small flexible) and 60% (monofin).
  - Kick frequency is **1.6 ± 0.22 Hz barefoot at 0.8 m/s**, falling about 40% (small flexible), 50% (large stiff) and 60% (monofin).
  - η_F: 0.62 (barefoot), 0.66 (small flexible), 0.67 (large stiff), 0.76 (monofin).
  - **Distance per kick: 0.50 m barefoot, about 0.90 m with small-flexible or large-stiff fins, and 1.22 m with a monofin.**
- Zamparo P., Capelli C., Termin B., Pendergast D.R., di Prampero P.E., "Effect of the underwater torque on the energy cost, drag and efficiency of front crawl swimming", *Eur J Appl Physiol* 73:195–201 (1996). A 73% rise in underwater torque (legs-sinking moment) raised C by about 20% and active drag by about 35%. This is relevant to how exoskeleton mass and buoyancy alter trim. — [doi 10.1007/BF02425476](https://doi.org/10.1007/BF02425476)

**Ventilation and air consumption**
- Koch A., Kramkowski D., Holzum M., Kähler W., Klapa S., Rieger B., Weisser B., Schipke J.D., "Diving ergospirometry with suspended weights: breathing- and fin-swimming style matter", *Eur J Appl Physiol* 122:2463–2473 (2022), with a correction in 122:2475. — [doi 10.1007/s00421-022-05009-y](https://doi.org/10.1007/s00421-022-05009-y)
  - Set-up: fin-swimming against 5–8 kg suspended weights at 20 m in a hyperbaric chamber, 25 + 20 divers.
  - At the 5 kg step, beginners (<100 dives) versus advanced divers: **VE 31.5 ± 7.1 vs 23.7 ± 5.9 L/min**, and **VO₂ 1.6 ± 0.3 vs 1.2 ± 0.3 L/min**.
  - Hyperbaric VE rose less than normobaric VE.
  - The "more efficient hip/thigh-oriented style shifted towards the knee/calf-oriented style", and inexperience raises VE and the risk of running out of air.
- Breathing at depth:
  - Ray A.D., Pendergast D.R., Lundgren C.E., *Eur J Appl Physiol* 108:811–820 (2010). Swimming at 37 m and 70% VO₂max, respiratory muscle training extended swim endurance 87% (26.4 → 49.4 min) with lower VE and work of breathing. — [doi 10.1007/s00421-009-1275-3](https://doi.org/10.1007/s00421-009-1275-3)
  - Simpson A.L., Ray A.D., Lundgren C.E., Pendergast D.R., *Undersea Hyperb Med* 39:829–836 (2012). VO₂ at 55 fsw is 0.32 ± 0.08 L/min at rest and 1.78 ± 0.15 L/min during 100 W cycling. — [PubMed 22908839](https://pubmed.ncbi.nlm.nih.gov/22908839/)
- Wylegala J., Schafer-Owczarzak M., Pendergast D.R., *Undersea Hyperb Med* 34:431–438 (2007). After 4 weeks of fin-swim training, divers (82.6 kg) increased VO₂max 18% (HIIT) and endurance 131%. — [PubMed 18251440](https://pubmed.ncbi.nlm.nih.gov/18251440/)

**Diver drag versus equipment** (search-snippet level, full texts not read)
- A towing-tank study found up to a **fourfold drag increase** for a fully equipped diver compared with free swimming. — [IEEE 1152308, "Hydrodynamic Resistance Tests on a Scuba Diver"](https://ieeexplore.ieee.org/document/1152308)
- Another study reports a pony cylinder adds 10% drag, and a knife + torch + SMB add 29%. It gives 28.9 ± 5.1 N (men) and 20.4 ± 1.9 N (women) "at the lowest velocity (1 m/s)". — [ResearchGate: "Drag levels and energy requirements on a SCUBA diver"](https://www.researchgate.net/publication/230130560_Drag_levels_and_energy_requirements_on_a_SCUBA_diver)
- **Conflict:** 28.9 N at 1 m/s is far below the 115.7 N at 1 m/s that Pendergast's equation gives. The methods probably differ (passive versus active drag, gear set). Treat both as bounds.

### Inferences
These numbers are my own arithmetic from the cited equations, offered as model checks for the project (v = 0.457 m/s, period 2.18 s).

**Drag** (D = 115.7·V^1.57):

| Speed (m/s) | Drag (N) | Drag power (W) |
|---|---|---|
| 0.38 | 25.3 | 9.6 |
| 0.40 | 27.5 | 11.0 |
| **0.457** | **33.8** | **15.5** |
| 0.50 | 39.0 | 19.5 |
| 0.60 | 51.9 | 31.1 |

The project's propulsive thrust averaged over a cycle should be about 30–35 N at 0.457 m/s. That sits inside the 10–50 N human range Johnson & Goldfarb cite and well under the 104 N maximum thrust.

**Metabolic cost and mechanical power**
- The average-fin fit gives VO₂(0.457) ≈ 1.10 L/min gross (0.95 at 0.4 m/s, 1.53 at 0.6 m/s).
- Using 20.9 kJ per L O₂, that is about 383 W metabolic and **C ≈ 0.84 kJ/m**. This is consistent with Pendergast 2003 (0.88 kJ/m at 0.6 m/s) and the 1996 range (30–50 L O₂/km ≈ 0.63–1.05 kJ/m).
- Applying η_o ≈ 0.10 gives a total mechanical output of about **38 W for both legs and all joints**.
- An η_F of 0.70 on 15.5 W of drag power gives about 22 W of useful propulsive mechanical power. The remainder of the ~38 W is internal work.

**Air use**
- With VE ≈ 20 × VO₂ (Koch's ratios are 19.7 and 19.8), surface-equivalent ventilation at 0.457 m/s is about 22 L/min.
- Gas drawn from the tank scales with ambient pressure, for example about 66 L/min at 20 m (3 bar).

**Kinematics**
- The project's 2.18 s period (0.46 Hz) gives 0.457 × 2.18 ≈ **1.0 m per kick**. This matches Zamparo's 0.9 m (bi-fins) to 1.22 m (monofin).
- The frequency is at the bottom of the 0.5–1.5 Hz human finned range in Johnson & Goldfarb 2024. It is also below DiveMate's implied about 0.63 Hz.

### Gaps
- No primary study found that gives air consumption (SAC, L/min) against speed for finned scuba at exactly 0.4–0.6 m/s. Values above are derived from VO₂ fits and ventilation ratios.
- The 1996 MSSE full text (drag–speed curves, cross-sectional areas) was paywalled.
- The two garbled PubMed fits from Pendergast 2003 (least and most economical fins) need the original PDF.
- Exact units of Zamparo 2006's "10.6 kJ m⁻¹ kg⁻¹" should be checked in full text.
- "Nicolini" and "Termin" first-author fin-energetics papers: none found beyond Termin as co-author on Zamparo 2002 and 2006 and Pendergast 2003.

---

## 4. Flutter-kick biomechanics: joint angles, moments, EMG during fin swimming

### Takeaway
In finned scuba flutter kicking at 0.38–0.81 m/s, measured ROMs are:
- hip about 39–42°;
- knee about 57–63° (another dataset reports only about 25°);
- ankle about 68–100°.

Peak knee angular velocity is about 123–308°/s. The kick is a hip-driven proximal-to-distal bending wave, and the quadriceps is the main power source (PKU J Biomech 2026).

No published in-water inverse dynamics gives knee moments for finned scuba kicking. The closest values are:
- robotic hip-torque data (Vanderbilt);
- SWUM-based joint torques for barefoot dolphin and flutter kicks (Yamakawa 2026, Sugimoto 2008; numbers not retrieved);
- a 34.8 N·m knee torque for wading (EPJ 2026).

### Cited Findings
**PKU flutter-kick study (Yang 2026)**
- Yang R., Ju Z., Xu M., Zheng E., Zhou Z., Wang Q., "Biomechanical analysis of the flutter kick in diving: kinematics, muscle activation and coordination of lower limbs", *J Biomech* 205:113285 (Aug 2026). — [PubMed 42259155 / doi 10.1016/j.jbiomech.2026.113285](https://pubmed.ncbi.nlm.nih.gov/42259155/)
  - Setup: 10 divers swam 100 m at normal and fast self-selected speeds, with 8-muscle sEMG.
  - Phases: two transition phases, a power phase and a recovery phase. Movement is a bending wave with **hip-driven sequential activation of knee then ankle**.
  - Muscle roles: **the quadriceps are the primary power source**, while the shank muscles stabilise. Two synergies were found, with tibialis anterior and gastrocnemius lateralis active in both and showing the highest co-activation.
  - Speed effects: faster swimming raised all peak joint angular velocities, enlarged ankle ROM and delayed peak ankle velocity. Activation was longer and larger, but the pattern was unchanged.

**Wojtków & Nikodem 2017 (professional divers)**
- Wojtków M., Nikodem A., "Biomechanics of diving: the influence of the swimming speed on the kinematics of lower limbs of professional divers", *Acta Bioeng Biomech* 19(4):117–125 (2017). 4 professional divers, sagittal video at 25 fps, in a 25 m pool 1.9 m deep. — [doi 10.5277/ABB-00998-2017-01](https://doi.org/10.5277/ABB-00998-2017-01)
- Range of motion (mean ± SD):

| Speed (m/s) | Hip ROM | Knee ROM | Ankle ROM |
|---|---|---|---|
| 0.38 | 39 ± 9° | 57 ± 17° | 68 ± 17° |
| 0.49 | 40 ± 12° | 61 ± 21° | 68 ± 18° |
| 0.81 | 42 ± 7° | 63 ± 14° | 100 ± 24° |

- Peak angular velocity:

| Speed (m/s) | Hip | Knee | Ankle |
|---|---|---|---|
| 0.38 | 72 °/s | 123 °/s | 170 °/s |
| 0.49 | 89 °/s | 157 °/s | 189 °/s |
| 0.81 | 171 °/s | 308 °/s | 630 °/s |

- Peak knee angular acceleration is 1098 / 1418 / 6507 °/s² at the three speeds.
- Fins: three sizes 0.60–0.71 m long, 0.24–0.27 m wide at the tip and 0.17–0.20 m at the foot pocket, with areas 0.072–0.097 m².
- The paper contrasts its results with Samimy et al. (Buffalo), who reported hip about 54°, knee about 25° and ankle about 20° ROM for the "efficient" flutter kick, and argued thrust should come from the hip with little knee and ankle motion. Samimy is cited secondarily.

**Vanderbilt reference ranges**
- Human finned swimming: amplitude about 20–40°, frequency about 0.5–1.5 Hz, mean thrust about 10–50 N, citing Pendergast 2003, Samimy 2005, Zamparo 2002 and Christianson 1965. — [Johnson & Goldfarb, Robotica 2024](https://www.cambridge.org/core/product/8A001ECC640016B6C9D238E2507E8497/core-reader)

**Barefoot underwater kicking (swimmers)**
- Yamakawa K.K., Homoto K., Nakashima M., Shimojo H., Nakazono Y., Sengoku Y., Takagi H., "Differences in kinematics, kinetics, and muscle activity between underwater dolphin kicking and flutter kicking...", *Sports Biomech* 25(2):249–264 (2026). 8 male swimmers in a flume, with joint torques estimated by the SWUM/"Swumsuit" simulator. Underwater flutter kick (UFK) versus dolphin kick (UDK):
  - smaller kick amplitude and joint ROM;
  - lower muscle activity;
  - **lower peak hip and knee joint torques**;
  - lower propulsion in both the down- and up-kick.
  - Source: [PubMed 39882762 / doi 10.1080/14763141.2025.2458473](https://doi.org/10.1080/14763141.2025.2458473)
- Yamakawa K.K., Shimojo H., Takagi H., Sengoku Y., *Front Sports Act Living* 4:829618 (2022). Underwater undulatory swimming at 70 / 80 / 90% of maximum speed:
  - kick frequency 1.46 / 1.75 / 2.11 Hz;
  - amplitude 0.60 / 0.58 / 0.54 m;
  - peak knee flexion 63.7 / 61.0 / 58.7°;
  - peak knee flexion velocity 333 / 409 / 498 °/s;
  - hip ROM 36.0 / 33.8 / 32.3°;
  - peak ankle plantarflexion about 64–66°.
  - Source: [doi 10.3389/fspor.2022.829618](https://doi.org/10.3389/fspor.2022.829618)
- Gatta G., Cortesi M., Di Michele R., "Power production of the lower limbs in flutter-kick swimming", *Sports Biomech* 11(4):480–491 (2012). In 18 male swimmers using a towing method, barefoot kick power peaked at **about 54 ± 8 W near 1.27 m/s** and fell to about 17 ± 10 W at 2.0 m/s. This comes from a search-result summary of the abstract. — [PubMed 23259238](https://pubmed.ncbi.nlm.nih.gov/23259238/)
- Sugimoto S., Nakashima M., Ichikawa H., Nomura T., "Simulation analysis of thrusts and joint torques during underwater dolphin kick", *J Soc Biomech* 32(2):90–97 (2008). Joint torques were computed with SWUM from 8 elite swimmers. The feet generate most thrust, and lower-limb joint torques and the trunk contribute substantially. Peak torque values were not retrieved. — [doi 10.3951/sobim.32.90](https://doi.org/10.3951/sobim.32.90)

**EMG in fin swimming**
- Jammes Y., Delliaux S., Coulange M., et al., "EMG changes in thigh and calf muscles in fin swimming exercise", *Int J Sports Med* 31:548–554 (2010). 7 subjects did an incremental maximal fin swim.
  - sEMG RMS rose and median frequency fell in proportion to VO₂: **VM −29%, GM −39%, TA −19%**.
  - There was no M-wave change. The authors read this as recruitment of fatigue-resistant motor units.
  - The ventilatory threshold was absent in 4/7 subjects.
  - Source: [doi 10.1055/s-0030-1251993](https://doi.org/10.1055/s-0030-1251993)
- DiveMate unassisted EMG (RF, BF, ST): see Q1. — [arXiv HTML](https://arxiv.org/html/2606.11704)

**Monofin kinematics**
- Rejman M., Ochmann B., "Modeling of monofin swimming technique: optimization of feet displacement and fin strain", *J Appl Biomech* 25:340–350 (2009).
  - Optimal foot dorsiflexion is limited to −20° on the upbeat.
  - Fin-tip angle of attack is limited to 37° (down) and −26° (up).
  - Proximal fin bend is 35° down and −27° up.
  - Source: [doi 10.1123/jab.25.4.340](https://doi.org/10.1123/jab.25.4.340)

### Inferences
**Project knee demand versus measured kinematics.** With the project's quadratic knee drag τ = 29.3·ω²:
- The 79–123 N·m peak demand corresponds to a peak knee angular velocity of only about 1.64–2.05 rad/s (94–117 °/s). Wojtków measured 123 °/s at 0.38 m/s and 157 °/s at 0.49 m/s.
- Applying the same model to those measured velocities gives 135–220 N·m.
- So the project's peak-demand band is consistent with slightly slower-than-measured knee motion. If the model is driven with measured kinematics at 0.457 m/s, it would predict about 150–200 N·m. That is about 3–4× the 34.8 N·m modelled for wading, and about 7–9× DiveMate's 22 N·m hip assist.
- This deserves a sensitivity check.

**Mechanical power check.** With a sinusoidal knee motion of 60° ROM at 0.46 Hz (peak ω ≈ 1.51 rad/s), the project's drag term alone dissipates P̄ = k·(4/3π)·ω³ ≈ 43 W per knee, about 85 W for two knees.
- This exceeds the total mechanical power of about 38 W inferred from η_o ≈ 0.10 (Q3), and the about 22 W of propulsive power.
- So the "fin normal to flow, Cd 1.1, full fin area" assumption probably overstates knee hydrodynamic load by about 2×.
- Two reasons are likely. Fins meet the flow at an angle of attack well below 90° (Rejman's ≤37°). And Johnson & Goldfarb measured a viscous (linear in ω), not quadratic, hip load.

**Which joint dominates.** The hip-driven wave (Yang 2026) combined with "quadriceps as primary power source" suggests knee extension during the down-kick is the power stroke. That supports knee-extension assist timing (as in Wu 2025), while DiveMate's results show hip assist is at least as effective.

### Gaps
- No published inverse-dynamics knee moments (N·m) for **finned** scuba flutter kicking were found. The Yamakawa 2026 and Sugimoto 2008 torque magnitudes are paywalled or in Japanese.
- The full kinematic and EMG numbers of Yang 2026 (J Biomech) were not accessible beyond the abstract.
- Samimy 2005 (Buffalo flutter-kick technique) is cited only secondarily; its primary record was not located.
- No 3D (frontal/transverse) finned flutter-kick data were found.

---

## 5. Hydrodynamic modelling of human limbs and swimming-human simulators: coefficients used

### Takeaway
The standard human-swimming simulator, SWUM (Nakashima, Tokyo Tech), uses strip theory with experimentally identified coefficients:
- added mass **Ca = 0.65**;
- normal drag **Cn = 1.08**;
- tangential drag **Ct = 0.036**;
- segment specific gravity 1.042 (chest 0.7).

The project's knee coefficients (drag 29.3 N·m·s², added inertia 9.51 kg·m²) can be reproduced almost exactly by strip theory on the 0.50 × 0.19 m fin with Cd = 1.1 and an ideal flat-plate Ca = 1.0, if the fin spans 0.55–1.05 m from the knee. Using SWUM's Ca = 0.65 instead would lower the added inertia by about 35%, to about 6.1 kg·m².

Measured leg/foot drag coefficients during knee extension are much lower: Cd 0.1–0.3 barefoot and 0.8–1.0 with a hydro-boot.

### Cited Findings
**SWUM**
- Nakashima M., Satou K., Miura Y., "Development of Swimming Human Simulation Model Considering Rigid Body Dynamics and Unsteady Fluid Force for Whole Body", *J Fluid Sci Tech* 2(1):56–67 (2007). — [doi 10.1299/jfst.2.56](https://doi.org/10.1299/jfst.2.56); [PDF on J-STAGE](https://www.jstage.jst.go.jp/article/jfst/2/1/2_1_56/_pdf/-char/en)
  - Body: 21 truncated elliptic-cone segments. Fluid force per strip is added-mass inertia plus normal drag (∝ normal velocity squared, combining lift and drag) plus tangential drag, plus buoyancy.
  - Ca and Cn were identified with a rotating limb model in water (measuring root bending moment). Trial values were Ca = 0.472–0.831 and Cn = 0.994–1.192, averaged to **p = 1.0, Ca = 0.65, Cn = 1.08**. Model-versus-experiment error was about 5% (mean normalised error 0.048). For comparison, the paper cites a conventional cylinder drag coefficient of 0.68–0.82.
  - **Ct = 0.036** was identified from gliding (non-dimensional passive drag 0.00904, passive drag coefficient about 0.03).
  - Specific gravity 1.042 for all segments except the chest (0.7). Time step 0.002 s.
  - Simulated six-beat front crawl was 7.5% slower than real swimming.
- Nakashima M., Suzuki S., Nakajima K., "Development of a Simulation Model for Monofin Swimming", *J Biomech Sci Eng* 5(4):408–420 (2010).
  - SWUM was extended with an elastic monofin whose bending stiffness and damping came from static and dynamic bending tests. Fin fluid-force coefficients were identified in a circulating water tank.
  - Cycle-mean velocity matched experiment within 10%. Coefficient values were not in the abstract.
  - Source: [doi 10.1299/jbse.5.408](https://doi.org/10.1299/jbse.5.408)
- Koga D., Kuramoto A., Nakashima M., *Comput Methods Biomech Biomed Engin* (online 6 Nov 2025). A simplified motion-capture-to-SWUM workflow; simulated hand and foot fluid forces resembled forces measured with pressure sensors. — [doi 10.1080/10255842.2025.2579772](https://doi.org/10.1080/10255842.2025.2579772)
- Takagi H., Nakashima M., et al., "How do swimmers control their front crawl swimming velocity?", *Sports Biomech* 22(12):1552–1571 (2023).
  - Review defining the SWUM force decomposition (F_normal and F_tangent ∝ segment velocity², F_addmass, F_buoyant).
  - It notes resistive force rising with roughly the cube of velocity at racing speeds.
  - Source: [doi 10.1080/14763141.2021.1959946](https://doi.org/10.1080/14763141.2021.1959946)

**Measured and modelled leg drag**
- Pöyhönen T., Keskinen K.L., Hautala A., Mälkiä E., "Determination of hydrodynamic drag forces and drag coefficients on human leg/foot model during knee exercise", *Clin Biomech* 15:256–260 (2000).
  - Method: a prosthetic lower leg on an isokinetic dynamometer in a tank, at 250–300 °/s.
  - Peak drag: **61 N at 300 °/s barefoot** and **270 N at 270 °/s with a hydro-boot** (+30% frontal area).
  - Cd across the ROM: **0.3 → 0.1 barefoot** and **1.0 → 0.8 with the boot**. Cd was highest early in extension (150–140° flexion), and velocity had little effect on Cd.
  - Source: [doi 10.1016/s0268-0033(99)00070-4](https://doi.org/10.1016/s0268-0033(99)00070-4)
- Biscarini A., Cerulli G., "Modeling of the knee joint load in rehabilitative knee extension exercises under water", *J Biomech* 40:345–355 (2007). A strip-theory knee model with drag and added-mass coefficients for a shank fitted with a rectangular resistive plate; it solves inverse dynamics for patellar tendon and tibiofemoral forces. Coefficient values were not in the abstract. — [doi 10.1016/j.jbiomech.2005.12.018](https://doi.org/10.1016/j.jbiomech.2005.12.018)

**Hip load as viscous (Vanderbilt)**
- Johnson & Goldfarb 2024 found that the fin plus leg load at the hip is well modelled as **viscous (linear in angular velocity)**, with a coefficient that depends on the fin. They give no numerical coefficient in the text. — [Robotica 2024](https://doi.org/10.1017/S0263574724001231)

**CFD and fin structure**
- No peer-reviewed CFD or FSI study of a human-worn **scuba** bi-fin with numbers was found. One ProQuest thesis abstract describes CFD with structural coupling of a flat-plate fin that varies stiffness for thrust, power and efficiency, ending in SCUBA-fin design recommendations; author and year are unverified. — [ProQuest 276382041](https://search.proquest.com/docview/276382041)
- Flexible-flapper FSI work (non-human) finds maximum thrust at maximum trailing-edge deformation. — [Applied Sciences 12:12693 (2022)](https://www.mdpi.com/2076-3417/12/24/12693)
- Cohen, Cleary & Mason (2012) ran a smoothed-particle-hydrodynamics simulation of human dolphin kicking (cited within Yamakawa 2022). — [Yamakawa 2022](https://doi.org/10.3389/fspor.2022.829618)

### Inferences
**Strip-theory reproduction of the project's coefficients** (my calculation; fin normal to flow, ρ = 1000 kg/m³, Cd = 1.1, fin chord 0.19 m, span 0.50 m):

| Fin span from knee axis | k_drag (N·m·s²) | I_added, Ca = 0.65 (kg·m²) | I_added, Ca = 1.0 (kg·m²) |
|---|---|---|---|
| 0.45–0.95 m | 20.2 | 4.7 | 7.2 |
| 0.55–1.05 m | 29.4 | 6.1 | 9.4 |

- Formulas: k = ½ρCd·w·(r₂⁴ − r₁⁴)/4 and I = Ca·ρπ(w/2)²·(r₂³ − r₁³)/3.
- The project's 29.3 N·m·s² and 9.51 kg·m² therefore imply Ca ≈ 1.0 (ideal 2D plate) and a fin starting about 0.55 m from the knee.
- Both are upper-bound choices. Real fins have Ca < 1 because of finite aspect ratio, and SWUM's measured limb value is 0.65. Real fins also present a reduced angle of attack, and flexible fins deform to reduce the projected area.
- A defensible sensitivity range is k ≈ 15–30 N·m·s² and I_added ≈ 5–9.5 kg·m².
- Compare k with a bare shank and foot: Pöyhönen's 61 N at 5.2 rad/s with a ~0.35 m lever implies k ≈ 0.8 N·m·s². The fin is therefore responsible for over 95% of the knee hydrodynamic load in the project's model.

**Ratio check.** The project's added/rigid inertia ratio (9.51/1.04 ≈ 9×) is plausible for a finned shank. It means the knee actuator in water drives about 10× the effective inertia it would on land. This matters for MuJoCo and OpenSim stability; MuJoCo's ellipsoid fluid model uses its own built-in added-mass formulation, which should be checked against these values.

**Implementation pattern.** SWUM shows quasi-static strip-theory models (blade-element, without solving the flow) work within about 5–10% when the coefficients are identified experimentally. This is the established validation pattern the project's Python and MuJoCo models can cite.

### Gaps
- No measured added-mass coefficient for a human shank or finned foot was found, and no measured Cd for a scuba fin at realistic angles of attack.
- Monofin fluid coefficients (Nakashima 2010) and Biscarini's coefficient values were not in the accessible abstracts.
- No coupled CFD + musculoskeletal (e.g., OpenSim + CFD) study of finned flutter kicking was found. SWUM + EMG (Yamakawa 2026) is the closest.

---

## 6. How divers adapt kinematics to added devices or to fatigue

### Takeaway
Divers do change technique:
- **With assistance:** DiveMate users kicked with about 23% more thigh ROM and 24–30% faster peak kick velocity at unchanged speed.
- **With speed or effort:** frequency and ankle ROM increase while the activation pattern is preserved.
- **With inexperience or load:** divers shift from a hip/thigh-oriented style to a less efficient knee/calf-oriented style, raising ventilation about 33%.
- **With fatigue:** EMG median frequency falls 19–39% in fin swimming.

No study tracked multi-session adaptation to an underwater exoskeleton.

### Cited Findings
- **DiveMate assistance (single session, n = 7):** thigh ROM +23.4% (p = 0.078), peak down-kick velocity +29.9%, peak up-kick velocity +23.9%, down-kick duty factor −1.0% (n.s.), speed n.s. The authors list "no assessment of adaptation or cumulative fatigue" as a limitation. — [arXiv HTML](https://arxiv.org/html/2606.11704)
- **PKU knee exo press release:** divers "adapted well", showing natural movement patterns. No numbers are given. — [EurekAlert](https://www.eurekalert.org/news-releases/1106353)
- **Experience and style (Koch 2022):** the efficient hip/thigh-oriented style shifts to a knee/calf-oriented style. Beginners have higher VE (31.5 vs 23.7 L/min) and higher VO₂ (1.6 vs 1.2 L/min) at the same 5 kg load. — [Koch et al. 2022](https://doi.org/10.1007/s00421-022-05009-y)
- **Speed (Wojtków & Nikodem 2017):** at slow pace (≤0.5 m/s) divers choose "comfort" over efficiency. At 0.8 m/s, ankle ROM rises from 68° to 100° and peak angular velocities roughly double. — [doi 10.5277/ABB-00998-2017-01](https://doi.org/10.5277/ABB-00998-2017-01)
- **Speed (Yang 2026):** with speed, activation duration and amplitude increase while synergies are preserved, ankle ROM increases, and peak ankle velocity comes later. — [PubMed 42259155](https://pubmed.ncbi.nlm.nih.gov/42259155/)
- **Fatigue (Jammes 2010):** during maximal fin swimming, EMG median frequency fell by 29% (VM), 39% (GM) and 19% (TA). — [doi 10.1055/s-0030-1251993](https://doi.org/10.1055/s-0030-1251993)
- **Trim and buoyancy:** gear location and density can raise swim cost 30% at slow speed, and extra tanks or a dry suit add 25%. This is relevant to the 4.9 kg DiveMate and any knee exo mass. — [Pendergast 1996](https://doi.org/10.1097/00005768-199605000-00006)
- **Leg-sinking moment:** a 73% rise in underwater torque raised C about 20% via about 35% more active drag. — [Zamparo 1996](https://doi.org/10.1007/BF02425476)
- **Monofin fatigue:** in a progressive fatigue test on 3 elite monofin swimmers, smaller hip and ankle amplitudes were associated with better propulsion through lower drag. — [Rejman & Szkudlarek, Methods Protoc 8:19 (2025)](https://doi.org/10.3390/mps8010019)
- **Monofin sprint:** apnea sprinting over 50 m held kick frequency at about 137–140 kicks/min (≈2.3 Hz) across conditions, with fewer kicks underwater. — [Kalaitzoglidis et al., Sports 14:406 (2026)](https://doi.org/10.3390/sports14090406)

### Inferences
- **Simulate the adaptation.** A simulation that prescribes identical kinematics with and without the exoskeleton will miss the main behavioural response seen in DiveMate: larger and faster kicks at the same speed. A predictive (Moco tracking plus effort) formulation that lets kinematics change under assistance would mirror the experimental finding better.
- **Device mass and trim.** An exoskeleton's mass and buoyancy distribution plausibly cost up to 25–30% extra energy through trim and drag, per the Pendergast and Zamparo findings. This is comparable to the reported assistance benefits (−22.7% to −47%). DiveMate's Wo-Assist control (device worn, harness off) is the right way to isolate it.
- **Matching the paper's population.** The beginner-versus-expert style difference (knee/calf versus hip/thigh) suggests knee assistance may matter most for less experienced divers, which is a testable framing for the paper.

### Gaps
- No longitudinal or multi-session adaptation study for any underwater exoskeleton was found.
- No study reports how kick frequency or amplitude changes with fatigue in finned scuba divers specifically; the fatigue evidence is EMG-spectral (Jammes) or from monofin athletes.
- The Koch 2022 full text, which describes how "style" was classified, was not retrievable (403).
