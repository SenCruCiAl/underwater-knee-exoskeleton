# Simulators, musculoskeletal models, datasets and learned models for simulating and controlling an underwater knee exoskeleton (status as of 2026-12-04)

Context: the project rebuilds Wu X. et al., "An Underwater Exoskeleton for Scuba Diving: Reducing Air Consumption and Muscle Activation Through Knee Assistance", IEEE T-RO 2025, DOI 10.1109/TRO.2025.3621405 ([PKU news](https://newsen.pku.edu.cn/news_events/news/research/15306.html), [IEEE Xplore 11202658](https://ieeexplore.ieee.org/document/11202658)). The team has four simulations: (A) a Python ODE twin, (B) a browser lab, (C) OpenSim 4.5.2 + Moco, (D) MuJoCo 3.14 with the fluid model. The laptop has an RTX 4060 Laptop (8 GB), a Ryzen 7 8845HS, 16 GB RAM and Windows 11.

Reference facts about the target paper (secondary sources, the paper itself was not read):
- The device is a bilateral, cable-driven knee exoskeleton that assists the flutter kick. It uses motion sensors and force-based control. Total mass is 9 kg. — [EurekAlert](https://www.eurekalert.org/news-releases/1106353); [PKU news](https://newsen.pku.edu.cn/news_events/news/research/15306.html)
- Test: 6 certified divers in a 50 m pool at 2 m depth, each swimming 100 m three times with and without assistance. Quadriceps and calf muscle activity fell by more than 20%, and oxygen uptake fell by 22.7%. Published online on 14 Oct 2025. — [EurekAlert](https://www.eurekalert.org/news-releases/1106353); [Ground News summary ("cuts air use by 23%")](https://ground.news/article/worlds-first-underwater-exoskeleton-cuts-air-use-by-23_82266e)

---

## 1. Simulators: versions, muscles, tendons and cables, fluid forces, real-time use, swimming capability, hardware, licence, maturity

### Takeaway
MuJoCo is the only mainstream engine found that offers muscles, spatial tendons and cables, and a documented fluid model (drag, lift, added mass) in one package. It runs on the team's laptop. The current release is 4.1.0 (1 Dec 2026), four minor versions past the team's 3.14. Version 4.1.0 adds pull-only cables and multi-turn spools, which matter directly for the 99 mm cable wrap. Isaac Sim is below spec on the laptop: it needs an RTX 4080 with 16 GB VRAM and 32 GB RAM. Isaac Lab 3.0, however, can run Newton/MuJoCo-Warp without Isaac Sim ("Kit-less").

### Cited Findings

**MuJoCo (Google DeepMind)**
- Latest release is **4.1.0 (1 Dec 2026)**. Earlier releases: 4.0.1 (11 Nov 2026), 4.0.0 (6 Nov 2026) and 3.17.0 (22 Oct 2026). — [MuJoCo changelog](https://mujoco.readthedocs.io/en/latest/changelog.html)
- 3.14.0 is a real version that appears in the docs version list alongside 3.15, 3.16 and 3.17. Its exact release date was not retrieved. — [Read the Docs version list](https://app.readthedocs.org/projects/mujoco/?slug=3.14.0)
- Python bindings are versioned in lock-step with the engine. PyPI shows 4.0.1 as of 11 Nov 2026, with Python 3.11–3.15 classifiers. — [CERN PyPI mirror](https://simple-repository.app.cern.ch/project/mujoco)
- **4.1.0 changes relevant to a cable exoskeleton:**
  - Adds wrapping chains (multiple idlers) and **multi-turn spools** for spatial tendons, and extends spatial-tendon wrapping to MJX and Warp.
  - Makes **cables pull-only**: a spatial tendon with a nonzero `springlength` lower bound no longer pushes, and slack cables no longer feel damping.
  - Speeds up the spatial-tendon Jacobian, making MyoSuite musculoskeletal models step about 7–22% faster.
  - Under the `discrete` integrator, the ellipsoid fluid model's drag derivative now contributes only its dissipative part. The old symmetrised form could be indefinite for **slender shapes at small angles of attack**.
  - Source: [MuJoCo changelog](https://mujoco.readthedocs.io/en/latest/changelog.html)
- **4.0.0 breaking changes:** `sidesite` semantics changed, which can alter existing tendon paths. Saturated joint and tendon actuators no longer contribute implicit derivatives, so some models may need retuning. — [MuJoCo changelog](https://mujoco.readthedocs.io/en/latest/changelog.html)
- **Fluid model, general:** It is enabled by setting the global `density` (ρ) and `viscosity` (β) options to positive values. It is stateless and phenomenological, the docs say "proper fluid dynamics simulation is out of scope", and the approximations are described as sufficient for flying and swimming behaviours. The `implicit` or `implicitfast` integrators are recommended. A global `wind` vector is subtracted from body velocity. — [MuJoCo fluid docs](https://mujoco.readthedocs.io/en/latest/computation/fluid.html)
- **Inertia-box model (default):** Each body is replaced by its equivalent inertia box (half-sizes r_x, r_y, r_z).
  - Quadratic drag: f_D,i = −2ρ r_j r_k |v_i| v_i, and g_D,i = −½ρ r_i (r_j⁴ + r_k⁴)|ω_i|ω_i.
  - Viscous Stokes terms use the equivalent sphere r_eq = (r_x + r_y + r_z)/3: f_V = −6βπ r_eq v, and g_V = −8βπ r_eq³ ω.
  - **It has no added mass.**
  - Source: [MuJoCo fluid docs](https://mujoco.readthedocs.io/en/latest/computation/fluid.html)
- **Ellipsoid model:** It is enabled per geom with `fluidshape="ellipsoid"`, which disables the inertia-box model for the parent body.
  - Force is f = f_A + f_D + f_M + f_K + f_V, and torque is g = g_A + g_D + g_V.
  - The five `fluidcoef` defaults are blunt drag **0.5**, slender drag **0.25**, angular drag **1.5**, Kutta lift **1.0** and Magnus lift **1.0**.
  - **Added mass** follows Tuckerman's ellipsoid coefficients, m_A,i = ρVκ_i/(2−κ_i), plus closed-form virtual inertia. It is present even in inviscid flow, cannot be scaled, and vanishes at constant velocity.
  - Magnus lift is f_M = C_M ρV(ω×v). Kutta lift comes from trailing-edge circulation and is zero for spheres.
  - Viscous terms use Stokes' law on the mean semi-axis. The docs call this accurate only at Reynolds numbers of about 10 or below, and chosen conservatively, so it may overestimate dissipation.
  - Drag coefficients "require tuning to the problem". A single reference area may miss skin drag on slender or irregular bodies.
  - Source: [MuJoCo fluid docs](https://mujoco.readthedocs.io/en/latest/computation/fluid.html)
- **MJX** (JAX re-implementation of MuJoCo) underlies **MuJoCo Playground** (Zakka et al., arXiv 2502.08844, submitted 12 Feb 2025), a suite of GPU-accelerated environments for robot learning and sim-to-real. Playground now also runs on MuJoCo Warp. — [MuJoCo Playground arXiv](https://arxiv.org/html/2502.08844v1); [Playground GitHub](https://github.com/google-deepmind/mujoco_playground); [Playground + Warp discussion](https://github.com/google-deepmind/mujoco_playground/discussions/197)
- **MuJoCo Warp (MJWarp)** is a GPU MuJoCo for **NVIDIA hardware**, maintained by Google DeepMind and NVIDIA as part of the Newton project. It is labelled **beta** and does not support all MuJoCo, Warp, CUDA and driver versions. The pip package is `mujoco-warp`; the latest PyPI version seen was 3.8.0.1. An AMD ROCm port exists. Nightly benchmarks are published, but no speed-up figure was retrieved. — [mujoco_warp GitHub](https://github.com/google-deepmind/mujoco_warp); [MJWarp docs](https://mujoco.readthedocs.io/en/3.4.0/mjwarp/index.html); [PyPI](https://pypi.org/project/mujoco-warp/3.8.0.1/); [AMD ROCm docs](https://rocm.docs.amd.com/projects/mujoco-warp/en/docs-26.10/what-is-mujoco-warp.html)

**Brax**
- Maintenance mode: only `brax/training` is actively maintained as of 0.13.0. Users are pointed to MuJoCo Playground for environments and to MJX or MuJoCo Warp for physics. — [Brax README](https://raw.githubusercontent.com/google/brax/main/README.md); [Brax development status on PyPI mirror](https://simple-repository.app.cern.ch/project/brax)

**NVIDIA Isaac Sim and Isaac Lab**
- Current Isaac Sim requirements (docs referencing 6.0/6.1):
  - Minimum: Ubuntu 22.04/24.04 or **Windows 11**, a 4-core i7 7th-gen or Ryzen 5, **32 GB RAM**, a 50 GB SSD, and a **GeForce RTX 4080 with 16 GB VRAM**.
  - "Good" tier: RTX 5080 with 16 GB. "Ideal" tier: RTX PRO 6000 Blackwell with 48 GB.
  - Windows 10 is not supported. Some tutorials may not run below the minimum because of VRAM limits.
  - Source: [Isaac Sim requirements (latest)](https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html)
- Isaac Sim 5.0.0 docs also list 16 GB VRAM as the minimum. A forum post claims 8 GB VRAM is enough for 5.1. That claim is secondhand and contradicts the official docs. — [Isaac Sim 5.0 requirements](https://docs.isaacsim.omniverse.nvidia.com/5.0.0/installation/requirements.html); [NVIDIA forum](https://forums.developer.nvidia.com/t/is-8gb-vram-enough-for-basic-isaac-sim-5-1-usage/373600)
- **Isaac Lab 3.0**:
  - Integrates the **Newton** physics engine, which is open source and co-developed by Google DeepMind, Disney Research and NVIDIA.
  - The integration currently focuses on the **MuJoCo-Warp solver**.
  - It can run **without Isaac Sim (Kit-less)**, and it can switch between Newton, PhysX, Warp and MuJoCo backends.
  - The `isaaclab_newton` extension requires `mujoco` and `mujoco-warp`.
  - Sources: [Isaac Lab Newton integration](https://isaac-sim.github.io/IsaacLab/main/source/experimental-features/newton-physics-integration/index.html); [Isaac Lab 3.0 announcement](https://forums.developer.nvidia.com/t/nvidia-isaac-lab-3-0-now-available/387354); [Newton Physics](https://developer.nvidia.com/newton-physics)
- No Isaac Lab musculoskeletal or exoskeleton environments were found. — (search: [Isaac Lab ecosystem](https://docs.nvidia.com/isaaclab/isaac-lab/ecosystem))

**OpenSim, Moco and OpenSim Creator**
- The **OpenSim 4.6 beta** was announced on **18 May 2026**. It brings a new visualizer with media-creation tools, "several updates to the OpenSim API and Moco", and new Python packaging options. No final 4.6 release announcement was found. — [OpenSim announcement list](https://lists.simtk.org/archives/list/opensim-announcement@lists.simtk.org/thread/XEJBP3SRHV4LKUR657D6NQZ2VMU53H3F/); [What's New in OpenSim 4.6](https://opensimconfluence.atlassian.net/wiki/spaces/OpenSim/pages/1274118147/Whats+New+in+OpenSim+4.6)
- Moco features were folded into OpenSim 4.5. — [Moco-in-4.5 announcement](https://lists.simtk.org/archives/list/opensim-moco-announce@lists.simtk.org/thread/CUUAWUWIAAE5OBFTXRZQ3TGEFWTJJCF7/)
- **OpenSim Creator** (TU Delft Computational Biomechanics Lab) is a desktop GUI for building and simulating OpenSim models.
  - Latest release found: **0.7.2 (19 Feb 2026)**, after 0.7.1 (12 Jan 2026) and 0.7.0 (5 Jan 2026).
  - JOSS paper published 9 Jan 2026. Releases come every 1–2 months.
  - Sources: [OpenSim Creator gallery](https://www.opensimcreator.com/gallery/); [JOSS paper](https://joss.theoj.org/papers/10.21105/joss.08284); [Zenodo 0.7.0](https://zenodo.org/records/18172189); [GitHub](https://www.github.com/ComputationalBiomechanicsLab/opensim-creator)

**SCONE and Hyfydy (Geijtenbeek)**
- SCONE is open source (GPL) and can use OpenSim models. — [SCONE paper, Dynamic Walking 2020](https://www.seas.upenn.edu/~posa/DynamicWalking2020/564-904-1-RV.pdf)
- Hyfydy is described as aiming for "OpenSim-level accuracy at MuJoCo-like speed". This comes from a secondary article; no standalone Hyfydy paper or licence page was found. — [80.lv](https://80.lv/articles/neat-real-time-interaction-with-musculoskeletal-model)
- SconePy can run SCONE controllers and set actuator inputs for real-time control (Geijtenbeek on the SimTK forum). — [SimTK forum](https://simtk.org/plugins/phpBB/viewtopic.php?p=51393)
- A 2026 study used Hyfydy + SconePy with **ideal torque motors at the hip, knee and ankle** of a 21-DoF, 90-muscle model to train RL exoskeleton controllers. — [arXiv 2604.09431](https://arxiv.org/pdf/2604.09431)

**Genesis (Genesis World)**
- PyPI package `genesis-world`. Solvers: rigid body, **MPM, SPH, FEM, PBD and "stable fluid"**.
- Runs on Linux, macOS and **Windows**, on CPU and on NVIDIA, AMD or Apple GPUs. Python ≥3.10 and <3.14. v0.3.0 is dated 2025-08-05 (from a repo mirror).
- Sources: [Genesis README](https://raw.githubusercontent.com/Genesis-Embodied-AI/genesis-world/main/README.md); [repo mirror with release log](https://github.com/zbbsdsb/genesis)

**PyBullet**
- The last PyPI release seen is **3.2.7**, labelled "1 year ago" on a mirror with an unclear date. No 2025 or 2026 release was found. A 2025 survey lists its GPU acceleration as "partial". — [Cloudsmith PyPI mirror](https://cloudsmith.com/navigator/pypi/pybullet); [bullet3 releases](https://github.com/bulletphysics/bullet3/releases); [physics-cognition survey](https://arxiv.org/pdf/2503.21765)

**Webots**
- Fluids are modelled with a `Fluid` node (density, viscosity, stream velocity) plus per-solid `ImmersionProperties`, which give buoyancy (Archimedes), drag and viscous resistance. Drag reference area is "immersed area" or "xyz-projection". These details come from **secondary sources only**.
- A research paper notes that Webots' fluid node allows only a simple uniform stream and cannot represent complex flow fields.
- Sources: [CSDN blog](https://blog.csdn.net/gre_paul/article/details/112911283); [Lily-robot paper (core.ac.uk)](https://core.ac.uk/download/211995056.pdf)

### Inferences
- **Comparison table for the paper.** Rows are built from the findings above; "n.v." means not verified in this session.

| Tool (version, date) | Muscles | Tendons / cables | Fluid forces | Real-time on the team laptop | Swimming-capable | HW need | Licence | Maturity |
|---|---|---|---|---|---|---|---|---|
| MuJoCo 4.1.0 (1 Dec 2026); team on 3.14 | Yes (MyoSuite models) | Spatial tendons; pull-only cables and spools in 4.1.0 | Inertia-box (drag + viscous, no added mass) or ellipsoid (added mass, blunt/slender/angular drag, Kutta and Magnus lift) | Yes (CPU) | Yes, approximate ("flying and swimming" per docs) | CPU | n.v. | Stable, very active |
| MJX / MuJoCo Playground (2025) | Via MuJoCo models | Tendon wrapping extended to MJX in 4.1.0 | Fluid support in MJX n.v. | GPU batch training | n.v. | GPU (JAX) | n.v. | Active |
| MuJoCo Warp (beta) | Via MuJoCo models | Tendon/cable changes apply in 4.1.0 | n.v. | GPU batch | n.v. | NVIDIA GPU | n.v. | Beta |
| Isaac Sim 5.x/6.x | No native musculoskeletal models found | n.v. | n.v. | **No**: below 16 GB VRAM / 32 GB RAM minimum | n.v. | RTX 4080 16 GB+, 32 GB RAM | n.v. | Active |
| Isaac Lab 3.0 (Newton / MJWarp, Kit-less) | None found | Via MuJoCo-Warp solver | n.v. | Possibly (not verified) | n.v. | NVIDIA GPU | n.v. | New (3.0) |
| OpenSim 4.5.2 / 4.6 beta (May 2026) + Moco | Yes (Hill-type, DeGroote-Fregly) | Path actuators and wrapping | None native | Offline optimal control | Only via external fluid forces | CPU | n.v. | Stable; 4.6 in beta |
| OpenSim Creator 0.7.2 (Feb 2026) | Edits OpenSim models | — | — | GUI | — | CPU | n.v. | Active, releases every 1–2 months |
| SCONE + Hyfydy | Yes | Yes | n.v. | "Real-time interaction" claims | n.v. | CPU | SCONE GPL; Hyfydy n.v. | Active, used in 2026 exo RL |
| Genesis (genesis-world) | n.v. | n.v. | SPH / MPM / "stable fluid" solvers | n.v. | Possibly via SPH coupling (not validated) | CPU or GPU, Windows supported | n.v. | Young (v0.3 in 2025) |
| Brax | Via MJX | — | — | — | — | GPU | n.v. | Maintenance mode |
| PyBullet 3.2.7 | No | Limited | No | Yes | No | CPU | n.v. | Legacy; no recent release found |
| Webots | No | n.v. | Fluid node: buoyancy, drag, uniform stream | Yes | Simple only | CPU | n.v. | Details from secondary sources |

- **Adopt next (simulator side):**
  1. Upgrade sim D from 3.14 to 4.1.0 and model the 99 mm wrap as a multi-turn spool with a pull-only cable. Then re-check cable moment arms, because the 4.0.0 `sidesite` change can move tendon paths.
  2. Keep the `implicitfast` or `implicit` integrator for fluid stability.
  3. Use `fluidshape="ellipsoid"` on shank, foot and fin geoms; the inertia-box model has no added mass.
  4. Treat `fluidcoef` (default 0.5, 0.25, 1.5, 1, 1) as calibration parameters and randomise them in any RL training.
- With an RTX 4060 (8 GB), Isaac Sim stays ruled out. MuJoCo Warp and Isaac Lab 3 Kit-less are the plausible GPU routes. Whether they fit in 8 GB was not verified.
- Genesis is the only engine found with particle or grid fluid solvers. A fin-and-shank fluid coupling in Genesis would be a research project in its own right, not a drop-in.

### Gaps
- MuJoCo 3.14.0 release date and the full 3.14→4.1 diff (only the top ~100k characters of the changelog were read). Whether MJX and MJWarp implement the fluid model was not verified.
- Licences were not verified this session for MuJoCo, MJWarp, Isaac Lab, OpenSim, Hyfydy, Genesis and Webots. Check each repository's LICENSE file before citing.
- Drake and Simscape Multibody were **not researched** (no time or tool budget): status, fluid support and muscles are unknown.
- Gazebo Sim has a hydrodynamics page ([gazebosim.org](https://gazebosim.org/api/sim/9/theory_hydrodynamics.html)), but its content was not read.
- No quantitative MJWarp speed-up figure, and no 8 GB-VRAM feasibility statement for Isaac Lab 3 Kit-less, was found.
- The full content of OpenSim 4.6's "What's New" page (Moco changes) was not retrieved, and no final 4.6 release was confirmed.

---

## 2. Musculoskeletal models (MuJoCo and OpenSim): muscle counts, validation, licence

### Takeaway
MuJoCo-native musculoskeletal models now range from MyoLeg (80 muscle-tendon units, 28 DoF), through MyoLeg + MyoTorso (290 muscles) and MyoFullBody (416 muscles, 72 DoF), to MS-Human-700 (700 muscle-tendon units). Most are ported from OpenSim with MyoConverter. On the OpenSim side, Rajagopal 2016 (80 muscle-tendon units, 37 DoF) and its Lai-Arnold 2017 refinement are the standard gait models. Lai-Arnold is the one improved for deep knee flexion, which matters for the flutter kick.

### Cited Findings
- **MyoSuite** provides MuJoCo musculoskeletal environments behind a Gym API (L4DC 2022, PMLR 168). It supports "physiological alterations", including **exoskeleton assistance**: an elbow exoskeleton with an ideal actuator and two support segments, giving assistance as a percentage of biological joint torque. — [Caggiano et al. 2022, PMLR](https://proceedings.mlr.press/v168/caggiano22a.html); [MyoSuite on PyPI](https://pypi.org/project/myosuite)
- MyoSuite component counts:
  - **MyoLeg:** 80 muscle-tendon units, 28 DoF.
  - **MyoTorso:** 210 actuators, 18 DoF.
  - **MyoArm:** 27 DoF, 63 muscle-tendon units.
  - **MyoLeg + MyoTorso:** 290 muscles, the full-body, armless soccer model of MyoChallenge 2025.
  - Source: [MyoChallenge 2025 paper, arXiv 2605.15650](https://arxiv.org/html/2605.15650v1)
- **MyoSkeleton:** MyoSuite ships `myoskeleton.xml` with an examination tool. Its joint and muscle counts were not verified. — [myo_sim GitHub](https://github.com/MyoHub/myo_sim); [MyoSuite docs](https://docsearch.algolia.com/mcp/docs/repo/myohub/myosuite)
- **MyoFullBody** (MuscleMimic, EPFL, 2026): 123 joints (83 when finger muscles are disabled), 72 DoF, 416 muscles. — [MuscleMimic arXiv 2603.25544](https://arxiv.org/html/2603.25544v1); [EPFL blog](https://cnai.epfl.ch/mm-blog)
- **MyoConverter** converts OpenSim 4.x models to MuJoCo, optimising muscle kinematics (moment arms) and kinetics. O2MConverter covers OpenSim 3.x models but without those optimisations.
  - Errors in the source OpenSim model carry over.
  - MyoConverter was used to build the MyoSim models used by MyoSuite.
  - The precursor paper (Ikkala & Hämäläinen 2020) reported converted models running about **600× faster** than OpenSim, with near-identical results after minor activation corrections.
  - Sources: [MyoConverter docs](https://myoconverter.readthedocs.io/en/latest/); [GitHub](https://www.github.com/MyoHub/myoconverter); [arXiv 2006.10618](https://arxiv.org/abs/2006.10618)
- **KINESIS** (Simos, Chiappa, Mathis, EPFL; arXiv 2503.14637, v1 18 Mar 2025, v2 Feb 2026):
  - Model-free RL motion imitation on an **80-muscle, 20-DoF** lower-body MyoSuite model; v2 scales to **290 muscles**.
  - Trained on about 1.9 h (v1) or 1.8 h (v2) of motion capture. Muscle activity correlates with human EMG.
  - Code: github.com/amathislab/Kinesis.
  - Sources: [arXiv v2](https://arxiv.org/html/2503.14637v2); [arXiv v1](https://arxiv.org/html/2503.14637v1)
- **MS-Human-700** (Zuo et al., arXiv 2312.05473, BAAI):
  - 90 body segments, 206 joints, **700 muscle-tendon units**, in MuJoCo.
  - Variants: a walking model (700 actuators), a farmer-walk model with 2 × 5 kg dumbbells, and an 81-actuator hand-manipulation model.
  - Ships Gymnasium environments and DynSyn-SAC training code. Licence **Apache-2.0**.
  - Sources: [Hugging Face BAAI/MS-Human-700](https://huggingface.co/BAAI/MS-Human-700); [arXiv 2312.05473](https://arxiv.org/html/2312.05473v5)
- **LocoMuJoCo** (NeurIPS 2023 workshop, arXiv 2311.02496):
  - 12 environments and 27 tasks, including a torque-actuated skeleton and a musculoskeletal human (walking and running datasets).
  - JAX baselines: PPO, GAIL, AMP, DeepMimic.
  - A newer version (arXiv 2611.26293) couples MuJoCo CPU, MJX and MJWarp under one API, with 9 humanoids, 3 (musculo)skeletal models and 4 quadrupeds, and retargets AMASS and LAFAN1 data.
  - Sources: [arXiv 2311.02496](https://arxiv.org/html/2311.02496v2); [arXiv 2611.26293](https://arxiv.org/pdf/2611.26293); [README](https://raw.githubusercontent.com/robfiras/loco-mujoco/master/README.md)
- **OpenSim Rajagopal 2016:** 80 Hill-type muscle-tendon units in the lower limbs plus 17 torque actuators in the upper body, 37 DoF. Walking and running simulations take about 10 min on a desktop. Built from the Arnold 2010 lower-body and Hamner upper-body models. Free on SimTK. — [SimTK full_body](https://simtk.org/home/full_body); [Rajagopal 2016 PDF](https://swap.stanford.edu/was/20151211033644mp_/http://nmbl.stanford.edu/wp-content/uploads/Rajagopal2016.pdf)
- **OpenSim Lai-Arnold 2017** (Ann Biomed Eng): refines Rajagopal with a **wider knee-flexion range**, updated knee muscle paths and changed force properties for 11 muscles. It reproduces measured EMG better in pedalling, running and walking. — [Harvard Biewener lab listing](https://biewenerlab.oeb.harvard.edu/publications/why-are-antagonist-muscles-co-activated-my-simulation-musculoskeletal-model); [PMC5507211](https://pmc.ncbi.nlm.nih.gov/articles/PMC5507211)
- A Hamner-derived OpenSim model adapted to 33 DoF with **92 muscle-tendon units** (trunk and legs) appears in a 2020 Scientific Reports paper. — [PMC7573630](https://pmc.ncbi.nlm.nih.gov/articles/PMC7573630) (mapping from search snippet; moderate confidence)

### Inferences
- For an underwater flutter kick, the **Lai-Arnold** model, ported with MyoConverter, is the most defensible "real muscle" upgrade for both sim C and sim D. Flutter kicking relies on knee flexion and extension, and this model was refined specifically for a larger knee-flexion range.
- **MyoLeg (80 muscle-tendon units)** is the cheapest way to replace the torque-servo "muscle" in sim D. It loads in the same MuJoCo runtime, and the fluid ellipsoid model can be attached to its geoms (an inference: fluid acts per geom, so musculoskeletal meshes need ellipsoid-friendly collision geoms).
- MS-Human-700 and MyoFullBody are overkill for knee assistance on the laptop. They fit a "future work" line in the paper.

### Gaps
- gait2392 (believed to have 92 muscles, 23 DoF) and the Hamner 2010 running model were not confirmed from primary sources in this session.
- **DEP-RL** (Schumacher et al., ICLR 2023) was not verified this session.
- Validation metrics (EMG correlation coefficients) for MyoLeg and KINESIS were not extracted. Licences for MyoSuite, KINESIS, LocoMuJoCo code and the OpenSim models were not verified (the LocoMuJoCo *paper* is CC BY-NC-ND).
- No musculoskeletal model was found that has been validated in water or with swim fins.

---

## 3. Competitions as research platforms (MyoChallenge 2022–2025; osim-rl)

### Takeaway
MyoChallenge moved from hand dexterity (2022), to manipulation plus chase-tag locomotion (2023), to bionic humans with a prosthetic hand and a prosthetic leg (2024), to sports: table tennis and soccer (2025). The 2024 prosthetic-leg track is the closest to an assistive-device task. **No exoskeleton or swimming task** was found in any edition. Winning methods are hierarchical RL, imitation-learning priors (KINESIS), muscle synergies and curricula.

### Cited Findings
- **2022** (NeurIPS 2022, MyoHand), two tasks: die reorientation and Baoding balls.
  - Die, Phase 2 top three: IARAI-JKU, pkumarl, AL4Muscles.
  - Baoding: "stiff_fingers" first in both phases.
  - Sources: [MyoChallenge site](https://sites.google.com/view/myochallenge); [NeurIPS 2022 competition](https://neurips.cc/virtual/2022/competition/50098); [PMLR v220](https://proceedings.mlr.press/v220/caggiano23a)
- **2023:** manipulation ("relocate") and locomotion modelled on World Chase Tag (pursue or evade an opponent in 20 s rounds). Prize pool $20k. — [Announcement (Medium)](https://medium.com/@myosuite/announcing-myochallenge-23-844320113b51); [NeurIPS 2023 competition](https://neurips.cc/virtual/2023/competition/66584)
- **2024, "Physiological Dexterity and Agility in Bionic Humans":**
  - Locomotion track: walk across diverse terrain with **one musculoskeletal leg and one prosthetic leg**. Primary metric: average distance over 100 m; muscular effort is secondary.
  - 50+ teams, 290+ submissions. Winning approaches included imitation learning, muscle synergies and model-based RL.
  - Results paper in NeurIPS 2025 Datasets & Benchmarks.
  - Sources: [NeurIPS 2025 D&B paper](https://papers.neurips.cc/paper_files/paper/2025/hash/5a8f69523f9511a5706568c552de0ebb-Abstract-Datasets_and_Benchmarks_Track.html); [poster](https://cherylwang20.github.io/assets/pdf/MyoChallenge_NeurIPS2025_Poster.pdf)
- 2024 winners (from the poster only, not cross-checked):
  - Manipulation: Team Muscles Head (UCL).
  - Locomotion: **MSKBioDyn (KAIST)**.
  - Physiological award: LocoUSCD (UCSD).
  - Student award: LNSGroup (Tsinghua).
  - Source: [poster](https://cherylwang20.github.io/assets/pdf/MyoChallenge_NeurIPS2025_Poster.pdf)
- **2025, "Towards Human Athletic Intelligence":** 69 teams, 560+ submissions. — [arXiv 2605.15650](https://arxiv.org/html/2605.15650v1); [NeurIPS 2025 competition](https://neurips.cc/virtual/2025/competition/127726)
  - **Table tennis** (MyoArm + MyoTorso, 275-dim action space):
    1. **ActingAI**: Diff-Muscle, hierarchical RL based on differential flatness, with a ball-trajectory planner, a PPO low-level policy and a kinematics-based muscle controller. 64% success, effort 0.1306.
    2. BioSyn: muscle-synergy subnetworks and a weakness-aware curriculum. 60%.
    3. LNSGroup: physics trajectory priors, CrossQ, and a Gaussian-process forehand/backhand router. 61%, higher effort.
  - **Soccer penalty** (MyoLeg + MyoTorso, 290 muscles): **Servette MyoClub** won. It started from the **KINESIS** imitation policy, fine-tuned it to target-reaching and then kicking, and transferred it with behaviour cloning and RL fine-tuning. 32% success; it was the only team to beat the baseline.
  - The paper cites **MyoBack**, a back model with an integrated exoskeleton. Swimming is not mentioned.
  - Source: [arXiv 2605.15650](https://arxiv.org/html/2605.15650v1)
- **osim-rl (OpenSim-based, Stanford NMBL):**
  - NIPS 2017 "Learning to Run".
  - NeurIPS 2018 "AI for Prosthetics": agents follow a time-varying target velocity vector.
  - NeurIPS 2019 "Learn to Move – Walk Around".
  - Install instructions use Python 3.6.1, Anaconda and OpenSim.
  - Sources: [Learning to Run paper](https://arxiv.org/pdf/1804.00198); [AI for Prosthetics solutions](https://arxiv.org/abs/1902.02441v1); [osim-rl repo](https://github.com/uribalb/osim-rl); [stanfordnmbl/osim-rl summary](https://awesome.ecosyste.ms/projects/github.com%2Fstanfordnmbl%2Fosim-rl)
- One search summary claimed the 2019 version "added a prosthetic leg". That contradicts the naming, which puts the prosthesis in the 2018 "AI for Prosthetics" edition, and it is unverified. — [repo fork](https://github.com/hagrid67/osim-rl)

### Inferences
- osim-rl is **legacy** (Python 3.6 era, OpenSim-based). MyoSuite/MyoChallenge is the active platform.
- The 2025 soccer result shows that **imitation-pretrained musculoskeletal policies (KINESIS) are the strongest base for new leg tasks**. A kick-imitation policy fine-tuned in a fluid environment is a credible route to a simulated "diver" for sim D.
- The project can claim novelty: no MyoChallenge task has involved water or an exoskeleton.

### Gaps
- MyoChallenge 2023 winners were not retrieved (NeurIPS summary page not read).
- MyoChallenge 2025 winners were checked only in the arXiv paper, not on the official site.
- 2022 co-winner details are unconfirmed.

---

## 4. Exoskeleton-in-simulation frameworks and papers (2022–2026)

### Takeaway
Luo et al. 2024 (Nature) remains the reference for "train the exoskeleton controller entirely in simulation":
- 208-muscle model, three networks, about 8 h on one RTX 3090.
- Domain randomisation of exoskeleton properties and muscle strength.
- Controller fed only by thigh IMUs.
- 24.3% metabolic reduction in walking.

MyoAssist (MyoSuite ecosystem; 0.1 at ICORR 2025, 1.0 preprint August 2026) is the open framework for human-device simulation in MuJoCo. No published framework covers a **knee** exoskeleton **in water**.

### Cited Findings
- **Luo et al., Nature 630:353–359 (12 Jun 2024), DOI 10.1038/s41586-024-07382-4:**
  - Hip-exoskeleton controller learned in simulation, with no human experiments.
  - Metabolic reductions of **24.3% (walking), 13.1% (running) and 15.4% (stair climbing)**.
  - The authors hold related IP, and Su co-founded Picasso Intelligence.
  - Sources: [EurekAlert](https://www.eurekalert.org/news-releases/1047422); [NCSU news](https://engr.ncsu.edu/news/2024/06/14/ai-powered-simulation-training-improves-human-performance-in-robotic-exoskeletons/); [RePEc](https://ideas.repec.org/a/nat/nature/v630y2024i8016d10.1038_s41586-024-07382-4.html)
- Luo et al. methods ([PMC11344585](https://pmc.ncbi.nlm.nih.gov/articles/PMC11344585)):
  - **Model and training:** 170 cm / 72 kg model with **50 DoF and 208 Hill-type muscle-tendon units**, trained in PyTorch. The **physics engine is not named** in the Methods.
  - **Three networks:**
    - motion imitation, 256×256×50;
    - muscle coordination, 512×256×256×208;
    - exoskeleton control, 128×64×2.
  - **Training cost:** about **8 h on one RTX 3090**, about 3,500 iterations at about 8 s each.
  - **Human-device interface:** linear **bushings** (translational and torsional spring-dampers) connect the exoskeleton CAD model to the body.
  - **Domain randomisation:** exoskeleton mass, inertia, centre of mass, friction and observation latency, plus maximum isometric force of every lower-limb muscle.
  - **Deployment:**
    - inputs are one 9-axis IMU per thigh, giving joint angles and velocities over three time steps as a 16×1 input;
    - no gait-phase or activity classifier;
    - runs at 100 Hz, followed by a PD loop (kp = 50, kv = 14.14);
    - hardware is a Raspberry Pi 4 and a Teensy.
  - **Code:** only pseudocode is released ([GitHub](https://github.com/IntelligentRobotLearning/pseudocode_learning_in_simulation)).
- **Molinaro et al., Nature 635:337–344 (Nov 2024), DOI 10.1038/s41586-024-08157-7:**
  - "Task-agnostic" hip–knee exoskeleton control driven by a neural-network estimator of biological joint moments, running onboard.
  - Significantly reduced user energetics across 10 activities (walking, running, 25 lb lifting, lunging, and more).
  - Trained on a 28-task dataset.
  - Sources: [RePEc](https://ideas.repec.org/a/nat/nature/v635y2024i8038d10.1038_s41586-024-08157-7.html); [Georgia Tech news](https://coe.gatech.edu/news/2024/11/no-matter-task-new-exoskeleton-ai-controller-can-handle-it); [dataset page](https://epic.gatech.edu/task-agnostic-exoskeleton-control-via-biological-joint-moment-estimation-dataset)
- **MyoAssist 0.1** (ICORR 2025, Chicago): a MyoSuite sub-suite for musculoskeletal simulation with assistive devices (prostheses, exoskeletons). — [PubMed 40644077](https://pubmed.ncbi.nlm.nih.gov/40644077/)
- **MyoAssist 1.0** (bioRxiv, posted 26 Aug 2026, corresponding author Seungmoon Song, Northeastern) — [bioRxiv](https://www.biorxiv.org/content/10.64898/2026.08.25.746839v1.full); [GitHub neumovelab/myoassist](https://github.com/neumovelab/myoassist); [Zenodo 1.0.0](https://zenodo.org/records/22018931):
  - **Human models:** 80-muscle MyoLeg, a 26-muscle lower-limb model and a 416-muscle full-body model.
  - **Devices:** 15 models, including the Open-Source Leg prosthesis and a Univ. of Twente ankle exoskeleton.
  - **Attachment:** most exoskeletons are rigidly attached with joint torques; the Twente exoskeleton uses compliant spring-dampers.
  - **Control:** PPO (Stable-Baselines3) with optional symmetry, CMA-ES, a Song–Geyer reflex controller, and spline or impedance device controllers.
  - **Limits:** no quantitative experimental validation; **no knee exoskeleton and no fluid support** mentioned.
- MyoAssist-based studies:
  - **SMAT** (arXiv 2603.07618, Mar 2026): hip exoskeleton plus 26-muscle model, multi-agent RL. Reports **about 10.1% lower hip muscle activation** than no assistance, in simulation only. — [arXiv 2603.07618](https://arxiv.org/abs/2603.07618)
  - Unilateral muscle weakness with ankle-exoskeleton assistance for gait symmetry, multi-agent human + exoskeleton policies (arXiv 2602.18862, Feb 2026). — [arXiv 2602.18862](https://arxiv.org/html/2602.18862v1)
- **Joint-agnostic exoskeleton controllers via musculoskeletal motion imitation** (Choi, Park, Halilaj, Kang; arXiv 2604.09431, Apr 2026): Hyfydy + SconePy, ideal torque motors at **hip, knee and ankle**, a 21-DoF / 90-muscle model, healthy and impaired gait. — [arXiv 2604.09431](https://arxiv.org/pdf/2604.09431)
- **UniExo** (arXiv 2609.19690): multi-skill MyoLeg locomotion policies plus a co-adaptive controller for a CAD-modelled exoskeleton, in MuJoCo/MyoSuite. — [arXiv 2609.19690](https://arxiv.org/pdf/2609.19690)
- Earlier SCONE work: an 8-DoF exoskeleton simulated with a reflex controller tuned by CMA-ES (TU Delft thesis). — [TU Delft repository](https://repository.tudelft.nl/file/File_7bcf70f6-546f-4e44-bf53-167b02ec8b92)
- **Underwater assistance (non-exoskeleton):** "Towards Physical Underwater Robotic Assistance for Scuba Diver Movement in Confined Spaces" (arXiv 2610.01906) exists; its content was not read. — [arXiv 2610.01906](https://arxiv.org/pdf/2610.01906)

### Inferences
- **Luo's recipe maps directly onto sim D:** imitation network, muscle network and exoskeleton network, joined by bushing coupling, with domain randomisation. To make it underwater:
  1. add the MuJoCo ellipsoid fluid model;
  2. replace the treadmill gait reference with flutter-kick kinematics (Wu et al. or swim mocap);
  3. randomise `fluidcoef`, fluid density and added-mass-relevant geometry alongside exoskeleton mass, friction and latency.

  The 8 h on an RTX 3090 suggests days, not weeks, on an RTX 4060 Laptop. That is an inference, not measured.
- **MyoAssist 1.0** is the best codebase to fork. It already wires MyoLeg to devices with PPO and CMA-ES. A knee-exoskeleton device and a fluid environment would be new contributions.
- **Sim-to-real gaps reported:** Luo addresses them with domain randomisation and IMU-only inputs. MyoAssist 1.0 explicitly lacks quantitative validation. SMAT reports results in simulation only.

### Gaps
- Exact Molinaro 2024 Nature estimator error in N·m/kg (the NSF PAR PDF fetch failed).
- OpenSim/Moco-based exoskeleton optimisation papers from 2022–2026 (e.g. predictive Moco exoskeleton studies, exoskeleton + controller co-design) were **not researched**.
- Which physics engine Luo et al. used (not stated in Methods; possibly in the Supplementary Information).
- The Wu et al. T-RO paper's own simulation and model content was not read.

---

## 5. Swimming simulation (SWUM, CFD-coupled, MuJoCo swimmers, humans with fins)

### Takeaway
Human swimming simulation has been dominated by **SWUM** (Nakashima, Tokyo Tech): rigid-body chains with an unsteady fluid-force model, later extended to monofins and muscles. It has also been done with Lighthill-type fish-locomotion force models coupled to musculoskeletal models (Southampton, dolphin kick). Little was found on finned **flutter** kicking: a Cambridge-hosted paper states that finned-swimming joint torque and power data "are not readily available". No MuJoCo human-swimmer model was found.

### Cited Findings
- **SWUM (Nakashima et al.):**
  - Whole-body rigid-link swimmer with an unsteady fluid-force model (2007, J. Fluid Sci. Tech.).
  - Front-crawl analysis gave propulsive efficiency of about 0.2, with thrust from normal drag on the upper limb.
  - Extended to dive starts, multi-body interaction (synchronised swimming, water polo) and **monofin swimming**, where simulated and measured cycle-averaged velocity agreed within **10%**.
  - Dolphin-kick trunk-undulation optimisation also gave efficiency of about 0.2.
  - Latest version adds musculoskeletal simulation of per-muscle power (Tokyo Tech profile).
  - Sources: [J-STAGE JFST 2007](https://www.jstage.jst.go.jp/article/jfst/2/1/2_1_290/_article/-char/ja); [J Aero Aqua Bio-mechanisms 2010 (overview)](https://www.jstage.jst.go.jp/article/jabmech/1/1/1_1_11/_article/-char/en); [JBSE 5(4)](https://www.jstage.jst.go.jp/article/jbse/5/4/5_4_314/_article); [JBSE 5(4) p380](https://www.jstage.jst.go.jp/article/jbse/5/4/5_4_380/_article); [JBSE 4(1) dolphin kick](https://www.jstage.jst.go.jp/article/jbse/4/1/4_1_94/_article); [Tokyo Tech profile](https://www.titech.ac.jp/english/graduate_school/first_step/crawl.html)
  - Caveat: the mapping of individual claims to individual J-STAGE articles comes from search summaries.
- **Southampton (Phillips et al.):**
  - 2013 PhD thesis: a full musculoskeletal model of underwater undulatory swimming, coupled to a fish-locomotion fluid-force model.
  - 2020 paper: Lighthill's theory combined with musculoskeletal modelling to assess dolphin-kick propulsive efficiency.
  - Surrogate-model multi-objective optimisation of the dolphin kick.
  - An IMU and AnyBody conference paper on swim kinematics.
  - Sources: [Phillips thesis](https://eprints.soton.ac.uk/355978/1/C_Phillips_Thesis.pdf); [2020 paper](https://eprints.soton.ac.uk/449137/); [optimisation](https://eprints.soton.ac.uk/425803/1/Phillips_et_al_revision.pdf); [IMU/AnyBody](https://eprints.soton.ac.uk/373144/1/1-s2.0-S1877705814005281-main.pdf)
- **UCLA 2013 dissertation:** a multiphysics framework for animating human swimming, with a biomechanical body in simulated fluid. — [eScholarship](https://escholarship.org/uc/item/0j82f1vc)
- **Fins:**
  - A patent describes a mechanical "kick stroke simulator" for developing diving fins, because human kicks are hard to repeat. — [USPTO 5630775](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5630775)
  - A Cambridge-hosted paper states that finned-swimming joint torque and power data are not readily available. — [Cambridge core reader](https://www.cambridge.org/core/product/8A001ECC640016B6C9D238E2507E8497/core-reader)
- MuJoCo's own docs say its fluid approximations suffice for "flying and swimming" behaviours, but that coefficients must be tuned. — [MuJoCo fluid docs](https://mujoco.readthedocs.io/en/latest/computation/fluid.html)
- Genesis offers SPH and "stable fluid" solvers that could in principle be coupled to rigid bodies. — [Genesis README](https://raw.githubusercontent.com/Genesis-Embodied-AI/genesis-world/main/README.md)

### Inferences
- The SWUM monofin result (within 10% of measured velocity) is the best published accuracy benchmark for a cheap, non-CFD fluid model of human kicking. It is a sensible target for validating sim D's fluid model.
- Sim D (MuJoCo ellipsoid model on leg and fin geoms) is in the same model class as SWUM: quasi-steady drag and lift plus added mass. The paper can position it that way and cite SWUM as precedent.
- Fin torque and power data are scarce, so the project's own measured knee torques (or Wu et al.'s) are a contribution.

### Gaps
- No CFD-coupled (e.g. OpenFOAM or immersed-boundary) **human flutter-kick with fins** study was found within this tool budget.
- No MuJoCo or Gym human swimmer was found. The Gym "Swimmer" is a 3-link planar robot (not verified this session).
- SWUM availability and licence were not verified (historically distributed by the Nakashima lab).

---

## 6. Datasets (size, sensors, licence)

### Takeaway
The large land-gait datasets are useful priors for land walking, not for kicking:
- AddBiomechanics: 273 subjects, more than 70 h, more than 24 M frames.
- Camargo 2021: 22 subjects, with EMG.
- Scherpereel 2023: 12 subjects, 31 activities, CC BY 4.0.
- Reznick 2021: 10 subjects.
- OpenCap: smartphone-video pipeline; its marker enhancer was trained on 108 h from 336 subjects.

**No open underwater flutter-kick IMU or EMG dataset** was found.

### Cited Findings
- **AddBiomechanics Dataset 1.0** (Werling et al., ECCV 2024, arXiv 2406.18537): **273 subjects, more than 70 h** of motion and force-plate data, **more than 24 M frames**. Stanford describes it as aggregated from 15 studies. — [arXiv 2406.18537](https://arxiv.org/abs/2406.18537); [ECCV 2024](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/12349_ECCV_2024_paper.php); [Stanford news](https://humanperformance.stanford.edu/news/foundation-ai-model-is-transforming-analysis-of-walking-and-running-dynamics)
- **Camargo et al. 2021** (J Biomech):
  - **22 participants**; kinematics, kinetics and **EMG**.
  - Activities: variable-speed treadmill walking, variable-incline overground walking, variable-height stairs, and ramp and stair transitions.
  - Hosted on Mendeley Data in 3 parts.
  - Sources: [Mendeley part 1](https://data.mendeley.com/datasets/fcgm3chfff/2); [part 2](https://data.mendeley.com/datasets/k9kvm5tn3f); [part 3](https://data.mendeley.com/datasets/jj3r5f9pnf); [PMC8553836](https://pmc.ncbi.nlm.nih.gov/articles/PMC8553836)
- **Reznick et al. 2021** (Scientific Data, Oct 2021): **10 able-bodied participants**, walking at multiple inclines and speeds, running at multiple speeds, and sit-stand and walk-stair transitions. — [PMC8553836](https://pmc.ncbi.nlm.nih.gov/articles/PMC8553836)
- **Scherpereel, Molinaro, Inan, Shepherd 2023** (Scientific Data): **12 participants**, **20 non-cyclic and 11 cyclic activities**, kinematics, kinetics and EMG, **CC BY 4.0**. — [Georgia Tech repository](https://repository.gatech.edu/entities/publication/20860ffb-71fd-4049-a033-cd0ff308339e); [Sci Data s41597-023-02840-6](https://link.springer.com/10.1038/s41597-023-02840-6)
- **Molinaro 2024 Nature dataset** ("28 tasks", hip–knee exoskeleton). — [Georgia Tech dataset page](https://epic.gatech.edu/task-agnostic-exoskeleton-control-via-biological-joint-moment-estimation-dataset); [GT repository](https://repository.gatech.edu/entities/publication/a9341fbd-33c4-43e8-878d-a44cf9e99c75)
- **Molinaro et al. "Estimating human joint moments unifies exoskeleton control and reduces user effort"** dataset on Dryad. — [Dryad doi:10.5061/dryad.8kprr4xsv](https://datadryad.org/dataset/doi:10.5061/dryad.8kprr4xsv)
- **OpenCap** (Uhlrich et al., PLOS Comp Biol 19(10):e1011462, 2023):
  - Validated against marker motion capture and force plates.
  - In a 100-subject field study, analysis was about 25× faster than lab-based methods at under 1% of the cost.
  - Source: [PMC10586693](https://pmc.ncbi.nlm.nih.gov/articles/PMC10586693)
- OpenCap marker-enhancer follow-up:
  - The original enhancer was trained on **108 h from 336 subjects**, mostly treadmill gait.
  - It had a mean kinematic error of 5.3° on benchmark movements but **40.4°** on unseen movements.
  - Source: [PMC11275905](https://pmc.ncbi.nlm.nih.gov/articles/PMC11275905)
- **LocoMuJoCo** ships motion datasets: more than 22,000 samples per humanoid, plus AMASS and LAFAN1 retargeting. — [README](https://raw.githubusercontent.com/robfiras/loco-mujoco/master/README.md); [arXiv 2611.26293](https://arxiv.org/pdf/2611.26293)
- **Swimming:**
  - Southampton underwater fly-kick thesis data (doi:10.5258/SOTON/D2592) was restricted until 31 Dec 2024; the sensor type is unclear. — [Southampton ePrints](https://eprints.soton.ac.uk/477962/)
  - **SwimXYZ** is a large *synthetic* swimming dataset of videos with 2D and 3D joint annotations, with no IMU or EMG. — [arXiv 2310.04360](https://arxiv.org/html/2310.04360v1)
  - CADDY is an underwater stereo-vision dataset of diver gestures for human-robot interaction, not kinematics. — [arXiv 1807.04856](https://arxiv.org/pdf/1807.04856)

### Inferences
- Note a discrepancy: Molinaro et al. describe the Scherpereel/Georgia Tech data as **28 tasks**, while the repository lists 20 + 11 = **31 activities**. Cite the repository's count when describing the dataset itself.
- For the paper's "data" row: land datasets can pretrain gait-phase or moment estimators (for example, to check transfer to kicking), but any underwater claim needs the project's own data or Wu et al.'s. The lack of a public flutter-kick IMU/EMG dataset is a gap worth stating explicitly. Publishing one would be a contribution.

### Gaps
- Licences were not verified for AddBiomechanics, Camargo (Mendeley), Reznick, OpenCap data and Dryad.
- Hours of data in Camargo, Reznick and Scherpereel were not extracted.
- A 40-swimmer IMU dataset with 8 classes including "Kick" was mentioned in search output, but its URL and licence could not be pinned down.
- No open-water or scuba diver EMG dataset was found.

---

## 7. Learned models: gait phase, joint moments, EMG-to-torque, biomechanics foundation models

### Takeaway
Land-gait reference accuracies:
- **Gait-phase estimators:** about **2.7–5% RMSE of the gait cycle**.
- **Hip joint-moment estimators (TCN, Molinaro):** about **0.13–0.15 N·m/kg RMSE** without subject calibration.
- **EMG-driven CNNs:** below **0.1–0.14 N·m/kg**.
- **GaitDynamics** (Nature Biomedical Engineering, Jan 2026): a diffusion foundation model trained on AddBiomechanics.

None of these has been validated on underwater kicking.

### Cited Findings
- **Gait-phase estimation:**
  - Implicit-modelling estimator (arXiv 2506.15150, 2025): phase RMSE **2.729 ± 1.071%** on stable terrain and **3.215 ± 1.303%** across terrain transitions. — [arXiv 2506.15150](https://arxiv.org/html/2506.15150v1)
  - CNN hip-exoskeleton estimator: **4.37 ± 0.68%** RMSE, as cited in the same paper. — [arXiv 2506.15150](https://arxiv.org/html/2506.15150v1)
  - Multimodal-locomotion CNN: **5.04 ± 0.79%** without locomotion-mode information. — [PMC8488948](https://pmc.ncbi.nlm.nih.gov/articles/PMC8488948)
  - A sensor-fusion hip-exoskeleton model reported a timing error **below 29 ms**. — [IEEE 8941004](https://ieeexplore.ieee.org/document/8941004)
  - A post-stroke adaptive-exoskeleton study chose a **TCN** architecture; its phase RMSE was not retrieved. — [arXiv 2508.00691](https://arxiv.org/pdf/2508.00691)
- **Joint-moment estimation (Molinaro, Georgia Tech):**
  - Subject-independent TCN hip-moment estimator: **0.131 ± 0.018 N·m/kg (R² 0.880)** in steady-state walking and **0.152 ± 0.027 N·m/kg (R² 0.786)** during mode transitions. — [NSF PAR 10339661](https://par.nsf.gov/servlets/purl/10339661)
  - Deployed on a hip exoskeleton: **0.142 ± 0.021 N·m/kg, R² 0.840** across 35 conditions **without subject-specific calibration** (Molinaro et al., "Estimating human joint moments unifies exoskeleton control…"). — [Dryad](https://datadryad.org/dataset/doi:10.5061/dryad.8kprr4xsv)
  - Generalised moment-feature hip estimator (2024): exists. — [arXiv 2410.00462](https://arxiv.org/pdf/2410.00462)
- **EMG-to-torque:**
  - A CNN predicted hip torque from EMG across zero to high exoskeleton assistance with **RMSE < 0.096 N·m/kg** when trained on diverse assistance levels, versus **0.106–0.144 N·m/kg** without. — [PMC8595105 (Front. Neurorobotics 2021)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8595105)
  - A CNN-GRU-Attention model with transfer learning reached inter-subject **RMSE ≤ 0.14 N·m/kg** (2025). — [Front. Bioeng. Biotechnol. 2025](https://frontiersin.org/journals/bioengineering-and-biotechnology/articles/10.3389/fbioe.2025.1530950/pdf)
  - Knee torque in non-weight-bearing tasks (Schulte et al. 2022): a CNN beat an EMG-driven neuromusculoskeletal model and a hybrid for multi-day estimation. — [Front. Robot. AI 2022](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2022.869476/full)
  - Adding EMG to kinematic inputs cut joint-moment RMSE by **16.9% (hip)** and **30.4% (knee)** (2024). — [PMC11364170](https://pmc.ncbi.nlm.nih.gov/articles/PMC11364170)
- **GaitDynamics** (generative diffusion foundation model):
  - Trained on a subset of AddBiomechanics, with flexible input/output combinations for multiple gait tasks.
  - Generates a 1.5 s gait trial in under 1 s on a laptop, about **1000× faster** than existing methods.
  - Kept accuracy on people with knee osteoarthritis despite healthy-only training.
  - Code open-sourced (stanfordnmbl). Published in *Nature Biomedical Engineering*, Jan 2026, DOI 10.1038/s41551-025-01565-8.
  - Sources: [Stanford news](https://humanperformance.stanford.edu/news/foundation-ai-model-is-transforming-analysis-of-walking-and-running-dynamics); [preprint PMC11957236](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11957236/); [OpenSim announcement Apr 2025](https://lists.simtk.org/pipermail/opensim-announcement/2025-April/000190.html)
- **Sim-trained controllers that need no phase estimator:** Luo et al.'s network maps thigh-IMU history directly to exoskeleton commands, with no gait-phase or activity classifier. — [PMC11344585](https://pmc.ncbi.nlm.nih.gov/articles/PMC11344585)
- **Musculoskeletal policy models:**
  - KINESIS produces muscle activity that correlates with EMG. — [arXiv 2503.14637](https://arxiv.org/html/2503.14637v1)
  - MS-Human-700 ships DynSyn-SAC policies. — [Hugging Face](https://huggingface.co/BAAI/MS-Human-700)

### Inferences
- For a flutter kick, a periodic **phase estimator** from the knee or thigh IMU is the natural trigger. The land benchmark of about 3–5% phase RMSE is the accuracy band to report against. Kicking at about 1 Hz with fins may be easier (more sinusoidal) or harder (water drag damps the IMU signal); this is untested.
- The **Molinaro moment-estimator approach** (TCN, about 0.13–0.15 N·m/kg on land) could be trained on *simulated* underwater knee moments from sim D or C, which are ground-truth labels that cannot be measured in water. That is a concrete "learned model to adopt next".
- **GaitDynamics** covers walking and running only. Its value here is limited to land-validation of the musculoskeletal pipeline.
- **Adopt-next shortlist (all items):**
  1. Upgrade sim D to MuJoCo 4.1.0 (spools, pull-only cables).
  2. Swap the torque-servo muscle for MyoLeg, or Lai-Arnold via MyoConverter.
  3. Fork MyoAssist 1.0 and add a knee exoskeleton plus a fluid environment.
  4. Follow Luo et al.'s three-network RL recipe with domain randomisation of fluid coefficients.
  5. Train a TCN knee-moment or phase estimator on simulated kicks.
  6. Use the SWUM monofin accuracy (within 10% velocity) as a validation target.
  7. Optionally cite KINESIS as an imitation prior, as in the MyoChallenge 2025 soccer winner.

### Gaps
- The exact Molinaro 2024 *Nature* hip/knee moment RMSE was not retrieved (PDF fetch failed).
- The 0.131 N·m/kg figure maps to NSF PAR 10339661 by search association; confirm the title and venue before citing.
- No knee-specific, exoskeleton-specific EMG-to-torque RMSE in N·m/kg for 2024 was found.
- No learned model trained or tested on swimming or underwater kicking was found.
- GaitDynamics' quantitative accuracy (RMSE values) and author list were not extracted.
