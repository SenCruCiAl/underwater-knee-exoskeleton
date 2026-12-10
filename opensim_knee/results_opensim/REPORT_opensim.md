# OpenSim Moco results: knee-extension module

Muscle-driven tracking simulations (OpenSim 4.5 + Moco, DeGroote-Fregly muscles, CasADi solver).
The exo cable force is prescribed from the paper (Fig. 10b), and no EMG is used as input.

## Solver fit
| Case | Converged | Knee RMSE (deg) | Reserve RMS (N·m) |
|---|---|---|---|
| no_exo | True | 1.58 | 0.02 |
| assist_off | True | 1.15 | 0.02 |
| assist_on | True | 0.80 | 0.01 |
| sweep_0 | True | 0.81 | 0.01 |
| sweep_80 | True | 0.80 | 0.01 |
| sweep_240 | True | 0.80 | 0.01 |
| sweep_320 | True | 0.80 | 0.01 |
| sweep_160 | True | 0.80 | 0.01 |
| adv_5 | True | 0.80 | 0.01 |
| adv_10 | True | 0.81 | 0.01 |
| adv_15 | True | 0.84 | 0.01 |

Exo cable moment arm in the model: 99.0–103.0 mm (paper benchtop 99.01 ± 2.99 mm).

## Assist-on vs no-exo (peak / average activation change)
| Muscle | OpenSim peak | OpenSim avg | Paper peak | Paper avg |
|---|---|---|---|---|
| Quadriceps | -0.8 % | -57.0 % | -20.9 ± 7.5 % * | -7.5 ± 13.1 %  |
| Rectus femoris | -7.9 % | -60.8 % | -28.8 ± 7.6 % * | -14.6 ± 13.6 %  |
| Vastus lateralis | +2.4 % | -54.4 % | -21.8 ± 13.4 %  | -7.0 ± 15.1 %  |
| Vastus medialis | +2.1 % | -55.2 % | -5.8 ± 10.6 %  | -2.0 ± 12.7 %  |
| Hamstrings | -35.5 % | -37.2 % | +7.1 ± 30.7 %  | +0.9 ± 18.0 %  |
| Gastrocnemius* | -38.5 % | -44.3 % | -20.9 ± 6.8 %  | -20.6 ± 5.3 % * |

## Assist-off vs no-exo (peak)
| Muscle | OpenSim | Paper |
|---|---|---|
| Quadriceps | +1.3 % | +37.9 ± 23.2 % |
| Rectus femoris | -1.9 % | +22.8 ± 22.0 % |
| Vastus lateralis | +2.9 % | +47.5 ± 27.6 % |
| Vastus medialis | +2.0 % | +63.2 ± 32.4 % |
| Hamstrings | -14.0 % | +22.1 ± 30.5 % |
| Gastrocnemius* | -20.4 % | -7.8 ± 10.9 % |

## Threshold study: assist force sweep
| F_pk (N) | Peak torque (N·m/kg) | Quad peak | Quad avg | Reserve RMS (N·m) |
|---|---|---|---|---|
| 0 | 0.013 | +3.2 % | -45.0 % | 0.01 |
| 80 | 0.103 | +1.4 % | -50.6 % | 0.01 |
| 160 | 0.205 | -0.8 % | -57.0 % | 0.01 |
| 240 | 0.308 | -2.9 % | -63.0 % | 0.01 |
| 320 | 0.411 | -5.2 % | -69.0 % | 0.01 |

## Where the quadriceps peak sits
* Strike-phase peak (8-50 %): no exo 1.00 -> assist on 0.42 (-57.6 %).
* Flexion-to-extension reversal (MKF, 92-8 %): no exo 0.83 -> assist on 0.99.
  At the reversal the quadriceps has to stop the fin plus its entrained water. The paper's profile gives only ~0.04 N·m/kg there, so the overall peak moves to the reversal.

## Exo effect at identical (assist-on) kinematics, relative to cable force = 0
| Case | Strike peak | Reversal peak | Average |
|---|---|---|---|
| 0 N | +0.0 % | +0.0 % | +0.0 % |
| 80 N | -13.7 % | -1.8 % | -10.2 % |
| 160 N (paper) | -29.3 % | -3.9 % | -21.8 % |
| 240 N | -44.7 % | -5.9 % | -32.9 % |
| 320 N | -60.6 % | -8.1 % | -43.6 % |
| 160 N, onset 5 % earlier | -21.2 % | -7.9 % | -21.0 % |
| 160 N, onset 10 % earlier | -11.1 % | -12.8 % | -18.7 % |
| 160 N, onset 15 % earlier | -3.5 % | -15.4 % | -15.5 % |

\* Only the knee-flexor role of the gastrocnemius is modeled (ankle fixed), so its change is not comparable to the paper.
Each condition tracks its own measured knee trajectory, so kinematic adaptation is included and gait changes at the hip and ankle are not.
Open `model_*.osim` in the OpenSim GUI and load `solution_*.sto` (File > Load Motion) to animate.