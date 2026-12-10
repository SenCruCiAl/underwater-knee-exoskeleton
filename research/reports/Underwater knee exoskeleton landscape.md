# Hip exoskeletons overtake knee assist underwater

As of December 2026, no company sells an underwater exoskeleton. The research field consists of three peer-reviewed lower-limb devices from two Chinese labs. The first is Peking University's (PKU) cable-driven knee exoskeleton, which our project rebuilds (Wu 2025, **−22.7% net air**). The second is the Shenzhen Institutes of Advanced Technology's (SIAT) soft hip exosuit PEAKED (IEEE T-RO 2025, **−29.8% air consumption rate**). The third is PKU's own hip successor DiveMate (SmartBot 2026), which weighs **4.86 kg instead of 9 kg** and cut net gas use by **47.0%** in a pool. Our four simulations (a Python digital twin, a browser lab, OpenSim + Moco and a MuJoCo hardware model) therefore reproduce a device its own lab has already moved past. Even so, they hold ground nobody else has claimed: no paper, open-source framework or competition simulates a diving exoskeleton's transmission and controller in water.

Two findings change our earlier review. First, a power-balance check against fin-swimming energetics shows that our modelled knee drag alone dissipates about **twice the mechanical power a whole finning diver produces**. Three models landing within one SEM of the measured −20.9% quadriceps drop therefore does not yet show that they are valid. Second, granted patents from SIAT, PKU and USTC already cover waterproof motors pulling cables to the knee, hip and ankle, so the paper cannot claim a new architecture.

The market positions the device as a way to make finning cheaper. It does not compete with diver scooters, which move divers three to four times faster. The electronics review shows that the hardware plan's HX711 cannot reach 200 samples/s, and that the load cell's drift in cold water, not ADC noise, limits force accuracy. Our closed-loop experiments add two things. At its slowest setting the HX711 silently drives the cable to 259 N. The inverter must carry 30 A of phase current, not the 10 A the plan assumed. The paper should claim an open, multi-fidelity simulation with the controller in the loop, whose design loads and dose–response predictions are bounded by a sensitivity analysis on the water forces. Its next step should be a hip-assist case, so that the same models can test the knee-versus-hip question DiveMate opened.

## Two labs and three devices now define underwater assistance

The underwater exoskeleton field is young and concentrated in two Chinese labs. **PKU's Wang Qining group** built its devices in this order:

- **2018, soft concept.** A soft underwater exoskeleton concept ([CBS 2018](https://doi.org/10.1109/CBS.2018.8612270)).
- **2020, "Powered Swimsuit".** Actuators in a back cabin pulled cables to the fin soles. In three competitive breaststroke swimmers it cut peak gastrocnemius and soleus sEMG by **49.1% and 74.5%** ([T-MRB 2020](https://doi.org/10.1109/TMRB.2020.2993360); [abstract](https://www.researchgate.net/publication/341260053_An_Underwater_Lower-Extremity_Soft_Exoskeleton_for_Breaststroke_Assistance)).
- **2025, knee design paper.** The knee device first appeared as an AIM 2025 design paper ([AIM 2025](https://doi.org/10.1109/AIM64088.2025.11175772)).
- **2025, the T-RO paper we rebuild.** Crossref lists its first author as **Xianda Wu** ([Crossref](https://doi.org/10.1109/TRO.2025.3621405)).
- **2025, phase estimator.** An adaptive-oscillator estimator of kick phase ([ICARM 2025](https://doi.org/10.1109/ICARM65671.2025.11293689)).
- **2026, flutter-kick biomechanics.** A study of 10 divers describes the kick as a bending wave driven from the hip, with the **quadriceps as the primary power source** ([J Biomech 2026](https://pubmed.ncbi.nlm.nih.gov/42259155/)).
- **2026, DiveMate.**

**SIAT's Wu Xinyu team** published three pieces:

- **PEAKED in T-RO**, earlier in the same volume as the PKU knee paper ([T-RO 41:2127–2143](https://doi.org/10.1109/TRO.2025.3543264)).
- **A kick-phase estimator** based on adaptive oscillators that needs no training data. It cut estimation error by **49.5%** ([T-MECH 2026](https://doi.org/10.1109/TMECH.2025.3650487); [CAS news](https://english.cas.cn/newsroom/research-news/202603/t20260324_1153237.shtml)).
- **A Science Robotics Focus (perspective) piece** in October 2026 ([Sci. Robot.](https://doi.org/10.1126/scirobotics.aed7305)).

Outside China the record is thin:

- IHMC concept designs from 2004 ([ICRA 2004](https://doi.org/10.1109/ROBOT.2004.1302493)).
- Vanderbilt's robotic flutter-kick testbed ([Robotica 2024](https://doi.org/10.1017/S0263574724001231)).
- A thruster clamped to the diver's tank that guides the diver by touch ([arXiv 2610.01906](https://arxiv.org/html/2610.01906)).
- An early-stage FSU student project ([FSU UROP](https://cre.fsu.edu/urop-project/20331)).

No military kick-assist programme exists. The US Navy's DSEND "Iron Man suit" is a one-atmosphere suit that does not assist the diver's muscles. Its first open-water evaluation was in June 2026 ([NAVSEA](https://www.navsea.navy.mil/Media/News/Article-View/Article/4529622/keyport-hosts-dsend-first-ever-open-water-evaluation/)).

**DiveMate is the device our paper must now be measured against** ([arXiv](https://arxiv.org/html/2606.11704); [SmartBot](https://doi.org/10.1002/smb2.70066)).

- **Hardware.** It is a bilateral hip exoskeleton. A custom brushless motor with a 9:1 single-stage reducer drives a carbon-fibre thigh rod directly. It peaks at 30 N·m and assists at **22 N·m**, the level every participant chose. The whole device weighs **4.86 kg**, with a 24 V, 3000 mAh battery that lasts about an hour of diving.
- **Sensing.** One Xsens MTi-3 IMU per thigh feeds a phase-portrait estimator that detects kick events with 99.6% accuracy and a 53 ms delay.
- **Results.** In seven first-time male users (mean mass 86 kg) it cut the **net gas consumption rate by 47.0%**, the gross rate by 35.5% and the cost of transport by 31.4%. It extended dive duration by 54.9%, with swimming speed unchanged. Two divers also used it at 30 m in Fuxian Lake.
- **Control condition.** The device stayed on with the thigh harness unfastened. This matches Wu's "assist off" condition. Against that same kind of comparator, Wu's knee device saved **22.8 ± 5.3%**, half of DiveMate's figure.
- **The authors' argument.** The hip leads the flutter kick, and assistance further down the leg adds leg inertia, so hip assistance wins underwater.

PKU had told the press it would next test in open water and use lighter materials ([heise](https://heise.de/-11086133)). DiveMate is that step, but at the hip.

The three headline numbers are not on one scale:

- **Wu** reports net air cost at a fixed 0.457 m/s.
- **PEAKED** reports an "air consumption rate", which 2026 press re-described as respiratory minute volume ([IEEE Xplore](https://ieeexplore.ieee.org/document/10891852/); [EurekAlert](https://www.eurekalert.org/news-releases/1150427)). DiveMate's authors describe the PEAKED tests as a handrail-based setup with about 10 N·m of assist.
- **DiveMate** reports a net gas rate over self-paced laps.

Ranking them is still informative, because the gap is large and points one way. Every device with air data assists the hip or the knee. No ankle device has metabolic outcomes. The hip devices report the larger savings at similar normalised torque: about 0.26 N·m/kg for DiveMate (our arithmetic: 22 N·m ÷ 86 kg) against 0.2 N·m/kg for Wu.

**The divers' kicking changed in opposite directions with the two devices, and that suggests the most useful new hypothesis.**

- **Knee assistance (Wu).** Divers shrank hip range of motion by 47.3% and knee range by 23.7%, and lengthened the kick cycle by 9.1% (none significant).
- **Hip assistance (DiveMate).** Divers enlarged thigh range by 23.4% (p = 0.078) and kicked 24–30% faster at peak (p < 0.05), at the same speed ([arXiv](https://arxiv.org/html/2606.11704)).
- **Diving style and experience.** Koch and colleagues found that inexperienced divers drift from an efficient hip/thigh-oriented style toward a knee/calf-oriented style. At the same load they breathe **31.5 vs 23.7 L/min** ([Koch 2022](https://doi.org/10.1007/s00421-022-05009-y)).

Together, these suggest that a knee device pulls divers toward a knee-dominated kick that limits its own air saving, while a hip device amplifies the pattern skilled divers already use. The same evidence points to the niche where knee assistance should matter most: novice divers. Wu tested divers with 6.0 ± 5.4 years of experience. Our simulations cannot test this yet, because they prescribe the measured kinematics instead of predicting them.

Torque is the last new fact. Every real underwater device applies 10–22 N·m, while our models put the unassisted knee-extension demand at 79–123 N·m. Vanderbilt's submersible hip drive found three things ([Robotica 2024](https://doi.org/10.1017/S0263574724001231)):

- The water load at the hip behaves like a **viscous load, proportional to angular velocity**.
- Thrust and power scale with the square of amplitude × frequency.
- Thrust per watt stays nearly constant across fins.

Vanderbilt's human-in-the-loop trials are described as the first demonstration of exoskeleton thrust augmentation, but that work is embargoed until October 2027 ([Vanderbilt IR](https://ir.vanderbilt.edu/items/a8c8db71-2e8a-4aa5-ade3-aca03b627174)).

**Table 1. Underwater and swimming exoskeleton research devices, with our project placed last**

| Device (group, venue) | Joint and actuation | Mass, assist | Subjects and setting | Comparator | Headline result |
|---|---|---|---|---|---|
| Powered Swimsuit (PKU, [T-MRB 2020](https://doi.org/10.1109/TMRB.2020.2993360)) | Ankle; actuators in a back cabin pull cables to the fin soles | n/a | 3 competitive swimmers, breaststroke with fins | not stated | Peak sEMG −49.1% gastrocnemius, −74.5% soleus (abstract) |
| PEAKED (SIAT, [T-RO 2025](https://doi.org/10.1109/TRO.2025.3543264); [Sci. Robot. Focus 2026](https://doi.org/10.1126/scirobotics.aed7305)) | Hip flexion/extension; soft suit, two-way "lasso" cable, cascaded force-integral control ([ScienceNet](https://news.sciencenet.cn/htmlnews/2025/3/539747.shtm)) | ≈10 N·m (DiveMate authors' estimate) | 9 participants (ScienceNet); handrail-based setup per DiveMate | not confirmed | Air consumption rate −29.77 ± 7.68% flutter kick, −25.70% frog kick, −18.35% underwater walking |
| Wu 2025 knee (PKU, [T-RO 41:6364–6383](https://doi.org/10.1109/TRO.2025.3621405)) | Knee extension; back-mounted BLDC with 6:1 gear, clutch-spring pulley, Bowden cable, continuum structure | ≈9 kg; 0.2 N·m/kg (≈16 N·m) | 6 experienced divers (EMG n = 5); 50 m pool at 2 m depth; 0.457 m/s | no exo; assist off | Net air −22.7 ± 10.0% (−22.8 ± 5.3% vs assist off); peak quadriceps −20.9 ± 7.5% |
| DiveMate (PKU, [SmartBot 2026](https://doi.org/10.1002/smb2.70066)) | Hip flexion/extension; BLDC with 9:1 gear, direct carbon thigh rod | 4.86 kg; 22 N·m (≈0.26 N·m/kg) | 7 first-time male users in a pool; 2 divers at 30 m in a lake | device worn, harness unfastened | Net gas −47.0%, gross −35.5%, cost of transport −31.4%, dive duration +54.9% ([arXiv](https://arxiv.org/html/2606.11704)) |
| Vanderbilt finned-swimming exo ([ICRA 2023](https://doi.org/10.1109/ICRA48891.2023.10161195); [Robotica 2024](https://doi.org/10.1017/S0263574724001231)) | Hip; frameless BLDC with 90:1 chain drive; knee and ankle held passive | ≈150 N·m continuous capability | Robotic testbed; human tests in an embargoed thesis | — | 50 N thrust at 0.5–1.1 Hz; viscous hip load; thrust ∝ (amplitude × frequency)² |
| Hunan cable hip exo ([J Field Robot 2024](https://doi.org/10.1002/rob.22484)) | Hip; cables; CNN-BiLSTM-attention network predicts the swimmer's intended motion | n/a | 3 elite swimmers | — | Heart rate only; no numbers in abstract |
| SIAT amphibious hip exo ([Front Neurosci 2024](https://doi.org/10.3389/fnins.2024.1472184)) | Hip; adaptive oscillator + TCN-LSTM | n/a | 7 subjects, land treadmill; underwater training data came from a swimming fluid simulator | — | Land EMG-fatigue tests only |
| RADMCS ([arXiv 2610.01906](https://arxiv.org/html/2610.01906)) | Not an exoskeleton: two T200 thrusters clamped to the tank | — | 8 divers | — | Divers felt thrust at ≈10% of maximum; unit shifted and pinched at ≈80% in the ocean |
| Wading knee exo ([EPJ Web Conf 2026](https://doi.org/10.1051/epjconf/202635501007)) | Knee; Simscape model with PID control | simulation only | none | — | 34.76 N·m peak torque to carry a 51 kg load through waist-deep water |
| **Our project** | Knee; virtual replica of Wu 2025 in four simulations | 0 kg (virtual); 0.2 N·m/kg | No human data; uses the paper's kinematics | Same kinematics with cable force 0 | Predicted knee-extensor offload −19.1% (MuJoCo) to −29.3% (OpenSim, strike phase). No air prediction |

## A power balance puts our knee water load at about twice what divers produce

Our earlier review did not use the literature on fin-swimming energetics. That literature gives an independent check on the water load every one of our models depends on.

- **Pendergast et al. 2003.** Scuba swimming at 0.6 m/s costs **0.88 kJ/m**, with an overall efficiency (mechanical over metabolic power) of **0.10** ([Pendergast 2003](https://doi.org/10.1007/s00421-003-0919-y)). The same paper gives the diver-drag equation **D = 115.7·V^1.57**, as quoted by Wojtków and Nikodem ([Wojtków 2017](https://doi.org/10.5277/ABB-00998-2017-01)).
- **Average-fin oxygen uptake.** For male divers, VO₂ = 0.25 + 1.03·V + 1.83·V² L/min ([Pendergast UHM 2003](https://pubmed.ncbi.nlm.nih.gov/12841609/)).
- **Kick length and efficiency with fins.** Fins raise distance per kick to about **0.9 m (bi-fins) and 1.22 m (monofin)**. Fin propulsive (Froude) efficiency is about 0.66–0.76 ([Zamparo 2006](https://doi.org/10.1007/s00421-005-0075-7)).

At Wu's 0.457 m/s, these give the following (our arithmetic from the cited equations):

- Drag of **33.8 N** and drag power of **15.5 W**.
- VO₂ of about **1.10 L/min**, about 383 W of metabolic power.
- About **38 W of total mechanical output** for both legs and all joints, at an efficiency of 0.10.

Our quadratic knee drag term (k = 29.3 N·m·s²), driven through a sinusoidal 60° knee range at 0.46 Hz, dissipates about **43 W per knee and 85 W for both knees**. That is more than double the whole diver's mechanical output, before any hip or ankle work is counted.

Strip theory explains the excess. It reproduces our k and our added inertia of 9.51 kg·m² only if the fin meets the flow face-on over its full area, with Cd 1.1, and starts about 0.55 m from the knee, and only if the added-mass coefficient is that of an ideal flat plate (Ca = 1.0). Each of these is an upper bound:

- **Added mass.** SWUM, the standard human-swimming simulator, identified **Ca = 0.65 and Cn = 1.08** from a rotating limb in water, with about 5% model error ([Nakashima 2007](https://doi.org/10.1299/jfst.2.56)). Ca = 0.65 lowers the added inertia by about 35%, to about 6.1 kg·m².
- **Angle of attack.** Monofin tips meet the flow at no more than 37° ([Rejman 2009](https://doi.org/10.1123/jab.25.4.340)), not 90°.
- **Leg drag.** A bare leg's drag coefficient falls from 0.3 to 0.1 through knee extension ([Pöyhönen 2000](https://doi.org/10.1016/s0268-0033(99)00070-4)).
- **Form of the load.** Vanderbilt measured a load at the hip that is linear in velocity, not quadratic ([Robotica 2024](https://doi.org/10.1017/S0263574724001231)).

Our MuJoCo scene uses MuJoCo's ellipsoid fluid model with default coefficients on a rigid 0.50 m fin. It reaches a peak knee demand of 84 N·m against the Python twin's 79 N·m. The two formulations agree, but they share the same rigid, in-line fin and ideal added mass, so their agreement does not test the magnitude. MuJoCo's documentation also states that its ellipsoid added mass cannot be scaled and that drag coefficients "require tuning to the problem" ([MuJoCo fluid docs](https://mujoco.readthedocs.io/en/latest/computation/fluid.html)).

The strongest counter-argument comes from land data. Joshi and colleagues applied 15.7 N·m against an 81.9 N·m biological knee moment during squats. That cut the moment by 21.5% and vastus medialis EMG by 26.7% ([arXiv 2610.41981](https://arxiv.org/html/2610.41981)). Wu's roughly 16 N·m cut peak quadriceps EMG by 20.9%. If water behaved like land, that would imply a knee demand near 75–80 N·m, which is exactly our model's size. The measured EMG therefore supports our load while the power balance contradicts it.

The two can only partly be reconciled:

- **What the power check covers.** It tests only the dissipative drag term, not the added-mass inertia that dominates the reversal at maximum knee flexion. At about 20% of the kick, however, where both the demand and the assist peak, knee velocity is near its maximum and drag dominates.
- **Why the measured EMG cannot settle it.** Wu's −20.9% compares conditions in which the kick itself changed: knee range fell 24% and the cycle slowed. Our OpenSim model showed that switching from identical to each condition's own kinematics moves the strike-phase offload from −29% to −58%.
- **Uncertainty in the inputs.** The efficiency and the VO₂ fit come from other divers and fins. An error of about 30% in either still leaves the drag term well above the whole-body budget.

This matters for the paper. Suppose the true load is about half. Then the same 16 N·m against a 40–60 N·m demand predicts a **27–40% offload** (our arithmetic), which overshoots the measured value. Our "linear to 0.4 N·m/kg, no ceiling" dose–response would also reach full replacement of the biological moment sooner.

The paper should do three things:

- Rerun every simulation across k = 15–30 N·m·s² and added inertia 5–9.5 kg·m², plus a viscous load law.
- Report offloads as bands across those runs.
- Propose a bench measurement of the fin load, using the rotating-limb root-moment method that SWUM used to identify its coefficients.

**Table 2. Published water-load benchmarks against our models (our arithmetic where marked)**

| Quantity | Published benchmark | Our models | Verdict |
|---|---|---|---|
| Diver drag at 0.457 m/s | 33.8 N, 15.5 W from D = 115.7·V^1.57 ([Wojtków 2017](https://doi.org/10.5277/ABB-00998-2017-01)) (arithmetic) | Not computed; MuJoCo holds the diver in a 0.457 m/s stream | — |
| Metabolic power at 0.457 m/s | VO₂ ≈ 1.10 L/min ≈ 383 W, average-fin fit ([PubMed 12841609](https://pubmed.ncbi.nlm.nih.gov/12841609/)) (arithmetic) | Not modelled | Gap: no air prediction |
| Total mechanical power, both legs | ≈38 W at efficiency 0.10 ([Pendergast 2003](https://doi.org/10.1007/s00421-003-0919-y)) (arithmetic) | Knee drag alone ≈43 W per knee, ≈85 W for both | **About 2× above the benchmark** |
| Knee drag coefficient k | 20–29 N·m·s² by strip theory with the fin face-on; bare shank ≈0.8 ([Pöyhönen 2000](https://doi.org/10.1016/s0268-0033(99)00070-4)) (arithmetic) | 29.3 N·m·s² (Python twin and OpenSim) | Upper bound |
| Added inertia of finned shank | Ca 0.65 gives ≈6.1 kg·m² ([SWUM](https://doi.org/10.1299/jfst.2.56)); Ca 1.0 gives ≈9.4 kg·m² | 9.51 kg·m²; MuJoCo uses an ellipsoid added mass that cannot be scaled | Upper bound |
| Form of the load law | Viscous, linear in angular velocity, at the hip ([Robotica 2024](https://doi.org/10.1017/S0263574724001231)) | Quadratic | Form untested |
| Distance per kick | 0.9 m with bi-fins, 1.22 m with a monofin ([Zamparo 2006](https://doi.org/10.1007/s00421-005-0075-7)) | 1.0 m (0.457 m/s × 2.18 s) | Consistent |
| Kick frequency | Human finned range 0.5–1.5 Hz ([Robotica 2024](https://doi.org/10.1017/S0263574724001231)); DiveMate ≈0.63 Hz (implied) | 0.46 Hz (Wu's measured period) | Low end, but measured |
| Peak knee angular velocity | 123 °/s at 0.38 m/s, 157 °/s at 0.49 m/s ([Wojtków 2017](https://doi.org/10.5277/ABB-00998-2017-01)) | ≈94–117 °/s implied by the 79–123 N·m demand | Plausible, slightly slow |
| Torque any real underwater device applies | 10–22 N·m (PEAKED, Wu, DiveMate) | Demand 79–123 N·m; assist ≈16 N·m | Demand is 4–10× any applied assist |

## On land, 0.2 N·m/kg buys a 20–27% quadriceps cut but little metabolic saving

Land knee-exoskeleton studies since 2022 mostly report muscle activity and joint moments, not metabolic cost. They put Wu's underwater numbers in context:

- **At Wu-like torque.** About 0.21 N·m/kg in squats cut the biological knee moment by **21.5%** and vastus medialis EMG by **26.7%** ([arXiv 2610.41981](https://arxiv.org/html/2610.41981)).
- **At higher torque.** 0.38–0.71 N·m/kg on weighted stairs cut peak quadriceps EMG by **26–41%**. Even so, the authors found no significant correlation between each subject's torque and their EMG change, and the gastrocnemius rose 11% at peak ([Boon 2025](https://stacks.cdc.gov/view/cdc/261055/cdc_261055_DS1.pdf)).
- **EMG versus metabolic cost.** A squat study reduced extensor EMG by 39–43% but metabolic cost by only **12.8%**, roughly a threefold gap ([Su lab](https://par.nsf.gov/servlets/purl/10581584)).

Wu's −20.9% quadriceps result sits inside the land band. Underwater, however, calf activity fell (−20.6%) where land knee devices raise it, which is a contrast worth reporting.

Metabolic evidence for knee assistance is still thin:

- A 2022 review of lower-limb exoskeletons gives a **−6.85%** average metabolic change ([J Bionic Eng 2022](https://link.springer.com/article/10.1007/s42235-022-00289-8)).
- A 2026 meta-analysis of sit-to-stand devices finds about **−1.7% (powered) and −3.2% (unpowered)**, with device mass offsetting the assistance ([J Bionic Eng 2026](https://link.springer.com/article/10.1007/s42235-026-01022-5)).

No 2022–2026 meta-analysis pools metabolic cost for knee devices specifically. Our four-study pool (−11.1% against an unpowered device) therefore remains one of the few knee-specific estimates. An underwater subgroup is now possible in principle: Wu −22.7%, PEAKED −29.8% and DiveMate −47.0%. But the metrics, comparators and dispersion statistics differ, and the SEs for PEAKED and DiveMate need the full texts. Pooling them now would be premature.

No human study from 2022–2026 sweeps knee torque magnitude or timing against metabolic cost. Two older or weaker results bracket the question:

- A 2019 squat study saw extensor EMG fall steadily as assistance rose to 50% of biological torque, in n = 3 ([arXiv 1902.07106](https://arxiv.org/pdf/1902.07106)).
- Boon's eight subjects showed no torque–EMG correlation.

Our simulations' near-linear prediction (−7 / −19 / −32% at 80 / 160 / 240 N in MuJoCo) is therefore a genuine contribution, provided it is reported across the water-load uncertainty in the previous section.

Learning-based control has reached the knee on land but not in water:

- **Luo 2024 (hip).** A hip controller trained for about **8 h on one RTX 3090** in a 208-muscle simulation, with thigh IMUs as its only input, cut metabolic cost by **24.3%** in walking, 13.1% in running and 15.4% in stair climbing ([PMC11344585](https://pmc.ncbi.nlm.nih.gov/articles/PMC11344585); [NC State](https://mae.ncsu.edu/?p=46638)).
- **Molinaro 2024 (hip and knee).** A deep network estimated hip and knee moments across 28 activities (R² 0.83) and cut user effort by 5.3–19.7% against zero torque ([Nature abstract](https://ideas.repec.org/a/nat/nature/v635y2024i8038d10.1038_s41586-024-08157-7.html)).
- **Joshi 2026 (knee).** The same recipe applied to a knee: a TCN (temporal convolutional network) trained on simulated muscle-driven squats commands τ = k·τ̂(t−Δt) ([arXiv 2610.41981](https://arxiv.org/html/2610.41981)).

Every underwater controller is hand-built instead:

- Wu's pre-detection trigger. Our simulations fire it at 88.5–89.3% of the kick, with SD ≤ 0.35%.
- DiveMate's phase portrait.
- SIAT and PKU adaptive oscillators.
- SIAT's TCN-LSTM, trained on data from a swimming simulator rather than from the exoskeleton.

Nobody has trained an underwater controller on a physics simulation of the exoskeleton, because no such simulation exists outside our project. Our models can supply knee-moment labels that cannot be measured in water. Land gait-phase estimators reach **2.7–5% RMSE** ([arXiv 2506.15150](https://arxiv.org/html/2506.15150v1)), which gives a benchmark for scoring the underwater trigger.

On comfort, misalignment raises interface pressure peaks by about 20–22% in active devices, and fixed-axis hinges migrate down the leg. No numeric pressure limit was verified ([UniBS pilot](https://iris.unibs.it/retrieve/db28f23a-1a6a-4540-b02c-272fbd95ba74/The_Role_of_Strapping_Forces_on_Human_Exoskeleton_Interaction_Pressure_-_A_Pilot_Study.pdf); [JNER 2022](https://jneuroengrehab.biomedcentral.com/articles/10.1186/s12984-022-00990-z)).

**Table 3. Recent knee-exoskeleton studies with effect sizes, with the underwater devices and our simulations placed last**

| Study | Device and control | Task, n | Peak assist | Effect vs reference |
|---|---|---|---|---|
| [Joshi et al. 2026](https://arxiv.org/html/2610.41981) (preprint) | Bilateral QDD knee, AK80-9; TCN trained on musculoskeletal-RL simulation | Squat, 7 | 15.7 N·m (≈0.21 N·m/kg) | Knee moment −21.5%; VM peak EMG −26.7% vs no exo |
| [Boon et al. 2025](https://doi.org/10.1109/lra.2025.3551543), RA-L | Utah knee exo, 2.6 kg per leg; thigh-angle state machine | Stairs with a 9.1 kg vest, 8 | 0.38–0.71 N·m/kg | Peak EMG RF −41%, VM −26%, VL −29%; gastrocnemius peak +11%; no metabolic data |
| [Yu et al. (Su lab)](https://par.nsf.gov/servlets/purl/10581584) | Portable QDD knee; assists lowering and rising | Squat, 7 | not retrieved | Metabolic −12.8%; extensor EMG −39 to −43% |
| [Huang et al. 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9629792/), T-RO | Lightweight QDD knee; stiffness-based torque | Walking | ≈14 N·m (device) | 8 knee and ankle muscles −8.6 to −15.2% vs unpowered |
| [Scheidl et al. 2026](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2025.1732294/full) | Post-op brace with AK80-9; EMG-driven stiffness | Sit-to-stand, 10 | ≤16 N·m ceiling | Quadriceps activity −11 to −15% vs no exo |
| [ExoKnee 2025](https://www.researchgate.net/publication/398764327_ExoKnee_Pneumatic_Mechatronic_Knee_Exoskeleton_with_EMG_Control_for_Elderly_Walking_Support) (conference) | Pneumatic; EMG control | Walking, 3 | n/a | Net metabolic −13.6 ± 3.2% vs no exo |
| [Molinaro et al. 2024](https://ideas.repec.org/a/nat/nature/v635y2024i8038d10.1038_s41586-024-08157-7.html), Nature | Hip + knee; deep-network joint-moment estimator | 10 activities | n/a | User effort −5.3 to −19.7% vs zero torque |
| [Biosensors 2025](https://doi.org/10.3390/bios16100570) | Knee; terrain recognition switches assistance | Load carriage, several terrains | n/a | Mean sEMG −8.42% |
| Wu 2025, underwater ([Crossref](https://doi.org/10.1109/TRO.2025.3621405)) | Cable knee; phase-triggered fixed profile | Flutter kick, 6 | 0.2 N·m/kg | Peak quadriceps −20.9 ± 7.5%; average gastrocnemius −20.6 ± 5.3%; net air −22.7 ± 10.0% vs no exo |
| DiveMate 2026, underwater hip, for scale ([arXiv](https://arxiv.org/html/2606.11704)) | Gear-motor hip; phase portrait | Flutter kick, 7 | 22 N·m (≈0.26 N·m/kg) | RF RMS −28.2% (p = 0.0504); net gas −47.0% |
| **Our simulations** | Wu replica at identical kinematics | Simulated flutter kick | 0.2 N·m/kg; sweep 80/160/240 N | Extensor offload −19.1% (MuJoCo) to −29.3% (OpenSim strike phase); −7/−19/−32% across the sweep |

## Every open simulation stack stops at the water's edge

The tools have moved since we built our simulations, but none of them reaches into water with an exoskeleton.

**MuJoCo 4.1.0** was released on 1 December 2026, four minor versions past our 3.14 ([changelog](https://mujoco.readthedocs.io/en/latest/changelog.html)). Its changes bear directly on our cable model:

- It adds **multi-turn spools and pull-only cables**, which fit our 99 mm cable wrap.
- It fixes the ellipsoid drag derivative, which could be numerically unstable for slender shapes such as our flat fin.
- Version 4.0 changed how `sidesite` works, which can move tendon paths, so cable moment arms need re-checking after an upgrade.

**Isaac Sim** still needs an RTX 4080 with 16 GB and 32 GB RAM, so it stays ruled out on our laptop ([requirements](https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html)). **Isaac Lab 3.0** can now run without Isaac Sim on the Newton/MuJoCo-Warp solver ([Isaac Lab Newton](https://isaac-sim.github.io/IsaacLab/main/source/experimental-features/newton-physics-integration/index.html)). That is the only route to an Isaac-style workflow, but whether it fits in 8 GB is unverified.

**OpenSim 4.6** entered beta in May 2026 ([announcement](https://lists.simtk.org/archives/list/opensim-announcement@lists.simtk.org/thread/XEJBP3SRHV4LKUR657D6NQZ2VMU53H3F/)). **SCONE with the Hyfydy engine** underpinned two 2026 papers that trained exoskeleton controllers with reinforcement learning ([arXiv 2604.09431](https://arxiv.org/pdf/2604.09431); [arXiv 2610.41981](https://arxiv.org/html/2610.41981)).

The human-device frameworks also stop short of water:

- **MyoAssist 1.0** (August 2026) is the most complete open human-device simulator, with 15 device models and PPO, CMA-ES and reflex controllers. It has **no knee exoskeleton, no fluid support and no quantitative experimental validation** ([bioRxiv](https://www.biorxiv.org/content/10.64898/2026.08.25.746839v1.full)).
- **MyoChallenge 2022–2025** never posed a water or exoskeleton task ([arXiv 2605.15650](https://arxiv.org/html/2605.15650v1)).
- The only prior use of swimming simulation for an underwater exoskeleton is SIAT's 2024 hip controller. It drew training data from a Tokyo Tech swimming fluid simulator, without simulating the device itself ([Front Neurosci 2024](https://doi.org/10.3389/fnins.2024.1472184)).

**Table 4. Simulation tools, with our use in the last column**

| Tool (latest, date) | Muscles | Cables, tendons | Fluid forces | On our laptop (RTX 4060 8 GB, 16 GB RAM) | Our use and next step |
|---|---|---|---|---|---|
| [MuJoCo 4.1.0](https://mujoco.readthedocs.io/en/latest/changelog.html) (1 Dec 2026) | Via MyoSuite models | Spatial tendons; pull-only cables and multi-turn spools new in 4.1 | Inertia-box model (drag, no added mass) or ellipsoid model (added mass, drag, Kutta and Magnus lift); "proper fluid dynamics simulation is out of scope" ([docs](https://mujoco.readthedocs.io/en/latest/computation/fluid.html)) | Yes, CPU | Sim D runs on 3.14 with the ellipsoid model; upgrade and re-check cable paths |
| [MJX / Playground](https://arxiv.org/html/2502.08844v1); [MuJoCo Warp](https://github.com/google-deepmind/mujoco_warp) (beta) | Via MuJoCo models | Wrapping extended in 4.1 | Fluid support not verified | GPU batches; 8 GB fit not verified | Candidate for RL training |
| [Isaac Sim 5/6](https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html) | None native found | not verified | not verified | No: needs RTX 4080 16 GB and 32 GB RAM | Ruled out (unchanged) |
| [Isaac Lab 3.0](https://isaac-sim.github.io/IsaacLab/main/source/experimental-features/newton-physics-integration/index.html) without Isaac Sim | None found | Via the MuJoCo-Warp solver | not verified | Possibly; unverified | Only Isaac-style route |
| [OpenSim 4.5.2 / 4.6 beta](https://lists.simtk.org/archives/list/opensim-announcement@lists.simtk.org/thread/XEJBP3SRHV4LKUR657D6NQZ2VMU53H3F/) + Moco | Hill-type, DeGroote-Fregly | Path actuators with wrapping | None native | Yes, offline | Sim C on 4.5.2 |
| [OpenSim Creator 0.7.2](https://joss.theoj.org/papers/10.21105/joss.08284) (Feb 2026) | Edits OpenSim models | — | — | Yes | Model-editing GUI |
| SCONE + Hyfydy ([arXiv 2604.09431](https://arxiv.org/pdf/2604.09431)) | Yes | Yes | not verified | Yes, CPU | Route used by 2026 knee and ankle controller-training papers |
| [Genesis](https://raw.githubusercontent.com/Genesis-Embodied-AI/genesis-world/main/README.md) (v0.3, 2025) | not verified | not verified | SPH, MPM and "stable fluid" solvers | Windows supported | Only engine with particle fluids; a research project in itself |
| SWUM ([Nakashima 2007](https://doi.org/10.1299/jfst.2.56); [monofin 2010](https://doi.org/10.1299/jbse.5.408)) | Latest version adds muscle power | — | Strip theory with Ca 0.65, Cn 1.08, Ct 0.036; monofin speed within 10% of measured | Availability not verified | Validation benchmark |
| Webots ([Lily paper](https://core.ac.uk/download/211995056.pdf)) | No | not verified | Fluid node with a uniform stream only | Yes | Rejected earlier |
| [PyBullet 3.2.7](https://cloudsmith.com/navigator/pypi/pybullet) | No | Limited | No | Yes | Legacy |
| **Our Sims A and B** (Python, browser) | Lumped Hill quadriceps | Series-spring cable | Quadratic drag 29.3 N·m·s² + added inertia 9.51 kg·m² | Yes | Fast and transparent; needs the load sweep |

The musculoskeletal and data side shows the same pattern. The **Lai-Arnold 2017** model widened the knee-flexion range of the standard Rajagopal model and reproduces EMG better ([PMC5507211](https://pmc.ncbi.nlm.nih.gov/articles/PMC5507211)). It is the natural muscle upgrade for both Sim C and Sim D. **MyoConverter** can port it to MuJoCo; its precursor reported converted models running about 600 times faster than OpenSim ([arXiv 2006.10618](https://arxiv.org/abs/2006.10618)).

Datasets cover land gait well:

- **AddBiomechanics:** 273 subjects and more than 70 hours ([arXiv 2406.18537](https://arxiv.org/abs/2406.18537)).
- **Scherpereel 2023:** 12 subjects, 31 activities, CC BY 4.0 licence ([Sci Data](https://link.springer.com/10.1038/s41597-023-02840-6)).

For divers there is almost nothing:

- **No open flutter-kick IMU or EMG dataset exists.**
- The one swimming dataset found, SwimXYZ, is synthetic video with no IMU or EMG ([arXiv 2310.04360](https://arxiv.org/html/2310.04360v1)).
- No published inverse dynamics gives knee moments for finned scuba kicking.

**Table 5. Musculoskeletal models, datasets and learned models, with our project placed last**

| Resource | What it is | Size or accuracy | Water or fins? | Relevance to us |
|---|---|---|---|---|
| MyoLeg ([arXiv 2605.15650](https://arxiv.org/html/2605.15650v1)) | MuJoCo leg model | 80 muscle-tendon units, 28 DoF | No | Cheapest real-muscle upgrade for Sim D |
| MyoLeg + MyoTorso; MyoFullBody ([arXiv 2603.25544](https://arxiv.org/html/2603.25544v1)); MS-Human-700 ([HF](https://huggingface.co/BAAI/MS-Human-700)) | Full-body MuJoCo models | 290 / 416 / 700 muscles | No | Too heavy for the laptop; future work |
| Rajagopal 2016 ([SimTK](https://simtk.org/home/full_body)); Lai-Arnold 2017 ([PMC5507211](https://pmc.ncbi.nlm.nih.gov/articles/PMC5507211)) | OpenSim gait models | 80 muscle-tendon units, 37 DoF; Lai-Arnold widens knee flexion | No | Sim C takes Rajagopal strengths for 9 muscles; Lai-Arnold is the upgrade |
| MyoConverter ([docs](https://myoconverter.readthedocs.io/en/latest/)) | OpenSim-to-MuJoCo converter | Precursor reported ≈600× speed-up | — | Port Lai-Arnold into Sim D |
| KINESIS ([arXiv 2503.14637](https://arxiv.org/html/2503.14637v2)) | Pretrained imitation policy for muscle models | 80 → 290 muscles; ≈1.9 h of motion capture | No | Starting policy; the MyoChallenge 2025 soccer winner built on it |
| MyoAssist 1.0 ([bioRxiv](https://www.biorxiv.org/content/10.64898/2026.08.25.746839v1.full)) | Human + device simulator | 15 devices; PPO, CMA-ES, reflex controllers | No knee exo, no fluid | Best codebase to fork |
| Luo 2024 pipeline ([PMC11344585](https://pmc.ncbi.nlm.nih.gov/articles/PMC11344585)) | Hip controller trained in simulation | 208 muscle-tendon units; ≈8 h on an RTX 3090 | No | Recipe to copy; only pseudocode released |
| Molinaro TCN estimators ([NSF PAR](https://par.nsf.gov/servlets/purl/10339661); [Dryad](https://datadryad.org/dataset/doi:10.5061/dryad.8kprr4xsv)) | Learned joint-moment estimators | Hip 0.131–0.152 N·m/kg RMSE | No | Train on simulated underwater knee moments |
| GaitDynamics ([Stanford](https://humanperformance.stanford.edu/news/foundation-ai-model-is-transforming-analysis-of-walking-and-running-dynamics)) | Diffusion foundation model, Nat BME 2026 | Trained on AddBiomechanics | Walking and running only | Land validation only |
| AddBiomechanics ([arXiv](https://arxiv.org/abs/2406.18537)); Camargo 2021 ([Mendeley](https://data.mendeley.com/datasets/fcgm3chfff/2)); Scherpereel 2023 ([Sci Data](https://link.springer.com/10.1038/s41597-023-02840-6)) | Land gait datasets | 273 / 22 / 12 subjects | No | Priors for estimators only |
| OpenCap ([PMC10586693](https://pmc.ncbi.nlm.nih.gov/articles/PMC10586693)) | Smartphone motion capture | Marker enhancer error 40.4° on unseen movements ([PMC11275905](https://pmc.ncbi.nlm.nih.gov/articles/PMC11275905)) | No | Likely to fail on fin kicks |
| SwimXYZ ([arXiv](https://arxiv.org/html/2310.04360v1)) | Synthetic swimming video | 2D/3D joint labels | Swimming, no IMU or EMG | Only swimming dataset found |
| **Our project** | Sim C: 9 DeGroote-Fregly muscles; Sim A: lumped Hill quadriceps; Sim D: torque servo; digitised paper curves | — | Yes (modelled) | No model or dataset released yet |

## No one sells an underwater exoskeleton; scooters and hiking exoskeletons set the bar

Consumer knee exoskeletons became real products in 2025–26:

- **Dnsys Z1:** 680 g per unit, from $1,049 ([New Atlas](https://newatlas.com/outdoor-gear/dnsys-z1-powered-knee-exoskeleton/); [Dnsys](https://dnsys.ai/products/dnsys-z1-exoskeleton-every-step-is-a-leap-forward)).
- **Hypershell Halo:** hip and knee with four motors, $2,299, shipping from late November 2026 ([Hypershell](https://hypershell.tech/en-us/blogs/media-center/hypershell-halo-flagship-full-leg-exoskeleton-built-for-all-terrain-mobility)).
- **Skip × Arc'teryx MO/GO:** the best-known US knee product has slipped to a Summer 2027 ship date at $4,999 ([Skip](https://www.skipwithjoy.com/reserve/p/style-01-ej5na-hbs9d)).

At about 9 kg, the PKU device is **three to seven times heavier** than these 1.3–3.2 kg products. DiveMate's 4.86 kg halves that gap. Wu's roughly 16 N·m sits near the 18–22 N·m maximum motor torque of Hypershell's hip devices ([newswire](https://www.newswire.ca/news-releases/world-s-most-intuitive-exoskeleton-hypershell-introduces-the-new-hypershell-x-series-875955635.html)) and below Keeogo's 40 N·m per knee ([FDA K201539](https://fda.innolitics.com/device/K201539)). Consumer efficacy numbers are almost all manufacturer claims, while Wu's are peer-reviewed. That is a methodological strength of the underwater work despite its n of 6.

Market estimates vary widely with scope. Grand View puts the exoskeleton market at **$590M in 2025**, growing 14.5% a year ([Grand View](https://www.grandviewresearch.com/industry-analysis/exoskeleton-market-report)). ABI puts it at $850M, with consumer devices "a very small part" ([ABI](https://www.abiresearch.com/news-resources/chart-data/exoskeleton-market-forecast-size-outlook)). The industry is also consolidating, and some companies are failing: Wandercraft bought Ekso Bionics in October 2026 ([HIT Consultant](https://hitconsultant.net/2026/10/02/wandercraft-acquires-ekso-bionics-robotic-mobility-physical-ai-exoskeleton-continuum/)), and German Bionic filed for insolvency in November 2025 ([deutsche-startups](https://www.deutsche-startups.de/2025/11/18/startupticker-german-bionic-libra-xange-stoertebekker/)).

**Table 6. Commercial land knee and lower-limb exoskeletons, with the research devices and our project placed last**

| Product (company) | Joint, actuation | Mass | Power or torque | Price, status | Evidence |
|---|---|---|---|---|---|
| Dnsys Z1 ([New Atlas](https://newatlas.com/outdoor-gear/dnsys-z1-powered-knee-exoskeleton/)) | Knee; motor at the joint | 0.68 kg per unit (≈1.3–1.4 kg pair) | 450 W per unit; no N·m published | $1,049–1,499; Kickstarter July 2025 | Manufacturer: −35% peak tibial force |
| Hypershell Halo ([Hypershell](https://hypershell.tech/en-us/blogs/media-center/hypershell-halo-flagship-full-leg-exoskeleton-built-for-all-terrain-mobility)) | Hip + knee; 4 motors | 3.2 kg without battery (2.6 kg elsewhere) | 1,490 W peak | $2,299; ships from late Nov 2026 | No independent tests |
| Skip × Arc'teryx MO/GO ([Skip](https://www.skipwithjoy.com/)) | Knee; motors clipped to pants | ≈3.0–3.2 kg | Not published | $4,999; ships Summer 2027 | "+40%" computed from biological torque |
| Hypershell X Ultra S ([newswire](https://www.newswire.ca/news-releases/world-s-most-intuitive-exoskeleton-hypershell-introduces-the-new-hypershell-x-series-875955635.html)), hip benchmark | Hip | ≈1.8–2 kg (earlier generation) | 22 N·m, 1,000 W | $1,999; May 2026 | Company-commissioned SGS test: O₂ up to −39.2% |
| WIRobotics WIM S ([WIRobotics](https://corp.wirobotics.com/en/product/wim)) | Hip | 1.6 kg | ≈48 Wh battery (computed) | ≈$2,094; Ottobock US/Canada deal Nov 2026 | Manufacturer: −20% energy |
| Dephy Sidekick ([Exoskeleton Index](https://exoskeletonindex.com/products/dephy-sidekick/)) | Ankle | 1.4 kg per side | not published | $4,500; CES Jan 2026 | Research ExoBoot data only |
| Roam Ascend ([ascend.health](https://www.ascend.health/)) | Knee; pneumatic | n/a | n/a | $7,000; 2021 | Company knee-osteoarthritis study |
| Keeogo ([FDA K201539](https://fda.innolitics.com/device/K201539)) | Knee, bilateral; 2 motors | <10 kg | 40 N·m per knee | On request; FDA 510(k) 2020 | Clinical |
| Cyberdyne HAL Single Joint ([Exoskeleton Report](https://exoskeletonreport.com/product/hal-single-joint/)) | Knee or elbow; bioelectric control | ≈1.5 kg | n/a | Rental (Japan) | Case series |
| Ottobock C-Brace ([Ottobock](https://ottobock.com/en-us/product/17KO1000=0_B)) | Knee; microprocessor-controlled hydraulics | 1.39 kg joint unit per side | n/a | ≈$75k self-pay ([New Mobility](https://newmobility.com/ottobock-c-brace/)) | Payer coverage mixed |
| Wandercraft Eve, ReWalk 7, Indego ([New Atlas](https://newatlas.com/robotics/wandercraft-eve-exoskeleton-self-balancing/)) | Hip + knee | n/a | n/a | Medicare K1007 ≈$91–95k ([Exoskeleton Report](https://exoskeletonreport.com/2024/04/medicare-sets-reimbursement-rates-for-personal-exoskeletons-a-milestone-for-accessibility/)); Eve FDA-cleared Aug 2026 | Clinical |
| Wu 2025 (research) | Knee; cable | ≈9 kg | 0.2 N·m/kg (≈16 N·m); 312 W motor | Prototype | Peer-reviewed, n = 6 |
| DiveMate (research) | Hip; gear motor | 4.86 kg | 22 N·m | Prototype | Peer-reviewed, n = 7 |
| **Our project** | Virtual Wu replica | — | Simulated motor torque 11.4–12.0 N·m in the assist phase (8 N·m rated); hits the 16 N·m limit on the return stroke | — | Simulation only |

The diving side has no exoskeleton product at all. What it sells is propulsion. Every product figure below is a manufacturer or retailer claim.

- **Handheld scooters** claim 8–25 kgf of thrust and 1.3–2.3 m/s, weigh 2.5–8.7 kg and carry 97–385 Wh.
- **Wearable thrusters** appeared through crowdfunding in 2023–24: Seakool D2 on the thighs and Jetdive Pro at the hips ([New Atlas Seakool](https://newatlas.com/outdoors/highgreat-seakool-d2-swimming-thrusters); [New Atlas Jetdive](https://newatlas.com/outdoors/ztdive-jetdive-pro-electric-thrusters-divers)).
- **CudaJet** is a £22,500 backpack jet that began as a student project ([New Atlas](https://newatlas.com/marine/cudajet-underwater-jetpack-2025/); [Core77](https://www.core77.com/posts/137933/A-Wearable-Underwater-Jet-Pack)).

A scooter replaces finning. An exoskeleton keeps the diver finning and makes each kick cheaper. No published study measures how much air a scooter saves, so the two cannot yet be compared head to head.

The market sizes are modest:

- Core scuba equipment: **$0.81–1.43B** in 2025 ([Barchart/Mordor](https://www.barchart.com/story/news/35968058/scuba-diving-equipment-market-forecast-to-reach-usd-1-17-billion-by-2030-driven-by-growing-coastal-tourism-and-advanced-dive-technology); [MarketResearch.com](https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Scuba-Diving-Equipment-Research-41789732)).
- Diver propulsion vehicles: a single source puts them at **$1.01B, growing 12.65% a year** ([360iResearch](https://www.360iresearch.com/library/intelligence/diving-underwater-propulsion-vehicle)).
- US divers: about 2.7 million dived in 2022. Casual participation rose 12.1% while core-diver participation fell 5.1% ([Divernet](https://divernet.com/scuba-news/scuba-recovers-but-core-divers-decline/)).

That trend favours light, travel-friendly gear. Under FAA rules, lithium batteries up to 100 Wh fly freely, while 101–160 Wh packs need airline approval, with at most two spares ([FAA](https://www.faa.gov/hazmat/packsafe/airline-passengers-and-batteries)). Wu's 124.8 Wh packs fall in the approval tier; DiveMate's 72 Wh pack (24 V × 3 Ah, computed) does not. Our MuJoCo model's electrical draw of 0.24 Wh/min per side (about 14 W) implies that a 100 Wh pack would run for about seven hours (our arithmetic). The airline limit is therefore a packaging choice, not an energy constraint.

What the air saving means for a diver depends on how "net" is defined:

- **Typical rates.** DAN gives 20 L/min for light-to-moderate work at the surface ([DAN](https://dan.org/?p=249)), and the US Navy gives 20 L/min for swimming at 0.5 kn ([Navy manual](https://navydiving.tpub.com/NavyDiving/css/Dive_Man_ChangeA_85.htm)).
- **If the full rate falls 22.7%.** A 12 L, 200 bar cylinder with a 50 bar reserve lasts **+29% longer** (45 → 58 min at 10 m).
- **If only the above-rest part falls.** The gross rate falls only about 13.6%, worth about 7 minutes at 10 m.

These are the market note's calculations from DAN rates. Wu's definition of net was not checked against the full text.

**Table 7. Underwater and diving-assist products, with the research devices and our project placed last**

| Product | Type | Thrust | Speed | Battery, runtime | Mass | Depth | Price |
|---|---|---|---|---|---|---|---|
| Lefeet S1 Pro ([B&H](https://www.bhphotovideo.com/c/product/1820585-REG/lefeet_s1_pro_underwater_scooter.html)) | Handheld scooter | 8 kgf (≈78 N) | 1.8 m/s (2.3 paired) | 97.68 Wh, 35–70 min | 2.5 kg | 40 m | n/a |
| Sublue MixPro / Navbow+ / Vapor Pro ([Sublue](https://store.sublue.com/pages/compare-learn)) | Handheld scooter | 110 / 137 / 249 N | 6.5 / 7.2 / 12 km/h | 122 / 158 / 384.8 Wh, ≈60 min | 3.55 / 4.5 / 8.7 kg | 40 m | $599–4,848 |
| Geneinno S2 ([Robb Report](https://robbreport.com.au/gear/this-laptop-sized-sea-scooter-will-help-you-dive-30-metres-under-the-sea/)) | Handheld scooter | n/a | n/a | 97.68 Wh, 45 min | 2.7 kg | 30 m | n/a |
| HighGreat Seakool D2 ([New Atlas](https://newatlas.com/outdoors/highgreat-seakool-d2-swimming-thrusters)) | Wearable: waist belt + thigh thrusters | 13 kg per thruster | 7.2 km/h | 33 min (top speed) to 2 h | 6 kg | 20 m | $998 pledge / $1,689 retail |
| ZTDive Jetdive Pro ([New Atlas](https://newatlas.com/outdoors/ztdive-jetdive-pro-electric-thrusters-divers)) | Wearable: thrusters at the hips | ≈8 kgf each (reported with a unit error) | 2.5 m/s | 99.36 Wh per pack, ≈1 h | 6.5 kg | 30 m | $759 pledge / $1,199 retail |
| CudaJet ([New Atlas](https://newatlas.com/marine/cudajet-underwater-jetpack-2025/)) | Backpack jet | 40 kg (≈390 N) | ≈3 m/s | Up to 90 min | 13.5 kg | 3 m factory, settable to 40 m | £22,500 |
| Seabob F5 SR ([spec sheet](https://jswpowersports.com.au/media/specsheets/SEABOB_Technical_Data.pdf)) | Ride-on sled | 745 N | 20 km/h submerged | 1.8 kWh, ≈60 min | 34 kg | 40 m | ≈$17,780 |
| Suex Goldfinder XK ([Paragon](https://www.paragondivestore.com/products/suex-goldfinder-xk-dpv)); Bonex Infinity RS ([Bonex](https://www.bonex-systeme.de/static/infinity_rs_e.php)) | Technical scooters | 375 / 340 N | 90 m/min (Bonex) | Bonex 360 min at full speed | ≈40 kg (Bonex) | 150–200 m | $13,730 (Suex) |
| US Navy DSEND ([Stars and Stripes](https://www.stripes.com/branches/navy/2026-07-09/navy-deep-diving-suit-decompression-22221288.html)) | One-atmosphere suit prototype | — | — | — | — | First open-water evaluation June 2026 | No muscle assist |
| Wu 2025 knee (research) | Knee exoskeleton | 0.2 N·m/kg joint torque | Tested at 0.457 m/s | 124.8 Wh (airline-approval tier) | ≈9 kg | 50 m rating | Prototype |
| DiveMate (research) | Hip exoskeleton | 22 N·m joint torque | Speed unchanged | 72 Wh (computed), ≈1 h | 4.86 kg | Seals held at 30 m | Prototype |
| **Our project** | Simulated knee exoskeleton | 160 N cable force at a 99 mm moment arm | 0.457 m/s stream | Simulated 0.24 Wh/min per side (≈8.8 h on 124.8 Wh) | — | — | — |

## Patents fence the architecture, leaving openness unclaimed

The open-source exoskeleton ecosystem is mature on land and absent underwater.

- **OpenExo** is the most complete open stack ([GitHub](https://github.com/naubiomech/OpenExo); [site](https://theopenexo.nau.edu/)). Its hardware is CERN-OHL-P v2 and its software LGPL v3. Parts cost about **$1–2k per actuated joint**, and it supports Bowden-cable ankle and elbow joints. Its knee module is still "coming soon", and its site disclaims personal, medical and commercial use.
- **Open Source Leg** is a $10.5–23k prosthesis platform ([OSL](https://opensourceleg.org/hardware)).
- **Open motor controllers** are well maintained: SimpleFOC (MIT licence, runs on STM32) and moteus (Apache-2.0) ([SimpleFOC](https://github.com/simplefoc/Arduino-FOC); [moteus](https://github.com/mjbots/moteus)).
- **Open simulation libraries** MyoSuite and opensim-core are both Apache-2.0 and actively maintained ([MyoSuite](https://github.com/MyoHub/myosuite); [opensim-core](https://github.com/opensim-org/opensim-core)).

No open project targets underwater use. Hackathon and maker projects split into land knee braces with no measured results and wrist or back thrusters. **No maker or hackathon project assists the diver's own kick.** No competition covers underwater human augmentation either. Cybathlon is on a "strategic pause" ([Cybathlon](https://cybathlon.com/en)), and MATE ROV is for remotely operated robots ([MATE](https://materovcompetition.org/world-championship)). MyoChallenge handled a prosthesis in 2024 but never water ([NeurIPS 2025 D&B](https://papers.neurips.cc/paper_files/paper/2025/hash/5a8f69523f9511a5706568c552de0ebb-Abstract-Datasets_and_Benchmarks_Track.html)).

**Table 8. Open-source projects, hackathon and student projects, and competitions, with our project placed last**

| Project | Kind | What it offers | Licence or status | Underwater? | Relevance |
|---|---|---|---|---|---|
| OpenExo, NAU ([GitHub](https://github.com/naubiomech/OpenExo)) | Open exoskeleton stack | Teensy firmware, PCBs, Python GUI; Bowden-cable joints | CERN-OHL-P v2 / LGPL v3; 402 stars, active | No | Fastest hardware path: add a knee module and a sealed capsule |
| Open Source Leg ([OSL](https://opensourceleg.org/hardware)) | Prosthesis platform + SDK | Knee/ankle hardware; Python SDK | LGPL-2.1; $10.5–23k | No | Model of an open, citable platform |
| ExoKit ([Saarland](https://hci.cs.uni-saarland.de/projects/exokit/)) | Beginner-friendly kit, CHI 2025 | Arduino + Dynamixel servos, load cells | Not stated | No | Teaching |
| SimpleFOC, ODrive, VESC, moteus ([SimpleFOC](https://github.com/simplefoc/Arduino-FOC); [ODrive](https://github.com/odriverobotics/ODrive); [VESC](https://github.com/vedderb/bldc)) | Motor controllers | Field-oriented control firmware | MIT / MIT / unreported / Apache-2.0 | No | SimpleFOC targets STM32 like Wu's board |
| Myo-Assist Knee Brace ([Hackster](https://hackster.io/s4muela/myo-assist-knee-brace-124919)) | Maker project | 3D-printed powered knee brace | GPL3+ (snippet) | No | No measured results |
| GaitGuard, YHack 2026 ([Cornell](https://www.cs.cornell.edu/news-stories/student-teams-physical-therapy-tool-wins-third-place-yhack)) | Hackathon | Rehab digital twin with haptics, built in 24 h; no motors | 3rd overall | No | Interest only |
| Open Exosuit, Hackaday Prize 2020 ([Hackaday](https://hackaday.com/2020/08/18/open-exosuit-project-helps-physically-challenged-put-one-foot-in-front-of-another)) | Maker | Lower-limb exosuit controlled from a walker | not stated | No | No results |
| WashU diver propulsion wearable 2019 ([WashU](https://repository.library.washu.edu/mems411/132)) | Student design | Hands-free propulsion for recreational divers | Course project | Yes (thruster) | Propulsion, not assistance |
| MyoChallenge 2022–2025 ([arXiv 2605.15650](https://arxiv.org/html/2605.15650v1)) | NeurIPS simulation competition | Hands, chase-tag locomotion, prosthesis (2024), sports (2025; 69 teams) | Active | No | An aquatic or kick-assist task would be new |
| Cybathlon 2024 ([Exoskeleton Report](https://exoskeletonreport.com/2024/10/pushing-the-limits-of-mobility-highlights-from-the-cybathlon-2024-exoskeleton-race/)) | Exoskeleton race | KAIST WalkON Suit F1 won | Paused | No | Context only |
| WearRAcon Innovation Challenge ([Exoskeleton Report](https://exoskeletonreport.com/?p=12389)) | Design challenge | Seven editions, 2016–2022 | Ended | No | Context only |
| MATE ROV ([MATE](https://materovcompetition.org/world-championship)) | Underwater robot competition | Sealing and buoyancy practice; 2027 World Championship in Federal Way, WA | Active | Yes (robots) | No human-in-the-loop category |
| **Our project** | Four simulations | Python twin, browser lab, OpenSim + Moco, MuJoCo hardware model | Not yet public; the lab page is a sign-in artifact | Yes (modelled) | Would be the first open diving-exoskeleton simulation if released |

The patent landscape closes off any claim to a new architecture. Holders and claims:

- **SIAT's CN117382853B** was granted on 17 February 2026, with a PCT family. It claims waterproof motors at the waist turning wire spools, with **front and rear ropes running through tension sensors to a knee pad**, and a switch between assisted and free modes ([Google Patents](https://patents.google.com/patent/CN117382853B/en)). This is the closest system-level prior art to Wu's device.
- **PKU's own CN115674162B** covers the one-way clutch and pre-tensioned scroll-spring wire drive ([Google Patents](https://patents.google.com/patent/CN115674162A/en)). That is the clutch-spring pulley our MuJoCo model reproduces part by part.
- **USTC's 2021 patents** CN113104181B and CN112936232B cover diving ankle and hip exoskeletons with waterproof motors, two-way pulleys and waterproof IMUs ([ankle](https://patents.google.com/patent/CN113104181B/en); [hip](https://patents.google.com/patent/CN112936232B/en)).

No patent found claims a 99 mm continuum moment arm or a 0.5 MPa capsule, and simulation methods were not searched. The sweep was not exhaustive. A research publication is unlikely to be blocked, while commercialisation would need a formal freedom-to-operate review. This is a landscape observation, not legal advice.

**Table 9. Patents relevant to diving and cable-driven knee exoskeletons, with overlap with our project**

| Patent | Holder, status | Core claim | Overlap with our project |
|---|---|---|---|
| [CN117382853B](https://patents.google.com/patent/CN117382853B/en) (+ WO2025091628A1) | SIAT; granted 2026-02-17; expires 2043 | Waterproof motors and spools at the waist; front and rear ropes through tension sensors and guide tubes to a knee pad; assisted/free switching | Same function as our modelled cable path, load cell and free mode; closest prior art to Wu |
| [CN115674162B](https://patents.google.com/patent/CN115674162A/en) (likely WO2024092608A1) | PKU; granted 2024-05-31; expires 2042 | One-way clutch + pre-tensioned scroll spring; motor can pull, damp or leave the rope slack | The clutch-spring pulley in Sim D |
| [CN122851547A](https://patents.google.com/patent/CN122851547A/en) | PKU; pending (filed 2026-07-20) | Axial toothed clutch driven by a lead screw | Next-generation actuator; not modelled |
| [CN110742777A](https://patents.google.com/patent/CN110742777A/en) / CN110742776B | PKU; 777A rejected 2021, 776B granted 2021 | Chain-link continuum bent by a Bowden wire; knee wearable | Our continuum structure (OpenSim wrap cylinder; MuJoCo 20 modules) |
| [CN114848252B](https://patents.google.com/patent/CN114848252B/en) | PKU; active to 2042 | Waist belt whose wire loops suspend the thigh straps | The Dynamic Waist Strap in Sim D |
| [CN122808931A](https://patents.google.com/patent/CN122808931A/en) | SIAT; pending | Hip kick-assist suit whose control and battery units serve as ballast | Hip direction; buoyancy idea for a redesign |
| CN122310074A; [CN120304816A](https://patents.google.com/patent/CN120304816A/en) | SIAT | IMU + inverted-Transformer recognition of motion mode and phase; chained IMU and tension sensors | Alternatives to our pre-detection trigger |
| [CN113104181B](https://patents.google.com/patent/CN113104181B/en); [CN112936232B](https://patents.google.com/patent/CN112936232B/en) | USTC; active to 2041 | Diving ankle and hip exoskeletons with waterproof motors, two-way pulleys, front and rear lines, waterproof IMUs and a fin-force sensor | 2021 prior art for waterproof motor + cable + IMU underwater |
| [CN114797062A](https://patents.google.com/patent/CN114797062A/en); [CN107336818A](https://patents.google.com/patent/CN107336818A/en); [CN108216527A](https://patents.google.com/patent/CN108216527A/en) | USTC rejected; Hunan withdrawn; Youwoss withdrawn | Swimming-teaching exo; frame + propellers; propellers + fin that recharges the battery while kicking | Weak or lapsed |
| [US12090069B2](https://patents.google.com/patent/US12090069) | Dephy; granted 2024-09-17 | Water-resistant exoskeleton boot: sealed housing, shaft seal, encoder inside | Relevant to our capsule and encoder placement |
| [US9351900B2](https://patents.google.com/patent/US9351900B2/en) family | Harvard; US expiry ≈2033 | Soft exosuit with Bowden-cable actuation | Land background for cable exosuits |
| None found | — | 99 mm continuum moment arm; 0.5 MPa capsule; simulation methods (not searched) | Our design loads and simulations are unencumbered |

## ADC rate and phase current matter; chip grade and cold-water drift come next

This section combines the datasheet review with our four closed-loop experiments, E1–E4. Each experiment runs a model of a real chip inside the MuJoCo simulation, with the paper's controller in the loop. Methods, tables and figures are in [`../experiments/REPORT_experiments.md`](../experiments/REPORT_experiments.md); all values are model predictions.

The power stage does not decide performance at this duty cycle, but it must be sized for the right current. Comparing 100 V parts:

- **What is similar.** GaN and Si FETs have similar on-resistance (1.4–5.3 mΩ), and both rise about 1.5–1.7 times at 125 °C.
- **Where GaN is better.** Gate charge is 5–10 times lower, and reverse-recovery charge is zero against 56–548 nC for Si.
- **Where GaN costs more.** Reverse conduction drops 1.5–2.2 V against about 0.8 V for a Si body diode, and the gate has a +6 V absolute maximum ([EPC2218](https://epc-co.com/epc/Portals/0/epc/documents/datasheets/EPC2218_datasheet.pdf); [BSC035N10NS5](https://www.infineon.com/assets/row/public/documents/24/49/infineon-bsc035n10ns5-datasheet-en.pdf)).

The "0.3 A average, 10 A peak" operating point that the notes and hardware plan use is current on the 48 V bus: 0.3 A × 48 V ≈ 14 W, Sim D's average draw. Experiment E1 logged the motor's torque and speed in closed loop and found that the *phase* current peaks at **30 A**.
- **Where the peak occurs:** on the return stroke, at the 16 N·m motor limit. The assist itself draws 13–19 A for about 0.5 s per kick, and the mission RMS is 4.6 A.
- **Why it exceeds the battery current:** at low speed the inverter steps voltage down and current up.

At that load the inverter still loses little:
- **GaN:** EPC2218 0.37–0.54 W at 20–40 kHz.
- **Si:** BSC035N10NS5 and CSD19531Q5A 1.1–2.6 W at 20–40 kHz.
- **Ratio:** about 3–5× at the same frequency. In silicon the reverse-recovery and output-capacitance charges dominate.

Higher switching frequency also removes about 1 W of motor ripple loss. The best GaN point (40 kHz, 17.7 W from the battery) therefore beats the best Si point (20 kHz, 19.0 W) by about 7%, or half an hour on a 124.8 Wh pack.

Vendor reference designs show that frequency barely matters for GaN boards:

- **TI TIDA-010936:** a calculated **99.3% efficiency at 48 V**, and board losses that barely rise from 40 to 80 kHz ([TIDA-010936](https://www.ti.com/lit/pdf/tiduf68)).
- **EPC system test:** moving from 20 kHz with 500 ns dead time to 100 kHz with 14 ns raised combined motor-and-inverter efficiency from **65.3% to 71.8%**. Cutting dead time from 500 to 21 ns removed the sixth-harmonic torque ripple ([EPC webinar](https://epc-co.com/epc/Portals/0/epc/documents/presentations/Motor%20Drive%20Webinar%2008172022.pdf)).

No exoskeleton paper uses a GaN inverter. The closest robotics work is LunaDrive, a GaN motor driver accepted at IROS 2026 ([arXiv 2609.21818](https://arxiv.org/abs/2609.21818)). The bench tests should therefore measure torque ripple, DC-link capacitor volume and temperature rise inside the capsule, not only efficiency.

On the water side, free convection removes 50–1000 W/m²K and forced convection 100–20,000 W/m²K ([Incropera via MTU](https://pages.mtu.edu/~fmorriso/cm3120/typical_values_heat_transfer_coefficient.pdf)). E1's thermal model, with assumed board-to-wall resistances, gives:
- **In water:** the capsule stays within 1 °C of the water. Up to 100 kHz, junctions run at most 4 °C (GaN) or 16 °C (Si) above it.
- **On a bench in still air:** the capsule settles at 56–66 °C.

The bench, not the dive, is therefore the thermal worst case for the electronics and the battery that shares the capsule.

**Table 10. Motor-drive semiconductors, MCU and cells, with Wu 2025 and our plan in the last column**

| Part | Type | Key datasheet figures | Fit for 13S (54.6 V full); 0.3 A average battery current, 30 A peak phase current (E1) | Wu 2025 / our plan |
|---|---|---|---|---|
| [EPC2218](https://epc-co.com/epc/Portals/0/epc/documents/datasheets/EPC2218_datasheet.pdf) | 100 V GaN | 2.4 mΩ typ; Qg 10.5 nC; Qrr 0; ≈2.2 V reverse conduction at 25 A | 1.8× voltage margin | E1 GaN candidate |
| [EPC2302](https://epc-co.com/epc/Portals/0/epc/documents/datasheets/EPC2302_datasheet.pdf) | 100 V GaN, 3×5 mm QFN | 1.4 mΩ; Qg 23 nC; dead time "less than 10 ns" | Exposed top suits cooling through the capsule wall | E1 GaN candidate |
| [EPC2619](https://epc-co.com/epc/Portals/0/epc/documents/datasheets/EPC2619_datasheet.pdf) | 100 V GaN | 3.3 mΩ; Qg 8.5 nC; 30 ns recommended dead time; lists motor drive and robots | Fits | Option |
| [Infineon IGC033S10S1](https://www.infineon.com/assets/row/public/documents/24/49/infineon-igc033s10s1-datasheet-en.pdf) | 100 V CoolGaN | 2.4 mΩ; Qgd 2.6 nC; lists 48 V servo drives | Fits | Option |
| [TI LMG2100R044](https://www.ti.com/lit/ds/symlink/lmg2100r044.pdf) | GaN half-bridge with integrated driver | 4.4 mΩ; 90 V continuous; 35 A; 8 ns dead-time example | Only 1.65× margin at 54.6 V; its 35 A barely covers E1's 30 A phase peak | Simplest GaN layout |
| [Infineon BSC035N10NS5](https://www.infineon.com/assets/row/public/documents/24/49/infineon-bsc035n10ns5-datasheet-en.pdf) / [ISC030N10NM6](https://www.infineon.com/assets/row/public/documents/24/49/infineon-isc030n10nm6-datasheet-en.pdf) | 100 V Si (OptiMOS 5 / 6) | 2.9 / 2.6 mΩ at 10 V; Qg 70 / 55 nC; Qrr 122 / 56 nC | Ample; losses well under 2 W | E1 Si baseline |
| [TI CSD19531Q5A](https://www.ti.com/lit/ds/symlink/csd19531q5a.pdf) | 100 V Si | 5.3 mΩ; Qg 37 nC; Qrr 226 nC | Ample | E1 Si alternative |
| [TI LMG1210](https://www.ti.com/lit/ds/symlink/lmg1210.pdf) / [DRV8353](https://www.ti.com/lit/ds/symlink/drv8353.pdf) | Gate drivers | Dead time 0–20 ns (set by resistor) / 50–400 ns (100 ns fixed in the hardware variant) | Sets the dead-time sweep range | E1 sweep axis |
| [STM32H743](https://www.st.com/resource/en/datasheet/stm32h743zi.pdf) | MCU | 480 MHz Cortex-M7; double-precision FPU; three 16-bit ADCs | 2.4 million cycles per 5 ms loop | Wu's controller; Sims A and D run it at 200 Hz |
| [Molicel P28A](https://www.18650batterystore.com/products/molicel-p28a) | 18650 cell | 2800 mAh; 35 A; 20 mΩ DC internal resistance | 13S1P sags ≈2.6 V at 10 A | Wu's 2.6 Ah cell is unidentified |

On the sensing side, the problem is the load cell, not the converter:

- **The HX711 is too slow.** It offers only 10 or 80 samples/s and takes 50 ms to settle at 80 SPS, so the plan's "HX711-class, ≥200 samples/s" target is impossible ([HX711](https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf)). In closed loop (E2) the lag is what fails, not the noise:
  - **At 10 SPS:** each reading averages about 400 ms of force, so the force iteration (Eq. 4) keeps winding until the true peak reaches **259 N**. The target is 160 N and the design load 250 N, yet the *measured* force looks on target.
  - **At 80 SPS:** a 2% overshoot.
  - **At 320 SPS or faster:** identical to an ideal sensor.
- **Faster converters are available.** The NAU7802 reaches 320 SPS. The ADS1220 reaches 2 kSPS with single-cycle settling, at about 0.03 N of force noise at 1 kSPS ([ADS1220](https://www.ti.com/lit/ds/symlink/ads1220.pdf)).
- **The load cell sets the error.** Every one of these converters is far below the Futek LSB210's own **0.2% nonlinearity and hysteresis (≈0.9 N each)**.
- **Cold water makes it worse.** The cell's zero drift is 0.04% of rated output per °C, which predicts about **3 N of zero shift** going from the 27 °C pool to 10 °C open water. That is an extrapolation, because the cell is compensated only from 15 to 72 °C. The cell is also rated for "up to 50 ft in fresh water for less than one week" ([LSB210](https://www.labima.unifi.it/upload/sub/Strumentazione/Manuali/MiniCellaFutek-lsb210.pdf)), not for a 50 m device used in the sea.

The IMUs and encoders are adequate:

- **IMU noise.** Gyro noise is negligible. The sensor-fusion roll error dominates: 0.2–0.5° RMS for Xsens units ([MTi-630](https://www.xsens.com/hubfs/MTi%20product%20leaflet_07022025_MTi-630.pdf)) and about 2.5° in motion for the BNO08x ([BNO08X](https://www.ceva-ip.com/wp-content/uploads/BNO080_085-Datasheet.pdf)).
- **IMU choice.** Our Python twin showed that the paper's 1° slope trigger tolerates noise of σ = 1°. Xsens-class units therefore fit. BNO08x-class fused outputs, with 2.5° of error in motion, do not.
- **What E3 adds.**
  - **Chip grade doesn't matter.** Five raw IMUs (Xsens MTi-3 down to a hobby MPU-6050), fused by our own complementary filter, all gave the same knee-angle error: 1.09° at a 0.5 s time constant and 0.41° at 2 s.
  - **The error comes from the leg's own acceleration,** not from sensor noise. None of the five missed or doubled a trigger.
  - **Mounting is the risk.** A 5° soft-tissue or strap error spreads the trigger ten-fold and cuts the delivered assist by about 10%. Rigid cuff mounting matters more than the chip.
- **Encoders.** A 14-bit AS5047P on the motor resolves 0.0037° at the 6:1 output. Its ±0.8–1.2° error from non-linearity becomes ±0.13–0.2° at the output ([AS5047P](https://www.infineon.com/row/public/documents/24/49/infineon-as5047p-datasheet-en.pdf)). At the ≈7.6 N/deg cable stiffness our MuJoCo model found, that is ±1–1.5 N of force (our arithmetic), the same order as the load cell's own error. In closed loop (E4), resolution affects only motor-loop chatter:
  - **14 bits:** adds none.
  - **12 bits:** adds 0.15 N·m RMS.
  - **8 bits:** adds 1.67 N·m and 13% more energy.

  Force tracking is unchanged down to 8 bits.

**Table 11. Sensing chain: load cell, bridge ADCs, IMUs and encoders, with Wu 2025 and our project in the last column**

| Part | Function | Key figures | Implication | Wu 2025 / our project |
|---|---|---|---|---|
| [Futek LSB210, 100 lb](https://www.labima.unifi.it/upload/sub/Strumentazione/Manuali/MiniCellaFutek-lsb210.pdf) | In-line load cell | 445 N; 2 mV/V; nonlinearity and hysteresis 0.2% of rated output; zero drift 0.04%/°C; compensated 15–72 °C; IP68 to 50 ft in fresh water for under a week | ≈3 N zero shift from 27 to 10 °C; re-zero at depth | Wu's sensor; our sims need ≥250 N, which 445 N covers |
| [HX711](https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf) | Bridge ADC | 10 or 80 SPS; 50 ms settling at 80 SPS | Cannot meet ≥200 SPS | Plan baseline; replace |
| [NAU7802](https://cdn.sparkfun.com/assets/e/c/8/7/6/NAU7802_Data_Sheet_V1.7.pdf) | Bridge ADC | Up to 320 SPS | ≈3 ms latency | Minimum viable |
| [ADS1220](https://www.ti.com/lit/ds/symlink/ads1220.pdf) | Bridge ADC | 2 kSPS; 0.70 µVrms at 1 kSPS (≈0.03 N); single-cycle settling | ≤1 ms latency | Recommended |
| [ADS1261](https://www.ti.com/lit/ds/symlink/ads1261.pdf) | Bridge ADC | 40 kSPS; 0.13 µVrms at 1.2 kSPS (≈0.006 N) | ≤1 ms latency | Recommended |
| [ADS131M04](https://www.ti.com/lit/ds/symlink/ads131m04.pdf) | 4-channel simultaneous ADC | 64 kSPS; 1.2 µVrms at 4 kSPS | Both legs on one chip | Option |
| [Xsens MTi-3](https://www.xsens.com/hubfs/MTi%20product%20leaflet_07022025_MTi-3.pdf) | IMU with orientation output | 0.003 °/s/√Hz; roll/pitch 0.5° RMS | Within the noise our trigger tolerates | DiveMate's IMU; Wu's Xsens model is unconfirmed; Sim D simulates 0.3° noise |
| [Xsens MTi-630](https://www.xsens.com/hubfs/MTi%20product%20leaflet_07022025_MTi-630.pdf) | IMU with orientation output | Roll/pitch 0.2° RMS; IP51 | Needs its own housing | Option |
| [CEVA BNO085/086](https://www.ceva-ip.com/wp-content/uploads/BNO080_085-Datasheet.pdf) | IMU with fusion | Game rotation vector 2.5° error in motion | Beyond the tested tolerance; magnetometer modes unusable near the motor | Marginal |
| [TDK ICM-42688-P](https://invensense.tdk.com/products/motion-tracking/6-axis/icm-42688-p/), [ST LSM6DSV16X](https://www.st.com/resource/en/datasheet/lsm6dsv16x.pdf), [ST ISM330DHCX](https://www.st.com/resource/en/datasheet/ism330dhcx.pdf), [Bosch BMI270](https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bmi270-ds000.pdf) | Raw IMUs | 2.8–8 mdps/√Hz gyro noise | The quality of our own fusion filter decides accuracy | E3 sweep |
| [ams AS5047P](https://www.infineon.com/row/public/documents/24/49/infineon-as5047p-datasheet-en.pdf) | 14-bit magnetic encoder | Error from non-linearity ±0.8–1.2°; noise 0.068° rms; SPI delay 90–110 µs | ±0.13–0.2° at the output ≈ ±1–1.5 N of cable force | E4 baseline |
| [AS5600](https://www.infineon.com/assets/row/public/documents/24/49/infineon-as5600-datasheet-en.pdf); [MPS MA730](https://www.epsglobal.com/products/semiconductors/motor-drivers/position-sensors/ma730-14-bit,-digital,-contactless-angle-sensor-wi) | 12-bit / 14-bit encoders | 0.088° per step; MA730 rated to 60,000 rpm | E4 sweep endpoints | E4 sweep |

Two-IMU knee angles differ from optical motion capture by 4.4–6.0° RMS in walking ([PMC12633563](https://pmc.ncbi.nlm.nih.gov/articles/PMC12633563/)). That offset affects the 45–75° trigger window, not the slope condition. No underwater validation of IMU knee angles exists.

## Twelve conflicts in the notes, and how to resolve them

Several notes disagree with each other or with the project files. Three affect what the paper can claim: the hydrodynamic load, PEAKED's venue and DiveMate's setting. The rest are citation and specification fixes to make before submission.

**Table 12. Conflicts found across the research notes and project files**

| # | Issue | What the sources say | Resolution |
|---|---|---|---|
| 1 | Wu 2025 page numbers | The project files and two market notes cite 41:6364–6381; Crossref gives 6364–6383 ([Crossref](https://doi.org/10.1109/TRO.2025.3621405)) | Use 6364–6383 after checking IEEE Xplore; fix the review and summary |
| 2 | Wu 2025 first author | One note calls the full name unconfirmed; Crossref lists Xianda Wu | Use Xianda Wu. He is not SIAT's Wu Xinyu |
| 3 | PEAKED's venue | One note presents PEAKED as a Science Robotics paper of 21 Oct 2026. Two others put the results in IEEE T-RO 41:2127–2143 (2025), with the Science Robotics item a Focus (perspective) ([T-RO](https://doi.org/10.1109/TRO.2025.3543264); [Sci. Robot.](https://doi.org/10.1126/scirobotics.aed7305)) | Cite T-RO 2025 for the results and the Focus as a perspective. PEAKED appeared before Wu 2025 in the same volume |
| 4 | PEAKED metric, n and "40%" | T-RO says "air consumption rate"; 2026 press says "respiratory minute volume", with identical numbers. n = 9 comes only from ScienceNet ([ScienceNet](https://news.sciencenet.cn/htmlnews/2025/3/539747.shtm)), while the release gives no n. SCMP and Interesting Engineering report "almost 40% less oxygen" ([SCMP](https://www.scmp.com/news/china/science/article/3350425/chinese-robo-diving-suit-could-help-users-consume-almost-40-less-oxygen)), which is not in the primary record, though ScienceNet reports >40% for most people at 0.7 Hz | Treat as one dataset. Quote −29.77% air consumption rate, n = 9 pending the full text. Do not quote 40% |
| 5 | DiveMate's setting and joint | One note attributes −47.0% to "open water down to 30 m". The swimming note shows it came from 7 divers in a pool, with open water a 2-diver feasibility test. The earlier review called DiveMate an unchecked preprint ([arXiv](https://arxiv.org/html/2606.11704)) | Pool result; hip device; peer-reviewed in SmartBot 2026 |
| 6 | Knee water load | Our models use a 79–123 N·m demand, k = 29.3 and added inertia 9.51. The power check finds ≈85 W of knee drag against ≈38 W of total mechanical output; SWUM gives Ca 0.65, not 1.0; Vanderbilt measured a viscous, not quadratic, load | Treat the load as overstated by about 2×. Sweep the parameters, and downgrade the review's "within one SEM" agreement |
| 7 | Diver drag | Pendergast's equation gives 115.7 N at 1 m/s; another study gives 28.9 N at 1 m/s ([ResearchGate](https://www.researchgate.net/publication/230130560_Drag_levels_and_energy_requirements_on_a_SCUBA_diver)) | Methods differ (active vs passive drag, equipment); use as bounds |
| 8 | "First underwater exoskeleton" | A Ground News headline ([Ground News](https://ground.news/article/worlds-first-underwater-exoskeleton-cuts-air-use-by-23_82266e)) and the PKU release's "world's first portable underwater exoskeleton system" contradict the PKU 2018/2020 suits, the IHMC 2004 concepts and SIAT's earlier T-RO paper | Claim only "first knee exoskeleton for diving with air-consumption outcomes" |
| 9 | Air vs oxygen in Wu 2025 | One press summary says "oxygen uptake fell by 22.7%" ([EurekAlert](https://www.eurekalert.org/news-releases/1106353)); the paper measured air from cylinder pressure | Say "net air consumption" |
| 10 | Load-cell sample rate and rating | The plan says "HX711-class, ≥200 SPS", but the HX711 tops out at 80 SPS. The LSB210 is rated to 50 ft in fresh water for under a week and compensated from 15 °C, while the device is rated to 50 m | Use an ADS1220/ADS1261-class ADC; re-zero at depth; ask Futek about sea water and 50 m |
| 11 | Battery energy | 48 V × 2.6 Ah = 124.8 Wh, but a 13S pack's nominal 46.8 V gives ≈122 Wh, and 2600 mAh matches none of the listed 2800–3000 mAh cells | Report ≈122–125 Wh; identify the cell |
| 12 | Minor specification disputes | Isaac Sim VRAM: 16 GB official vs an 8 GB forum claim. Molinaro dataset: 28 vs 31 activities. Cybathlon 2024 3rd place: ChiangMai vs KAIST. Sublue Navbow+: 137 vs 140 N. Hypershell Halo: 3.2 vs 2.6 kg. MarketsandMarkets: 29.4% vs 19.2% CAGR on one page | Cite the primary source, or give a range |

## Conclusion

**What is new since our eight-source review.** DiveMate is now peer-reviewed, sits at the hip, weighs half as much as the PKU knee device and doubles its air saving. PEAKED reached T-RO before Wu did. The fin-swimming energetics literature and SWUM now give independent benchmarks for the water load, and they disagree with ours. Knee controllers trained in simulation have reached hardware on land, and MyoAssist 1.0 offers an open human-device simulator, but none of these touches water. MuJoCo 4.1 adds the pull-only cables and spools our transmission needs. SIAT's knee-cable patent was granted in 2026. Consumer knee exoskeletons have shipped, and hands-free wearable thrusters exist, while no diving exoskeleton is sold anywhere.

**Where our project stands.** It has no hardware, no human data and no air prediction, so it cannot compete with PEAKED or DiveMate on outcomes. It leads on mechanism and openness. It is the only multi-fidelity simulation of a diving exoskeleton with the controller in the loop, and it gives design loads nobody else publishes: 166–221 N of cable force, 11.4–12.0 N·m of motor torque in the assist phase, and saturation at the 16 N·m limit on the return stroke. Its weakest point is the water load. The earlier review's claims of within-SEM agreement and "headroom to 0.4 N·m/kg" must now be stated as conditional on that load. Its land meta-analysis remains one of the few knee-specific pooled estimates.

**Gaps nobody has filled.** No one has measured:

- knee or hip moments in finned scuba kicking;
- added-mass or drag coefficients for a fin at realistic angles of attack;
- the air saving from a scooter;
- IMU knee angles underwater.

No one has run:

- an open flutter-kick IMU or EMG dataset;
- a human torque or timing sweep underwater;
- a multi-session adaptation study;
- a knee-versus-hip comparison on the same divers;
- an ankle device with air outcomes;
- a controller trained in a water simulation;
- a GaN inverter in any exoskeleton;
- an aquatic task in any competition.

**What the paper should claim and do next.** It should claim three things:

- An open, four-fidelity simulation of a diving exoskeleton with the controller in the loop. It reproduces the published torque profile (0.205 N·m/kg at 18%), the trigger timing (about 89% against about 90%) and the 99 mm moment arm, which emerges from the geometry in OpenSim.
- Design loads and return-stroke motor saturation, presented as testable predictions.
- A dose–response and timing analysis, reported as bands over k = 15–30 N·m·s² and added inertia 5–9.5 kg·m².

It should not claim:

- the first underwater exoskeleton;
- a new architecture;
- air-consumption predictions;
- validation from EMG agreement;
- that the knee beats the hip.

The next steps, in order:

1. Rerun all simulations across the water-load range with a viscous alternative, and publish the power balance.
2. Add a 22 N·m hip-assist case under the same water model, to test knee against hip.
3. Move Sim D to MuJoCo 4.1 with a spool and a pull-only cable.
4. Replace Sim D's torque servo with MyoLeg, or with Lai-Arnold ported through MyoConverter.
5. Predict kinematics instead of prescribing them, so the models can show how divers adapt.
6. Convert simulated assistance into air, using the published VO₂–speed fits and ventilation of about 20 × VO₂.
7. Release the code and digitised data under an open licence, and propose an aquatic MyoChallenge-style task.
8. Fix the citation errors in Table 12.
9. On the hardware side:
   - Replace the HX711 with a ≥320 SPS converter.
   - Re-zero the load cell at depth.
   - Size the motor driver for ≥30 A of phase current.
   - Mount the IMUs rigidly.
   - Keep the battery under 100 Wh.
   - Judge GaN by torque ripple and capsule heat; it saves only about 7% of battery power.
