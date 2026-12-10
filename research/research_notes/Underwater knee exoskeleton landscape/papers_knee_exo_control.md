# Land knee exoskeleton evidence (2022-2026) and learning-based / simulation-trained exo control

Scope note: these papers are new relative to the group's existing review (Sawicki 2020, Dembia 2017, Malcolm 2018, Etenzi 2020, Franks 2021, Monteiro 2024, Sridar 2018, MacLean & Ferris 2019). Monteiro et al. 2024 (Sensors) came up again in search. It is already covered, so it is marked [ALREADY COVERED] and appears only for context. PMC (pmc.ncbi.nlm.nih.gov) blocked automated fetches during this session, and Springer and Nature full texts redirected to logins. Several numbers below therefore come from search-result snippets or abstracts, and they are flagged "(snippet/abstract-level)". Numbers read from full text are flagged "(full text)".

Reference point for the project: Wu et al. 2025 T-RO underwater knee exo delivers about 0.2 N·m/kg peak knee-extension torque using a phase-triggered fixed profile.

---

## Q1. Knee exoskeleton studies 2022-2026 with metabolic, muscle-activity or performance outcomes

### Takeaway
Since 2022, knee-only exoskeleton studies mostly report **quadriceps EMG and joint-moment reductions** rather than metabolic cost. Quadriceps EMG reductions are typically **-11% to -45%** at peak torques of about **0.2 to 0.7 N·m/kg**. The few metabolic results for knee-only assistance are modest (about **-7% to -14%** in walking and **-12.8%** in squatting) and come from small samples (n = 3 to 8). The closest analogue to the project is Joshi et al. 2026, a simulation-trained knee exo at about 0.21 N·m/kg peak. It reduced the biological knee moment by 21.5% and vastus medialis EMG by 26.7%.

### Cited Findings

**Draft comparison table rows** (Ref = reference condition. NoExo = walking or performing the task without the device. ZT = device worn at zero torque or unpowered.)

| Study | Device / actuation | Peak torque | Timing / control | Task, n | Outcome vs Ref | Source |
|---|---|---|---|---|---|---|
| Boon, Ortolano, Gunnell, Meagher, Murray, Gabert, Lenzi. IEEE RA-L 2025;10(5):4484-4491 (Utah lab) | Bilateral Utah Knee Exo. Geared BLDC (Maxon EC-22, 3.8:1) with torque-sensitive transmission. 2.6 kg each, 55 N·m max | 0.38 to 0.71 N·m/kg (42-79% of nominal biological stair torque), tuned per subject | Position-based trapezoidal profile driven by a thigh-angle state machine. Torque from about 4% to 40% of the gait cycle | 3-min stair ascent at 60 steps/min with a 9.1 kg vest, n = 8 healthy | Ref NoExo. Integrated EMG: RF -31%, VM -28%, VL -27%. Peak EMG: RF -41%, VM -26%, VL -29%. Gastrocnemius medialis: peak +11%, integrated +3% (ns). No metabolic data (full text) | [doi:10.1109/lra.2025.3551543](https://doi.org/10.1109/lra.2025.3551543); [CDC author manuscript](https://stacks.cdc.gov/view/cdc/261055/cdc_261055_DS1.pdf) |
| Joshi, An, Park, D. Lee, I. Kang. arXiv 2610.41981, Oct 2026 (CMU/Stanford). Preprint | Open-source bilateral QDD knee exo. CubeMars AK80-9, 3.5 kg bilateral | 15.7 ± 1.7 N·m commanded (about 0.21 N·m/kg at 76.5 kg mean mass; computed by the summarizer, not reported in the paper). Clamp 18 N·m | TCN estimates the knee moment. The TCN was trained on data from a musculoskeletal RL simulation. τcmd = k·τ̂(t-Δt) | Squatting at 40 bpm, n = 7 healthy men | Ref NoExo (no zero-torque arm). VM peak 77.1 ± 17.6 to 56.5 ± 12.3 %MVC (-26.7%, p = 0.016). Biological knee extension moment 81.9 ± 10.1 to 64.3 ± 9.5 N·m (-21.5%, p = 0.006). MG ns. No metabolic data (full text) | [arXiv 2610.41981](https://arxiv.org/html/2610.41981) |
| Yu, Liu, Zhang, Di Lallo, Zhu, Wu, Zuo, Zhou, Su. "Controlling negative and positive power ... during squatting with a portable knee exoskeleton" (Su lab) | Portable QDD knee exo | not retrieved | Assists both squat-down (negative power) and stand-up (positive power) | Squatting, n = 7 able-bodied | Metabolic -12.8%, heart rate -13.8%, ventilation -8.9%. Extensor EMG -39.4 to -43.2%, flexor EMG -18.9 to -20.3%, Borg -1.8 (snippet-level; reference condition not confirmed) | [NSF PAR](https://par.nsf.gov/servlets/purl/10581584); [NJIT record](https://researchwith.njit.edu/en/publications/controlling-negative-and-positive-power-for-efficiency-enhancemen/) |
| Tzu-Hao Huang et al. (Su lab), "Modeling and stiffness-based continuous torque control of lightweight quasi-direct-drive knee exoskeletons for versatile walking assistance", IEEE T-RO 2022 (full author list not verified) | Lightweight QDD knee exo with stiffness-based continuous torque control | about 14 N·m device (snippet) | Continuous, stiffness-based | Walking (versatile), n not retrieved | Ref unpowered exo. All 8 knee and ankle muscles reduced by 8.60% to 15.22%. The authors note the unpowered condition carries mass and friction penalties (snippet-level) | [PMC9629792](https://pmc.ncbi.nlm.nih.gov/articles/PMC9629792/) |
| Scheidl, Schuh, Sierotowicz, Betsch, Castellini. Front Robot AI 12 (2025, published 8 Jan 2026) (DLR) | Retrofitted post-op brace with AK80-9 (18 N·m peak, 16 N·m ceiling). EMG-driven stiffness | not body-mass normalized | Ridge-regression EMG effort scalar drives stiffness | Sit-to-stand, n = 10 able-bodied | Ref NoExo. Bilateral quadriceps ARV: SIT -11.7% (CI -16.5 to -6.7), UP -11.2% (CI -15.8 to -6.4), DOWN -15.4% (CI -20.6 to -9.8), STAND +3.1% (ns). UP ON vs OFF -16.0%. Up to -21% on the braced limb. Discomfort "moderate, slightly higher when powered" | [doi:10.3389/frobt.2025.1732294](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2025.1732294/full) |
| Gunnell et al. 2025 (Lenzi lab, as cited by Scheidl 2026) | EMG-controlled powered knee exo | up to 0.5 N·m/kg | EMG control | Sit-to-stand, stroke survivors | Peak quadriceps EMG about -32%, affected-side knee torque about +59% (secondary citation; primary paper not retrieved) | [Scheidl 2026](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2025.1732294/full) |
| Sarkisian, Gunnell, et al., Lenzi. 2022 case study (stroke) | Self-aligning powered knee exo, EMG control | not retrieved | EMG control | Sit-to-stand, n = 1 stroke | Affected VM: peak EMG -29.3%, integrated -46.7%. Affected VL: peak -21.9%, integrated -36.1%. Peak biological knee torque -6.24% (unaffected) and -11.9% (affected) (abstract-level) | [PubMed 36176078](https://pubmed.ncbi.nlm.nih.gov/36176078/) |
| Biosensors 2025 (bios16100570), multi-terrain locomotion recognition with knee exo | Knee exo | not retrieved | Terrain recognition switches assistance | Load carriage, multi-terrain | Mean sEMG RMS reduction across 2 muscles × 3 tasks: 8.42%. Stairs BF only -1.20%. Task- and wearer-dependent (snippet-level) | [doi:10.3390/bios16100570](https://doi.org/10.3390/bios16100570) |
| "ExoKnee" pneumatic knee exo with EMG control, conference paper 2025 | Pneumatic | not retrieved | EMG | Walking, n = 3 young adults | Net metabolic -13.6 ± 3.2% vs NoExo (snippet-level; very small n) | [ResearchGate](https://www.researchgate.net/publication/398764327_ExoKnee_Pneumatic_Mechatronic_Knee_Exoskeleton_with_EMG_Control_for_Elderly_Walking_Support) |
| Molinaro, Scherpereel, Schonhaut, Evangelopoulos, Shepherd, Young. Nature 2024;635:337-344 | Autonomous **hip + knee** exo | not retrieved. Press release: "15% to 20% boost to those joints" | DNN estimates hip and knee biological moments | 28 activities for estimation. 10 activities tested for energetics | User energetics (metabolic or biological joint work, depending on the task) reduced **5.3% to 19.7% vs ZT** (abstract-level) | [IDEAS abstract](https://ideas.repec.org/a/nat/nature/v635y2024i8038d10.1038_s41586-024-08157-7.html); [GT news](https://coe.gatech.edu/news/2024/11/no-matter-task-new-exoskeleton-ai-controller-can-handle-it) |
| [ALREADY COVERED] Monteiro, Figueiredo, Fonseca, Vilas-Boas, Santos. Sensors 2024;24(11):3305 | Knee exo, HILO (CMA-ES) | - | Cost = interaction torque + ML-estimated metabolic cost | Walking | Metabolic -7.3% and interaction torque -32.3% vs ZT. -5.9% vs NoExo | [MDPI](https://mdpi.com/1424-8220/24/11/3305) |

Additional findings:
- The Boon 2025 authors attribute faster knee extension (+52%) and more forward trunk lean to total knee torque (biological plus exo) exceeding the no-exo biological torque. They suggest users might lower muscle activation further with more adaptation time. — [CDC manuscript](https://stacks.cdc.gov/view/cdc/261055/cdc_261055_DS1.pdf)
- Boon 2025 tuned peak torque by increasing it "until the wearer notes that the change in torque feels undesirable". This was a comfort-limited tuning rule. — [CDC manuscript](https://stacks.cdc.gov/view/cdc/261055/cdc_261055_DS1.pdf)
- Divekar, Hernandez-Hinojosa, Zhang, Gregg, "A Task-Agnostic Knee Exoskeleton for Reducing Osteoarthritis Pain Across Activities of Daily Life: A Pilot Study", ICORR 2025: 1437-1443 (Michigan). Results not retrieved. — [DBLP](https://dblp.org/rec/conf/icorr/DivekarHZG25)
- Linked trial NCT07673328 uses a task-agnostic, neural-network-based knee controller in knee OA, with 65 participants planned and completion listed as 4 July 2026. — [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT07673328)
- Older but useful context (pre-2022, flagged): an MIT-style robotic knee exo reduced metabolic cost by 4.2% only at a 15° incline with a backpack and increased it in all other conditions (J Appl Biomech 2019). — [Human Kinetics](https://journals.humankinetics.com/view/journals/jab/35/5/article-p320.xml)
- Older but useful context (pre-2022): Bryan et al. 2021 JNER hip-knee-ankle exo with worn loads reduced metabolic cost by 48% (no load), 41% (light) and 43% (heavy). This is multi-joint, not knee-only. — [PMC8572578](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8572578/)
- Running (all older): elastic or clutched knee exos have increased running cost (+27.3% at 3.5 m/s, per a review snippet). Simulation-only work predicts a 72% cut in knee-extension metabolic power at 5 m/s. No 2022-2026 human knee-exo running trial was found. — [ResearchGate (elastic knee running)](https://www.researchgate.net/publication/258255131_The_biomechanics_and_energetics_of_human_running_using_an_elastic_knee_exoskeleton); [PLOS One (ideal devices, running)](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0163417)
- Cerebral palsy (Lerner, Bulea, Damiano): the retrieved results are 2017-2018 (pre-window). Knee extensor moment in crouch was reduced by 35% in early stance and 76% in late stance (n = 6). In mild crouch, peak knee extension rose by 12°. NIH P.REX: +10° (right) and +7° (left) knee extension "without reduction in muscle activity". — [PubMed 28835518](https://pubmed.ncbi.nlm.nih.gov/28835518/); [PMC5647342](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5647342/)

### Inferences
- At a torque comparable to Wu 2025 (about 0.2 N·m/kg), land knee exos achieve roughly **20-27% reductions in quadriceps EMG and biological knee moment** (Joshi 2026). Torques of 0.4-0.7 N·m/kg give about 26-41% peak quadriceps EMG reductions (Boon 2025). These are the most defensible land comparators for the underwater device.
- Knee-only **metabolic** evidence remains thin and small-n: -7.3% vs ZT (Monteiro, already covered), -13.6% (n = 3, conference paper), and -12.8% in squatting (Su lab). It does not contradict the group's pooled -11.1%, but it does not strengthen it much.
- Compensation at adjacent joints (gastrocnemius up by +11% peak in Boon 2025, flexor rises in CP and squat studies) is a recurring pattern. The underwater study should report antagonist and adjacent-muscle EMG as well.

### Gaps
- **Rouse lab (Michigan) quasi-passive or "opportunistic" knee exo**, **Lerner lab knee work 2022+**, **Samsung/Hyundai knee products**, **Harvard soft knee exosuits** and **Chinese labs (SUSTech, PKU, HUST)**: none surfaced in this session's searches with numeric outcomes. These need a targeted PubMed or IEEE Xplore author search.
- Peak torque in N·m/kg, n and SD were not retrieved for the Su-lab squat paper or for Huang 2022. Full texts on PMC were blocked.
- No primary text was retrieved for Gunnell et al. 2025 (stroke STS). Its numbers above are secondary.
- Lead to verify, from memory and not checked this session: Sarkisian SV, Ishmael MK, Lenzi T, "Self-aligning mechanism improves comfort and performance with a powered knee exoskeleton", IEEE TNSRE 2021 (pre-window, but relevant to comfort).

---

## Q2. Systematic reviews and meta-analyses (2022-2026) of knee or lower-limb exo efficacy

### Takeaway
No 2022-2026 meta-analysis was found that pools **metabolic cost for knee exoskeletons specifically**. Available reviews pool narrower questions (hip rehab, sit-to-stand) or report unpooled averages. The pooled effects are small: about **-6.85%** mean metabolic change across lower-limb exos, **-1.7% (powered)** and **-3.2% (unpowered)** for sit-to-stand devices, and **-1.23 ml/min/kg VO2** for rehab hip exos.

### Cited Findings
- A 2022 systematic review of wearable lower-extremity robotic exoskeletons (J Bionic Eng, not a meta-analysis) reports that metabolic cost "was reduced by an average of 6.85%" with exo use (snippet-level). — [Springer s42235-022-00289-8](https://link.springer.com/article/10.1007/s42235-022-00289-8)
- A 2026 systematic review and meta-analysis of sit-to-stand exoskeletons (J Bionic Eng, doi 10.1007/s42235-026-01022-5) reports modest metabolic reductions: powered about 1.7%, unpowered about 3.2 ± 1.5%. It also notes a "metabolic penalty" where device mass offsets assistance (snippet-level; full text redirected to a login). — [Springer s42235-026-01022-5](https://link.springer.com/article/10.1007/s42235-026-01022-5)
- A 2024 SR/MA of powered single-hip-joint exos for gait rehab (BMC Musculoskelet Disord) pooled 2 RCTs. Oxygen consumption was lower with the hip exo: -1.23 ml/min/kg (range -2.13 to -0.32). — [PMC10799403](https://pmc.ncbi.nlm.nih.gov/articles/PMC10799403/); [Springer](https://link.springer.com/article/10.1186/s12891-024-07189-4)
- Joint-comparison data (Franks et al. 2021, already covered): knee-only -13% vs no torque (ns, n = 3), ankle-only -30%, hip-only -26%, all three joints -50%. — [bioRxiv](https://www.biorxiv.org/content/10.1101/2021.02.19.431882v1.full)
- A 2025 hip-knee-ankle emulator study on inclines (n = 3 experts) reduced cost of transport by at least 50% vs the device worn with no assistance (snippet-level). — [arXiv 2411.11777](https://arxiv.org/pdf/2411.11777)
- An "Embodied Lower-limb Exoskeleton Assistance: Survey, Challenges, and Perspectives" (arXiv 2611.34408, Nov 2026) exists and covers misalignment among other topics. It was not read in full. — [arXiv 2611.34408](https://arxiv.org/pdf/2611.34408)

### Inferences
- The group's own 4-study pool (-11.1%) appears to be **one of the few knee-specific pooled estimates**. It is larger than the generic lower-limb average (-6.85%) and far larger than the sit-to-stand pooled values, which is consistent with knee benefit being task-dependent.
- Because reviews mostly pool EMG and kinematics for knee devices, a secondary pooled outcome on **quadriceps EMG** may be more defensible than metabolic cost.

### Gaps
- Heterogeneity statistics (I²), SMDs and CIs for the 2026 sit-to-stand meta-analysis were not retrievable because the Springer login wall blocked access.
- No 2022-2026 knee-specific EMG meta-analysis was found. A targeted PubMed query is recommended ("knee exoskeleton" AND (meta-analysis OR systematic review) AND (EMG OR metabolic), 2022-2026).

---

## Q3. Learning-based and simulation-trained exo control: methods, results, and which involve the knee

### Takeaway
The three landmark papers (Luo 2024, Molinaro 2024, Slade 2022) are **hip or ankle** devices, with one exception: **Molinaro 2024 Nature estimates both hip and knee moments on a hip-knee exo**. The most directly adoptable pipeline for this project is **Joshi et al. 2026**, a knee exo whose controller was trained on musculoskeletal-RL simulation data. That pipeline (simulation, then a learned joint-moment estimator, then gain and delay scaling) mirrors Luo 2024 and Molinaro 2024 at knee scale and at about 0.2 N·m/kg.

### Cited Findings
**Luo et al. 2024, Nature 630:353-359, "Experiment-free exoskeleton assistance via learning in simulation" (Hao Su lab), doi 10.1038/s41586-024-07382-4**
- Method: RL in a musculoskeletal simulation using three interconnected MLP networks for motion imitation, muscle coordination and exoskeleton control. The controller was trained for 8 h in simulation, then deployed on an untethered **hip** exo without further training. — [EurekAlert](https://www.eurekalert.org/news-releases/1047422); [eScholarship PDF](https://escholarship.org/content/qt6b18n7f7/qt6b18n7f7.pdf)
- Results vs not wearing an exo: metabolic cost -24.3% walking, -13.1% running, -15.4% stair climbing. Participants were able-bodied. — [NC State release](https://mae.ncsu.edu/?p=46638); [UMich Robotics news](https://robotics.umich.edu/news/2024/simulation-training-improves-performance-in-robotic-exoskeletons)
- Conflict of interest: Su co-founded Picasso Intelligence, LLC. Pseudocode is on GitHub. — [NC State release](https://news.ncsu.edu/?p=912410)

**Molinaro et al. 2024, Nature 635:337-344, "Task-agnostic exoskeleton control via biological joint moment estimation" (Young lab, Georgia Tech), doi 10.1038/s41586-024-08157-7 — involves the KNEE**
- A deep neural network estimates **hip and knee** biological joint moments in real time on an autonomous hip-knee exo. The average estimation R² was 0.83 across 28 activities, outperforming a task-classifier approach. — [IDEAS abstract](https://ideas.repec.org/a/nat/nature/v635y2024i8038d10.1038_s41586-024-08157-7.html)
- Across 10 activities, user energetics (metabolic or biological joint work) fell by 5.3% to 19.7% vs zero torque with no per-task tuning. A few activities showed no benefit and a mass-compensation penalty. — [IDEAS abstract](https://ideas.repec.org/a/nat/nature/v635y2024i8038d10.1038_s41586-024-08157-7.html); [GT news](https://coe.gatech.edu/news/2024/11/no-matter-task-new-exoskeleton-ai-controller-can-handle-it)
- Training data spanned 28 tasks (stairs, ramps, running, jumping, squatting, lifting, tug-of-war). Co-author Scherpereel says the approach "requires a lot of data". — [GT news](https://coe.gatech.edu/news/2024/11/no-matter-task-new-exoskeleton-ai-controller-can-handle-it)
- A dataset is public at the Georgia Tech repository. — [GT repository](https://repository.gatech.edu/entities/publication/a9341fbd-33c4-43e8-878d-a44cf9e99c75)
- A follow-up (bioRxiv 2025, hip) optimizes the mapping from moment estimate to exo torque to personalize assistance across users. — [bioRxiv 2025.08.29.671780](https://www.biorxiv.org/content/10.1101/2025.08.29.671780.full.pdf)

**Joshi, An, Park, Lee, Kang, arXiv 2610.41981 (Oct 2026), simulation-trained KNEE controller**
- A sagittal 7-DOF musculoskeletal model (9 muscles per limb plus a lumbar actuator) runs in SCONE with the Hyfydy physics engine. A DeepMimic-style muscle-driven imitation policy was trained with soft actor-critic on open squat data. A TCN (0.95 s window at 100 Hz; inputs are thigh and shank angular velocity and knee angle) estimates the knee moment. The exo command is τ = k·τ̂(t-Δt), with k and Δt tuned per subject. It runs on a Jetson Orin Nano (100 Hz) and a Teensy 4.1 (1 kHz). — [arXiv 2610.41981](https://arxiv.org/html/2610.41981)
- Results (n = 7, squat, vs no exo): biological knee moment -21.5%, VM EMG -26.7%, peak commanded torque 15.7 ± 1.7 N·m. — [arXiv 2610.41981](https://arxiv.org/html/2610.41981)

**Slade, Kochenderfer, Delp, Collins 2022, Nature 610:277-282, doi 10.1038/s41586-022-05191-1 (ANKLE)**
- A data-driven method optimized assistance outdoors from wearable-sensor data over many short walking bouts. It was as effective as lab metabolic optimization and found the optimum 4x faster. — [IDEAS abstract](https://ideas.repec.org/a/nat/nature/v610y2022i7931d10.1038_s41586-022-05191-1.html)
- After 1 h of real-world use vs normal shoes, walking speed rose 9 ± 4% and energy per distance fell 17 ± 5%. On a treadmill at 1.5 m/s, metabolic cost fell 23 ± 8%. — [IDEAS abstract](https://ideas.repec.org/a/nat/nature/v610y2022i7931d10.1038_s41586-022-05191-1.html)

**Human-in-the-loop optimization (HILO) for the knee**
- Monteiro 2024 [ALREADY COVERED]: CMA-ES with an ML-estimated metabolic cost in the loop gave -7.3% metabolic and -32.3% interaction torque vs ZT. — [MDPI](https://mdpi.com/1424-8220/24/11/3305)

**Deep-learning gait-phase estimation**
- Kang et al. (Young lab, hip exo CNN): gait-phase RMSE 5.04 ± 0.79% across multimodal locomotion with no mode information (circa 2021, pre-window). — [PMC8488948](https://pmc.ncbi.nlm.nih.gov/articles/PMC8488948)
- 2025 arXiv method: gait-phase RMSE 2.729 ± 1.071%. It cites prior CNN at 4.37 ± 0.68% and capacitive sensing at 4.8 ± 2.4% (snippet-level). — [arXiv 2506.15150](https://arxiv.org/pdf/2506.15150v1)
- A convolutional transformer predicted knee angle from sEMG during exo walking with an RMSE of 3.8° (review snippet). — [search result cluster, PMC9849563 et al.](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9849563/)

**EMG-driven and neuromuscular-model control (Durandau, Sartori)**
- Durandau, Rampeltshammer, van der Kooij, Sartori, IEEE T-RO 2022: neuromechanical model-based control of bilateral **ankle** exos in 6 individuals. EMG plus joint angles feed a musculoskeletal model, whose torque goes to a disturbance-observer low-level controller. The preprint reports torque and EMG reductions vs unassisted walking (about 24% torque and 14% EMG; snippet-level, needs checking). — [UTwente PDF](https://ris.utwente.nl/ws/files/282696061/Neuromechanical_Model_Based_Adaptive_Control_of_Bilateral_Ankle_Exoskeletons_Biological_Joint_Torque_and_Electromyogram_Reduction_Across_Walking_Conditions.pdf); [arXiv 2108.00980](https://arxiv.org/abs/2108.00980v2)
- Durandau et al. 2019 JNER: the first model-based HMI enabling neurologically impaired patients to voluntarily control multiple DOFs of an exoskeleton (pre-window; knee involvement not confirmed in the snippet). — [JNER 2019](https://link.springer.com/10.1186/s12984-019-0559-z)
- Knee EMG control (2022-2026): Scheidl 2026 (EMG stiffness control, STS quadriceps -11 to -15%), Gunnell 2025 (about -32% peak quadriceps EMG in stroke), Sarkisian 2022 (case study). See the Q1 table. — [Frontiers](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2025.1732294/full); [PubMed 36176078](https://pubmed.ncbi.nlm.nih.gov/36176078/)

### Inferences
- **Adoptable pipeline for this project:** the group already has OpenSim+Moco and MuJoCo models. A Joshi-style pipeline would work as follows:
  1. Train an imitation or RL policy on kick kinematics in MuJoCo, with hydrodynamic drag added.
  2. Generate synthetic knee-moment labels from that policy.
  3. Train a small TCN on IMU signals (thigh and shank angular velocity, knee angle).
  4. Run τ = k·τ̂(t-Δt).

  This would replace the fixed three-point profile with a moment-proportional profile without human data collection. Luo 2024 is the stronger "experiment-free" precedent but is hip-only.
- Wu 2025's IMU pre-detection at about 90% of the previous kick is functionally a crude gait-phase estimator. Learned estimators reach 2.7-5% phase RMSE on land, which suggests a quantitative benchmark the underwater detector could be scored against.
- All learning-based results so far are land-based. No study validates sim-to-real transfer with hydrodynamic loads.

### Gaps
- Exact Molinaro 2024 per-task metabolic numbers, n and exo torque magnitudes. The NSF PAR full text timed out.
- The Luo 2024 musculoskeletal model details (muscle count, simulator) were not confirmed from full text in this session.
- "Slade et al. 2024 Nature" (perspective or review on HILO) was not checked this session.
- No 2022-2026 knee-specific gait-phase RMSE was found.

---

## Q4. Dose-response: sweeps of knee torque magnitude or timing

### Takeaway
There is **no rigorous multi-level knee torque sweep with metabolic outcomes in 2022-2026**. The evidence is weak and mixed. Quadriceps EMG falls with torque up to about 50% of biological torque in a small squat study (pre-window), but Boon 2025 found **no significant correlation** between per-subject peak torque (0.38-0.71 N·m/kg) and EMG change. Saturation cannot be confirmed or excluded for the knee.

### Cited Findings
- Su lab QDD knee exo (squat; arXiv 1902.07106, 2019, pre-window) tested 10%, 30% and 50% of biological torque plus unpowered and ZT. "The more torque delivered ... the more muscle activities of knee extensors (RF, VL, VM) were reduced", while knee flexors (BF, ST) slightly increased. At 50%, the average peak EMG of 3 extensors fell by 87.5%, 80% and 75% (n = 3; one-subject raw-EMG illustration). — [arXiv 1902.07106](https://arxiv.org/pdf/1902.07106)
- Boon 2025: "no statistically significant correlations between the peak torque or peak power values and" EMG change across 8 subjects (peak torque 0.38-0.71 N·m/kg). Taller or heavier subjects trended toward larger tuned torques (p = 0.079 for mass, p = 0.16 for height). — [CDC manuscript](https://stacks.cdc.gov/view/cdc/261055/cdc_261055_DS1.pdf)
- CP knee exo (Lerner et al., pre-window) varied stance and swing assistance magnitude in 4 participants. Timing of assistance (stance vs swing vs both) changed how much crouch was reduced. — [PMC5647342](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5647342/)
- Ankle analogue (not knee): a running study characterized the relationship between peak ankle-exo torque and metabolic reduction. Title-level only; not read. — [PMC9096774](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9096774/)
- Molinaro 2024's controller scales a moment estimate by a gain, and a 2025 follow-up optimizes that mapping per user (hip). This implies non-trivial, user-specific gain optima. — [bioRxiv 2025](https://www.biorxiv.org/content/10.1101/2025.08.29.671780.full.pdf)

### Inferences
- For the paper, the defensible statement is that knee extensor EMG falls roughly monotonically with torque up to about 50% of biological moment in small studies, but inter-subject torque-response correlation is weak. The group's simulations (OpenSim+Moco, MuJoCo) are well placed to **generate** a dose-response curve for 0.05-0.4 N·m/kg, which would be a genuine contribution.

### Gaps
- No 2022-2026 knee study sweeps torque timing (onset or peak phase) with metabolic outcome.
- No knee saturation evidence was found either way.

---

## Q5. Safety and comfort: interface pressure, misalignment, cuff migration

### Takeaway
Misalignment raises interface pressure and knee joint load, and fixed-axis hinges migrate more than polycentric or self-aligning designs. Studies quantify this with pressure mats or arrays, marker-based cuff-to-skin displacement and instrumented leg simulators. No universal pressure limit was verified in this session.

### Cited Findings
- Pilot study (knee exo on a leg replica with a pressure mat): misalignment and strapping force significantly affected pressure peaks. Pressure generally rose with induced misalignment, and active devices showed peaks about 20% higher at the thigh and 22% higher at the shank. Contact area was a more consistent metric than raw pressure. — [UniBS IRIS PDF](https://iris.unibs.it/retrieve/db28f23a-1a6a-4540-b02c-272fbd95ba74/The_Role_of_Strapping_Forces_on_Human_Exoskeleton_Interaction_Pressure_-_A_Pilot_Study.pdf)
- Instrumented leg simulator (JNER 2022): knee joint load increased with misalignment. Some misalignment self-reduced in the first flexion cycle, and this was irreversible for large misalignments, which suggests cuff slip on skin. — [JNER s12984-022-00990-z](https://jneuroengrehab.biomedcentral.com/articles/10.1186/s12984-022-00990-z)
- Knee braces: a fixed-center hinge showed appreciable misalignment and migration that grew with flexion angle, while a polycentric geared hinge did not migrate noticeably. A separate model predicted migration from instantaneous-centre-of-rotation misalignment and was validated in walking. — [White Rose (polycentric hinge)](https://eprints.whiterose.ac.uk/id/eprint/224223/1/Optimum%20Design%20Knee%20Exoskeleton%20Asker.pdf); [ResearchGate (migration model)](https://www.researchgate.net/publication/378009611_An_interaction_model_for_predicting_brace_migration_and_validation_through_walking_experiment)
- Measurement methods: motion capture of joint-to-device offsets, markers on skin vs cuff for relative displacement, and interface pressure mapping. — [PMC10781370](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10781370/)
- Boon 2025: the interface was designed to stop the device sliding down or twisting about the leg. The authors flag that fit differences between the left and right interfaces could change torque transfer. Torque was capped by user-reported discomfort. — [CDC manuscript](https://stacks.cdc.gov/view/cdc/261055/cdc_261055_DS1.pdf)
- Scheidl 2026: discomfort rated "moderate, slightly higher when powered". Usability 75-79, NASA-TLX showed no significant differences. — [Frontiers](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2025.1732294/full)

### Inferences
- Underwater, wetsuit compression and water-filled gaps will change cuff friction. Migration measured by marker displacement (cuff vs skin) is the simplest metric to port. Wu's per-cycle force iteration (K = 30 N/deg) partly compensates for compliance but not for migration.

### Gaps
- A verified numeric pressure comfort or pain threshold for exo cuffs (often quoted around 30-40 kPa in the soft-robotics literature) was **not** found and confirmed this session.
- Sarkisian et al. 2021 TNSRE (self-aligning knee exo comfort) is a lead to verify.

---

## Q6. Exoskeletons whose main benefit is reduced muscle activity rather than metabolic cost (diver relevance)

### Takeaway
Most 2022-2026 knee exo studies show their benefit **only** as EMG or joint-moment reductions, with no metabolic measurement: Boon 2025 stairs, Joshi 2026 squat, Scheidl 2026 STS, Gunnell 2025 and Sarkisian 2022 stroke STS, and Huang 2022 walking. This supports framing the underwater device's primary benefit as **quadriceps unloading and fatigue reduction** rather than O2 savings.

### Cited Findings
- Weighted stair ascent: quadriceps integrated EMG -27 to -31% and peak EMG -26 to -41%, with no metabolic data. The authors propose metabolic testing as future work because firefighters work near aerobic limits. — [CDC manuscript](https://stacks.cdc.gov/view/cdc/261055/cdc_261055_DS1.pdf)
- Squat with a simulation-trained knee exo: VM -26.7% and biological knee moment -21.5%, no metabolic data. — [arXiv 2610.41981](https://arxiv.org/html/2610.41981)
- Squat (Su lab): extensor EMG -39.4 to -43.2% alongside a smaller metabolic change (-12.8%). EMG effects were about 3x larger than the metabolic effect. — [NSF PAR](https://par.nsf.gov/servlets/purl/10581584)
- Walking (Huang 2022): 8 knee and ankle muscles -8.6 to -15.2% vs unpowered. — [PMC9629792](https://pmc.ncbi.nlm.nih.gov/articles/PMC9629792/)
- STS: quadriceps -11 to -15% (Scheidl 2026), about -32% (Gunnell 2025, secondary), VM integrated -46.7% (Sarkisian 2022, n = 1). — [Frontiers](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2025.1732294/full); [PubMed 36176078](https://pubmed.ncbi.nlm.nih.gov/36176078/)
- Load carriage multi-terrain: only -8.42% mean sEMG RMS. Knee assistance benefits shrink in mixed tasks. — [doi:10.3390/bios16100570](https://doi.org/10.3390/bios16100570)

### Inferences
- For divers, where fin kicking is dominated by knee extensors during the power stroke and O2 supply is finite, the land literature supports **EMG-based endpoints** (RF, VL, VM peak and integrated EMG, plus antagonist BF and ST and adjacent gastrocnemius) as primary outcomes. Metabolic cost should be secondary. Expected land-analogue effect at about 0.2 N·m/kg is about -20 to -27% for knee extensors.

### Gaps
- No study measured **fatigue** (EMG median-frequency shift or endurance time) with a knee exo in 2022-2026 in the retrieved results.
- No aquatic or underwater knee exo comparators other than Wu 2025 were found within this scope.
