"""Shared constants for the MuJoCo exoskeleton model. [PAPER] = Wu et al. T-RO 2025, [ASSUMED] = to be measured."""
import json
import os

import numpy as np
from scipy.interpolate import CubicSpline

HERE = os.path.dirname(os.path.abspath(__file__))
_DATA_PATH = os.path.join(HERE, "model_data.json")       # copy of ..\model_data.json so this folder works on its own
if not os.path.exists(_DATA_PATH):
    _DATA_PATH = os.path.join(HERE, "..", "model_data.json")
DATA = json.load(open(_DATA_PATH))

# --- diver -------------------------------------------------------------------------------------
BODY_MASS = 80.0               # kg, paper's reference mass for F_pk = 0.2 N*m/kg * 80 kg
THIGH_L, SHANK_L = 0.44, 0.44  # m (de Leva, 1.79 m)
HIP_Y = 0.09                   # m, half hip width
SWIM_SPEED = 0.457             # m/s [PAPER] average diving speed
RHO_WATER = 996.5              # kg/m^3 at ~27 C
VISC_WATER = 0.00085           # Pa*s

# --- exoskeleton -------------------------------------------------------------------------------
R_KNEE = 0.09901               # m, robotic moment arm [PAPER] = cable routing radius around the knee
R_PULLEY = 0.0435              # m [PAPER]
GEAR_RATIO = 6.0               # planetary reducer [PAPER]
TAU_RATED, TAU_PEAK = 8.0, 16.0  # N*m at the reducer output [PAPER]
OMEGA_NOLOAD = 78.0            # rad/s at the output [ASSUMED] (2x rated speed 312 W / 8 N*m)
J_ROTOR = 6.0e-5               # kg*m^2 BLDC rotor [ASSUMED] -> 36x reflected at the output
POS_BW_HZ = 41.0               # position-loop bandwidth [PAPER]
K_CABLE = 10_000.0             # N/m cable + cuff + soft tissue [ASSUMED]
C_CABLE = 10.0                 # N*s/m cable damping [ASSUMED]
BOWDEN_EFF = 0.80              # [ASSUMED]
F_PRETENSION = 10.0            # N spiral-spring pretension [ASSUMED]
SPRING_RATE = 0.02             # N*m/rad spiral-spring rate (near constant torque) [ASSUMED]
BATTERY_WH = 48.0 * 2.6        # [PAPER] 48 V, 2600 mAh
KM2 = 1.6                      # (N*m)^2/W motor constant at output, ~40 W copper loss at 8 N*m [ASSUMED]
P_IDLE = 3.0                   # W electronics [ASSUMED]

# continuum structure (Fig. 4): module pitch 13 mm -> 7.5 deg per hinge on a 99 mm arc
MODULE_PITCH = 0.013
N_MODULES = 20
S_LOADCELL = 0.10              # m distal of the knee along the shank cable line (Fig. 4e) [ASSUMED]
S_TERMINAL = 0.22              # m proximal of the knee: Bowden sheath terminal on the thigh cuff [ASSUMED]
CHAIN_LEN = MODULE_PITCH * N_MODULES   # 0.26 m

# controller [PAPER]
CTRL = dict(theta_min=45.0, theta_max=75.0, theta_slope=1.0, T_min=1.0, K_iter=30.0,
            p_st=10.0, p_pk=30.0, p_ed=55.0, F_pk=160.0, f_ctrl=200.0)

# --- digitised curves (Fig. 10) ------------------------------------------------------------------
PHI = np.array(DATA["phi"])


def periodic_spline(y):
    y = np.asarray(y, float).copy()
    y[-1] = y[0]
    return CubicSpline(PHI, y, bc_type="periodic")


KNEE = {k: periodic_spline(v) for k, v in DATA["knee"].items()}
TORQUE_PAPER = periodic_spline(DATA["torque_paper"])     # N*m/kg, assist on
QUAD = {k: periodic_spline(v) for k, v in DATA["quad"].items()}
CYCLE_T = DATA["cycleT"]
CONDS = ["no_exo", "assist_off", "assist_on"]
COND_LABEL = {"no_exo": "NO EXO", "assist_off": "ASSIST OFF (transparent)", "assist_on": "ASSIST ON"}

# hip trajectory [ASSUMED shape]; amplitudes scaled by the paper's Table III hip-ROM changes
HIP_AMP = {"no_exo": 14.0, "assist_off": 14.0 * (1 - 0.211), "assist_on": 14.0 * (1 - 0.473)}
HIP_MEAN = 4.0
HIP_PEAK_PHASE = {"no_exo": 30.0, "assist_off": 30.0, "assist_on": 35.0}   # later hip motion with assist


def x_free(theta_deg):
    """Pulley angle (deg) at which the cable is just taut for a knee angle (0 deg knee -> 0 deg pulley)."""
    return -(R_KNEE / R_PULLEY) * np.asarray(theta_deg)
