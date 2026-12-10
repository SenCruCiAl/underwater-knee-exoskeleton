"""
Knee-extension module of an underwater scuba exoskeleton: pre-CAD digital-twin simulation.

Reference: Wu X, Xu M, Zhou Z, et al. "An Underwater Exoskeleton for Scuba Diving: Reducing Air
Consumption and Muscle Activation Through Knee Assistance", IEEE T-RO 41:6364-6381 (2025),
doi:10.1109/TRO.2025.3621405.

Pipeline:
  1. Paper data: kinematics, exo torque, EMG (digitized from Fig. 10) and statistics (Tables II/III).
  2. Plant: 1-DOF knee (shank + foot + fin) in water, with inertia, added mass and quadratic drag.
  3. Muscle: lumped Hill-type quadriceps (force-length, force-velocity, moment arm), EMG-driven.
  4. Exoskeleton: the paper's controller (PD-point slope trigger, Eq. 1-4, 200 Hz), a 41 Hz motor
     loop, a clutch-spring pulley (R = 43.5 mm), a Bowden cable and a robotic moment arm of 99.01 mm.
  5. Validation: predicted assist-on quadriceps activation vs. Table II and Fig. 10(c).
  6. Threshold studies for a future controller: torque dose-response, EMG-onset threshold, and
     robustness of the knee-angle trigger.

Everything marked [ASSUMPTION] is not in the paper and should be replaced with measured values.
Run:  python knee_exo_sim.py   ->  results/ (figures, results.json, REPORT.md, knee_module.gif)
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import CubicSpline

OUT = "results"
os.makedirs(OUT, exist_ok=True)
RNG = np.random.default_rng(7)
PHI = np.linspace(0, 100, 1001)          # kick-cycle phase grid (%) ; 0 % = max knee flexion (MKF)

# ============================================================================================
# 1. PAPER DATA
# ============================================================================================
PAPER = dict(
    body_mass_kg=80.0,                   # fixed mass used for Fpk (0.2 N*m/kg x 80 kg), Sec. II-E
    moment_arm_m=0.09901,                # robotic moment arm, benchtop mean (SD 2.99 mm), Fig. 6
    pulley_radius_m=0.0435,
    motor_rated_Nm=8.0, motor_peak_Nm=16.0, motor_rated_W=312.0, gear=6,
    ctrl_hz=200, bandwidth_hz=41.0,
    theta_min=45.0, theta_max=75.0, theta_slope=1.0, T_min=1.0,   # PD trigger, Sec. II-E
    p_st=10.0, p_pk=30.0, p_ed=55.0,     # key points in control-cycle phase (%)
    K_iter=30.0,                         # N/deg
    F_pk=160.0, F_st=16.0, F_ed=16.0,    # N
    cycle_time_all=2.183, speed_all=0.457,
    # Table III (% change, mean +/- SEM): assist-on vs no-exo
    kin_on_vs_noexo=dict(cycle_time=(9.1, 5.6), speed=(0.8, 3.7), hip_rom=(-47.3, 5.3),
                         knee_rom=(-23.7, 6.8), ankle_rom=(7.9, 8.7)),
    kin_off_vs_noexo=dict(cycle_time=(-1.8, 3.8), knee_rom=(-14.0, 4.9)),
    net_air_cost_on_vs_noexo=(-22.7, 10.0), net_air_cost_on_vs_off=(-22.8, 5.3),
)

# Table II: % change, mean +/- SEM, n = 5.  (* = significant, p < 0.05)
TABLE_II = {
    "Quadriceps":      dict(peak_off=(37.9, 23.2), avg_off=(46.6, 24.4), peak_on=(-20.9, 7.5, "*"),
                            avg_on=(-7.5, 13.1), peak_on_vs_off=(-38.5, 7.7, "*"), avg_on_vs_off=(-33.7, 7.6, "*")),
    "Rectus femoris":  dict(peak_off=(22.8, 22.0), avg_off=(34.8, 25.1), peak_on=(-28.8, 7.6, "*"),
                            avg_on=(-14.6, 13.6), peak_on_vs_off=(-38.6, 7.0, "*"), avg_on_vs_off=(-33.9, 5.9)),
    "Vastus lateralis": dict(peak_off=(47.5, 27.6), avg_off=(47.8, 27.3), peak_on=(-21.8, 13.4),
                            avg_on=(-7.0, 15.1), peak_on_vs_off=(-40.8, 12.2, "*"), avg_on_vs_off=(-31.9, 11.7)),
    "Vastus medialis": dict(peak_off=(63.2, 32.4), avg_off=(58.9, 28.1), peak_on=(-5.8, 10.6),
                            avg_on=(-2.0, 12.7), peak_on_vs_off=(-36.8, 8.3, "*"), avg_on_vs_off=(-34.4, 7.5, "*")),
    "Hamstrings":      dict(peak_on=(7.1, 30.7), avg_on=(0.9, 18.0)),
    "Gastrocnemius":   dict(peak_on=(-20.9, 6.8), avg_on=(-20.6, 5.3, "*")),
    "Soleus":          dict(peak_on=(-26.0, 3.7), avg_on=(-15.6, 4.9, "*")),
}

# Digitized from Fig. 10 (group mean curves, right leg). Knee angle in deg (0 = full extension).
_KNEE = {
    "no_exo": [(0, 68), (5, 65), (10, 59), (15, 51), (20, 42), (25, 32), (30, 23), (35, 15), (40, 8), (45, 3),
               (50, 0), (55, -1), (60, 2), (65, 8), (70, 16), (75, 26), (80, 38), (85, 49), (90, 58), (95, 65), (100, 68)],
    "assist_on": [(0, 63), (5, 59), (10, 54), (15, 48), (20, 41), (25, 33), (30, 25), (35, 19), (40, 15), (45, 12),
                  (50, 10), (55, 10), (60, 11), (65, 13), (70, 17), (75, 22), (80, 30), (85, 39), (90, 48), (95, 56), (100, 63)],
    "assist_off": [(0, 70), (5, 69), (10, 66), (15, 61), (20, 53), (25, 43), (30, 33), (35, 25), (40, 18), (45, 13),
                   (50, 10), (55, 10), (60, 12), (65, 17), (70, 25), (75, 34), (80, 44), (85, 53), (90, 61), (95, 67), (100, 70)],
}
# Quadriceps activation (EMG envelope normalized as in the paper), Fig. 10(c)
_QUAD = {
    "no_exo": [(0, .27), (5, .36), (10, .45), (15, .53), (18, .57), (20, .56), (25, .49), (30, .40), (35, .29), (40, .23),
               (45, .21), (50, .17), (55, .12), (60, .10), (65, .09), (70, .08), (75, .08), (80, .08), (85, .09), (90, .13),
               (95, .19), (100, .27)],
    "assist_on": [(0, .16), (5, .22), (10, .29), (15, .38), (20, .43), (23, .45), (25, .44), (30, .40), (35, .33), (40, .26),
                  (45, .21), (50, .16), (55, .11), (60, .08), (65, .08), (70, .08), (75, .07), (80, .07), (85, .08), (90, .10),
                  (95, .13), (100, .16)],
    "assist_off": [(0, .42), (5, .52), (10, .66), (15, .77), (20, .75), (25, .65), (30, .50), (35, .35), (40, .28), (45, .23),
                   (50, .18), (55, .13), (60, .10), (65, .09), (70, .09), (75, .09), (80, .10), (85, .14), (90, .22), (95, .31),
                   (100, .42)],
}
# Gastrocnemius activation, Fig. 10(d) (reference only; the knee module does not model the ankle)
_GAST = {
    "no_exo": [(0, .08), (5, .05), (10, .05), (20, .055), (30, .05), (35, .07), (40, .12), (45, .20), (50, .28), (55, .33),
               (60, .37), (65, .38), (70, .39), (75, .38), (80, .40), (85, .34), (90, .25), (95, .15), (100, .08)],
    "assist_on": [(0, .16), (5, .10), (10, .06), (20, .07), (30, .07), (40, .07), (45, .08), (50, .10), (55, .15), (60, .20),
                  (65, .25), (70, .30), (75, .32), (80, .32), (85, .29), (90, .24), (95, .20), (100, .16)],
}
# Exoskeleton torque (N*m/kg), Fig. 10(b)
_TORQUE = {
    "assist_on": [(0, .04), (3, .06), (6, .10), (9, .15), (12, .18), (15, .195), (18, .205), (21, .20), (24, .18), (27, .14),
                  (30, .10), (33, .06), (36, .03), (40, .012), (45, .006), (50, .005), (60, .006), (70, .01), (80, .015),
                  (90, .02), (95, .025), (100, .04)],
    "assist_off": [(0, .02), (20, .012), (40, .005), (50, .004), (70, .01), (90, .018), (100, .02)],
}


def periodic(pts):
    x, y = np.array(pts, float).T
    return CubicSpline(x, y, bc_type="periodic")


KNEE = {k: periodic(v) for k, v in _KNEE.items()}
QUAD = {k: periodic(v) for k, v in _QUAD.items()}
GAST = {k: periodic(v) for k, v in _GAST.items()}
TORQ = {k: periodic(v) for k, v in _TORQUE.items()}

# Cycle time per condition, solved from the 18-trial mean (2.183 s) and Table III ratios.
_T_NO = PAPER["cycle_time_all"] * 3 / (1 + (1 - 0.018) + 1.091)
CYCLE_T = {"no_exo": _T_NO, "assist_off": _T_NO * (1 - 0.018), "assist_on": _T_NO * 1.091}

# ============================================================================================
# 2. LEG + WATER PLANT  [ASSUMPTION: anthropometry from Winter/de Leva tables, typical fin]
# ============================================================================================
M = PAPER["body_mass_kg"]
H = 1.79
RHO = 996.5                              # water density at ~27 C (pool temperature in the paper)
LEG = dict(
    L_shank=0.246 * H, d_shank=0.10, Cd_shank=1.0,
    m_shank=0.0465 * M, m_foot=0.0145 * M, m_fin=0.9,
    fin_start=0.10, fin_len=0.50, fin_width=0.19, Cd_fin=1.1,
    exo_leg_mass=1.4, exo_leg_area=0.012,   # leg-worn parts per leg (<1/3 of 9 kg shared by 2 legs)
)


def kin(cond, phi=PHI):
    """Knee angle, angular velocity and acceleration (rad, rad/s, rad/s^2) over the kick cycle."""
    s, T = KNEE[cond], CYCLE_T[cond]
    k = 100.0 / T
    return (np.radians(s(phi)), np.radians(s(phi, 1)) * k, np.radians(s(phi, 2)) * k * k)


def hydro_knee_moment(cond, with_exo_parts=False):
    """Knee-extension moment (N*m) needed to move shank + foot + fin through water.

    Only relative knee rotation is modeled (thigh treated as fixed, fin in line with the shank).
    Positive = extensor moment needed.
    """
    th, om, al = kin(cond)
    Ls = LEG["L_shank"]
    r_s = np.linspace(0, Ls, 60)
    r_f = np.linspace(Ls + LEG["fin_start"], Ls + LEG["fin_start"] + LEG["fin_len"], 60)
    dr_s, dr_f = r_s[1] - r_s[0], r_f[1] - r_f[0]
    # drag moment coefficient: sum 0.5 rho Cd w r^3 dr
    Cdrag = (0.5 * RHO * LEG["Cd_shank"] * LEG["d_shank"] * np.sum(r_s ** 3) * dr_s
             + 0.5 * RHO * LEG["Cd_fin"] * LEG["fin_width"] * np.sum(r_f ** 3) * dr_f)
    # rigid inertia about the knee + added mass (cylinder: rho*pi*R^2, flat plate: rho*pi*(b/2)^2)
    I = (LEG["m_shank"] * (0.433 * Ls) ** 2 + LEG["m_shank"] * (0.302 * Ls) ** 2
         + LEG["m_foot"] * (Ls + 0.05) ** 2 + LEG["m_fin"] * (Ls + 0.35) ** 2)
    I_add = (RHO * np.pi * (LEG["d_shank"] / 2) ** 2 * np.sum(r_s ** 2) * dr_s
             + RHO * np.pi * (LEG["fin_width"] / 2) ** 2 * np.sum(r_f ** 2) * dr_f)
    if with_exo_parts:
        I += LEG["exo_leg_mass"] * (0.5 * Ls) ** 2
        I_add += 0  # cuffs are thin; added mass neglected
        Cdrag += 0.5 * RHO * 1.2 * LEG["exo_leg_area"] / 0.2 * np.sum(r_s[r_s > 0.1] ** 3) * dr_s * 0.2 / Ls
    M_req = -(I + I_add) * al - Cdrag * om * np.abs(om)
    return M_req, dict(I_rigid=I, I_added=I_add, C_drag=Cdrag)


# ============================================================================================
# 3. QUADRICEPS MUSCLE MODEL  [ASSUMPTION: lumped OpenSim gait2392 values]
# ============================================================================================
QUAD_FMAX = 1169 + 1871 + 1294 + 1365   # RF + VL + VM + VI max isometric force (N)
L_OPT, THETA_OPT = 0.09, np.radians(60)
VMAX = 10 * L_OPT
TENDON_SHARE = 0.5                       # fraction of MTU excursion taken by fibres


def r_quad(th):                          # patellar-tendon moment arm (m), th in rad
    return 0.047 - 4e-6 * (np.degrees(th) - 25) ** 2


def f_length(th):
    l = 1 + TENDON_SHARE * r_quad(th) * (th - THETA_OPT) / L_OPT
    return np.exp(-((l - 1) / 0.45) ** 2)


def f_velocity(th, om):
    v = TENDON_SHARE * r_quad(th) * (-om) / VMAX      # >0 shortening (knee extending)
    return np.where(v >= 0, (1 - v) / (1 + v / 0.25), 1 + 0.5 * (-v) / (-v + 0.1))


def moment_capacity(cond):
    """N*m produced per unit activation, at that condition's kinematics."""
    th, om, _ = kin(cond)
    return QUAD_FMAX * f_length(th) * f_velocity(th, om) * r_quad(th)


def calibrate_gain():
    """EMG->%MVC gain G so the EMG-driven quad moment matches the hydrodynamic demand (no-exo, strike phase)."""
    cap = moment_capacity("no_exo")
    u = QUAD["no_exo"](PHI)
    M_h, _ = hydro_knee_moment("no_exo")
    strike = PHI <= 50
    x, y = (u * cap)[strike], np.clip(M_h, 0, None)[strike]
    return float(np.dot(x, y) / np.dot(x, x))


G = calibrate_gain()                      # activation (paper units) -> fraction of MVC
M_DEMAND = QUAD["no_exo"](PHI) * G * moment_capacity("no_exo")   # knee-extensor demand, N*m
U_FLOOR = 0.06                            # lowest envelope seen in Fig. 10(c) (baseline/co-contraction)


def predict_activation(tau_exo_Nm, cond="assist_on", eta=1.0, demand_scale=1.0, tau_oppose=None):
    """Quadriceps activation (paper units) when exo torque tau_exo is shared with the muscle.

    eta = effective transfer ratio (fraction of exo torque that offloads the quadriceps).
    Returns activation and a mask where the exo over-assists (activation clipped at the floor).
    """
    need = demand_scale * M_DEMAND - eta * tau_exo_Nm
    if tau_oppose is not None:
        need = need + tau_oppose
    u = need / (G * moment_capacity(cond))
    over = u < U_FLOOR
    return np.maximum(u, U_FLOOR), over


def peak_avg(u):
    return float(u.max()), float(u.mean())


# ============================================================================================
# 4. EXOSKELETON CONTROLLER + ACTUATOR SIMULATION (paper Sec. II-E)
# ============================================================================================
ACT = dict(
    k_cable=10_000.0,       # [ASSUMPTION] Bowden + cuff + soft-tissue series stiffness (N/m)
    F_pre=10.0,             # [ASSUMPTION] torsion-spring pretension (N), matches ~0.01 N*m/kg assist-off torque
    bowden_eff=0.80,        # [ASSUMPTION] capstan efficiency of the Bowden sheath
    zeta=0.8, noise_deg=0.3,
    cycle_cv=0.06, amp_cv=0.04,   # [ASSUMPTION] within-diver kick variability
)
R_P, R_K = PAPER["pulley_radius_m"], PAPER["moment_arm_m"]
DEG_PER_KNEE_DEG = R_K / R_P             # pulley deg needed per knee deg to keep the cable taut


def x_free(theta_deg):
    """Pulley angle (deg) at which the cable is just taut for a knee angle (flexion lengthens the path)."""
    return -DEG_PER_KNEE_DEG * theta_deg


def make_knee_signal(n_cycles, cond="assist_on", dt=1 / 200, rng=RNG, noise=None):
    """Synthetic IMU knee angle: the paper's mean trajectory with kick-to-kick variability."""
    T0 = CYCLE_T[cond]
    Ts = T0 * (1 + ACT["cycle_cv"] * rng.standard_normal(n_cycles))
    As = 1 + ACT["amp_cv"] * rng.standard_normal(n_cycles + 1)
    mean = KNEE[cond](PHI).mean()
    t_mkf = np.concatenate([[0], np.cumsum(Ts)])
    t = np.arange(0, t_mkf[-1], dt)
    idx = np.clip(np.searchsorted(t_mkf, t, side="right") - 1, 0, n_cycles - 1)
    ph = (t - t_mkf[idx]) / Ts[idx]
    A = As[idx] * (1 - ph) + As[idx + 1] * ph
    theta = mean + A * (KNEE[cond](ph * 100) - mean)
    sig = noise if noise is not None else ACT["noise_deg"]
    return t, theta, theta + sig * rng.standard_normal(t.size), t_mkf, Ts


class KneeExoController:
    """Paper controller: PD-point slope trigger, Eq. (1)-(4), motor-position profile, force iteration."""

    def __init__(self, F_pk=PAPER["F_pk"], F_st=None, F_ed=None, key=(PAPER["p_st"], PAPER["p_pk"], PAPER["p_ed"]),
                 th_min=PAPER["theta_min"], th_max=PAPER["theta_max"], th_slope=PAPER["theta_slope"], T_min=PAPER["T_min"],
                 K=PAPER["K_iter"]):
        self.F_tgt = np.array([F_st if F_st is not None else 0.1 * F_pk, F_pk, F_ed if F_ed is not None else 0.1 * F_pk])
        self.p_key = np.array(key, float)
        self.th_min, self.th_max, self.th_slope, self.T_min, self.K = th_min, th_max, th_slope, T_min, K
        # initial key-point motor positions: taut at the expected knee angle minus 5 deg of slack
        exp_theta = KNEE["assist_on"]((self.p_key - 10) % 100)
        self.P_key = x_free(exp_theta) - 5.0
        self.P0 = x_free(80.0)                          # baseline: slack for knee angles up to 80 deg
        self.T_est, self.t_start, self.started = 2.2, -10.0, False
        self.hist = []                                  # (theta) last samples
        self.F_samples = [None, None, None]
        self.updated = True
        self.log_iter = []

    def _update_keys(self):
        if all(f is not None for f in self.F_samples):
            err = self.F_tgt - np.array(self.F_samples)
            # Eq. (4); sign flipped because here a larger P spools more cable (more force)
            self.P_key = self.P_key + err / self.K
            self.log_iter.append(list(self.F_samples))
        self.F_samples = [None, None, None]
        self.updated = True

    def step(self, t, theta_meas, F_meas):
        self.hist = (self.hist + [theta_meas])[-3:]
        trig = False
        if len(self.hist) == 3:
            d = self.hist[2] - self.hist[0]
            if (self.th_min < theta_meas < self.th_max and 0 < d < self.th_slope
                    and (t - self.t_start) > self.T_min):
                trig = True
        if trig:
            if not self.updated:
                self._update_keys()
            if self.started:
                Ti = t - self.t_start
                self.T_est = 2 / 3 * self.T_est + 1 / 3 * Ti      # Eq. (1)
            self.t_start, self.started, self.updated = t, True, False
        p = (t - self.t_start) / self.T_est * 100 if self.started else 999   # Eq. (2)
        # record force at key points
        for j, pk in enumerate(self.p_key):
            if self.F_samples[j] is None and p >= pk and p < pk + 5:
                self.F_samples[j] = F_meas
        if not self.updated and p >= self.p_key[2]:
            self._update_keys()
        return self.motor_profile(p), p, trig

    def motor_profile(self, p):                          # Eq. (3)
        (ps, pp, pe), (Ps, Pp, Pe), P0 = self.p_key, self.P_key, self.P0
        if p < ps:
            return P0 + (Ps - P0) * p / ps
        if p < pp:
            return Ps + (Pp - Ps) * (p - ps) / (pp - ps)
        if p < pe:
            return Pp + (Pe - Pp) * (p - pp) / (pe - pp)
        if p < pe + 5:
            return Pe + (P0 - Pe) * (p - pe) / 5
        return P0


def run_exo(n_cycles=60, ctrl=None, cond="assist_on", noise=None, rng=None):
    """Closed-loop run. Returns time series and the phase-normalized torque of the last 20 kicks."""
    rng = rng if rng is not None else np.random.default_rng(11)
    ctrl = ctrl or KneeExoController()
    dt, sub = 1 / PAPER["ctrl_hz"], 5
    t, th_true, th_meas, t_mkf, Ts = make_knee_signal(n_cycles, cond, dt, rng, noise)
    wn = 2 * np.pi * PAPER["bandwidth_hz"] / 1.2      # 2nd-order loop whose -3 dB point is ~41 Hz
    P, Pd = ctrl.P0, 0.0
    F = ACT["F_pre"]
    rec = {k: np.zeros(t.size) for k in ("P_cmd", "P", "F", "phase", "trig", "motor_Nm", "pulley_rad_s")}
    for i, ti in enumerate(t):
        P_cmd, p, trig = ctrl.step(ti, th_meas[i], F)
        h = dt / sub
        for _ in range(sub):
            Pdd = wn * wn * (P_cmd - P) - 2 * ACT["zeta"] * wn * Pd
            Pd += Pdd * h
            P += Pd * h
        stretch = np.radians(P - x_free(th_true[i])) * R_P
        F = ACT["F_pre"] + ACT["k_cable"] * max(0.0, stretch)
        rec["P_cmd"][i], rec["P"][i], rec["F"][i], rec["phase"][i], rec["trig"][i] = P_cmd, P, F, min(p, 150), trig
        rec["motor_Nm"][i] = F / ACT["bowden_eff"] * R_P
        rec["pulley_rad_s"][i] = np.radians(Pd)
    tau = rec["F"] * R_K
    # phase-normalize over the true kick cycles (MKF to MKF) like the paper; last 20 kicks
    profiles = []
    for c in range(max(0, n_cycles - 20), n_cycles):
        m = (t >= t_mkf[c]) & (t < t_mkf[c + 1])
        ph = (t[m] - t_mkf[c]) / Ts[c] * 100
        profiles.append(np.interp(PHI, ph, tau[m], period=100))
    return dict(t=t, theta=th_true, theta_meas=th_meas, t_mkf=t_mkf, Ts=Ts, tau=tau, ctrl=ctrl,
                tau_profile=np.mean(profiles, axis=0), tau_profile_sd=np.std(profiles, axis=0), **rec)


# ============================================================================================
# 5. RUN: VALIDATION
# ============================================================================================
def pct(a, b):
    return 100 * (a - b) / b


print("Running baseline simulation (paper parameters)...")
base = run_exo(60)
tau_on = base["tau_profile"]

u_no_pk, u_no_avg = peak_avg(QUAD["no_exo"](PHI))
# Fit eta so the predicted peak reduction equals Table II (-20.9 %). Everything else is a prediction.
etas = np.linspace(0.2, 3.0, 281)
red = [pct(predict_activation(tau_on, eta=e)[0].max(), u_no_pk) for e in etas]
ETA = float(np.interp(-20.9, red[::-1], etas[::-1]))
u_on_pred, over_on = predict_activation(tau_on, eta=ETA)

# assist-off: leg-worn parts add inertia/drag, the spring pretension gives a small extension torque
Mh_no, hyd = hydro_knee_moment("no_exo")
Mh_off, _ = hydro_knee_moment("no_exo", with_exo_parts=True)
k_off = float(np.sqrt(np.mean(Mh_off[PHI <= 50] ** 2) / np.mean(Mh_no[PHI <= 50] ** 2)))
u_off_pred, _ = predict_activation(np.full_like(PHI, ACT["F_pre"] * R_K), cond="assist_off", eta=ETA,
                                   demand_scale=k_off)

val = dict(
    eta_transfer_ratio=ETA,
    implied_quad_peak_MVC_pct=100 * G * u_no_pk,
    hydro=dict(peak_extension_demand_Nm=float(Mh_no.max()), **{k: float(v) for k, v in hyd.items()}),
    assist_on=dict(
        peak_change_pred=pct(u_on_pred.max(), u_no_pk), peak_change_paper=TABLE_II["Quadriceps"]["peak_on"][:2],
        avg_change_pred=pct(u_on_pred.mean(), u_no_avg), avg_change_paper=TABLE_II["Quadriceps"]["avg_on"][:2],
        peak_phase_pred=float(PHI[u_on_pred.argmax()]), peak_phase_paper=float(PHI[QUAD["assist_on"](PHI).argmax()]),
        rmse_vs_paper_curve=float(np.sqrt(np.mean((u_on_pred - QUAD["assist_on"](PHI)) ** 2))),
        exo_peak_Nm_per_kg_sim=float(tau_on.max() / M), exo_peak_Nm_per_kg_paper=0.205,
        exo_peak_phase_sim=float(PHI[tau_on.argmax()]), exo_peak_phase_paper=18.0,
        torque_rmse_Nm_per_kg=float(np.sqrt(np.mean((tau_on / M - TORQ["assist_on"](PHI)) ** 2))),
        over_assist_pct_of_cycle=float(100 * over_on.mean()),
    ),
    assist_off=dict(peak_change_pred=pct(u_off_pred.max(), u_no_pk), peak_change_paper=TABLE_II["Quadriceps"]["peak_off"],
                    demand_scale=k_off),
)

# design loads for CAD (from the steady-state last 20 kicks)
ss = base["t"] > base["t_mkf"][-21]
F_ss = base["F"][ss]
loads = dict(
    cable_force_peak_N=float(F_ss.max()), cable_force_p99_N=float(np.percentile(F_ss, 99)),
    knee_torque_peak_Nm=float(F_ss.max() * R_K),
    motor_output_torque_peak_Nm=float(base["motor_Nm"][ss].max()),
    motor_rated_margin_pct=float(100 * (PAPER["motor_rated_Nm"] - base["motor_Nm"][ss].max()) / PAPER["motor_rated_Nm"]),
    pulley_speed_peak_rad_s=float(np.abs(base["pulley_rad_s"][ss]).max()),
    cable_excursion_mm=float(np.radians(np.ptp(base["P"][ss])) * R_P * 1000),
    mech_power_peak_W=float(np.max(base["motor_Nm"][ss] * np.abs(base["pulley_rad_s"][ss]))),
    iterations_to_within_5pct=None,
)
it = np.array(base["ctrl"].log_iter)
ok = np.where(np.abs(it[:, 1] - PAPER["F_pk"]) < 0.05 * PAPER["F_pk"])[0]
loads["iterations_to_within_5pct"] = int(ok[0] + 1) if ok.size else None

# ============================================================================================
# 6. THRESHOLD STUDIES
# ============================================================================================
print("Threshold study A: assistive force dose-response...")
F_list = [0, 40, 80, 120, 160, 200, 240, 280, 320]
dose = []
for Fp in F_list:
    r = run_exo(45, KneeExoController(F_pk=max(Fp, 1e-3)), rng=np.random.default_rng(3))
    u, over = predict_activation(r["tau_profile"], eta=ETA)
    th_on = KNEE["assist_on"](PHI)
    comp = r["tau_profile"] * (th_on < 15)
    ss_r = r["t"] > r["t_mkf"][-21]
    dose.append(dict(F_pk=Fp, torque_Nm_per_kg=float(r["tau_profile"].max() / M),
                     peak_change=pct(u.max(), u_no_pk), avg_change=pct(u.mean(), u_no_avg),
                     over_assist_pct=float(100 * over[PHI <= 50].mean()),
                     compression_impulse_pct=float(100 * comp.sum() / max(r["tau_profile"].sum(), 1e-9)),
                     motor_Nm=float(r["motor_Nm"][ss_r].max())))
# marginal benefit threshold: last force where each +40 N still buys >= 50 % of the first step's gain
gains = -np.diff([d["peak_change"] for d in dose])
sat_idx = int(np.argmax(gains < 0.5 * gains[0])) if np.any(gains < 0.5 * gains[0]) else len(gains)
F_sat = F_list[sat_idx]
F_motor_rated = PAPER["motor_rated_Nm"] * ACT["bowden_eff"] / R_P
F_motor_peak = PAPER["motor_peak_Nm"] * ACT["bowden_eff"] / R_P
first_over = next((d["F_pk"] for d in dose if d["over_assist_pct"] > 2.0), None)

print("Threshold study B: quadriceps-EMG onset threshold...")
LATENCY_S = 0.060    # [ASSUMPTION] 6 Hz envelope filter (~40 ms) + actuator (~20 ms)
u_tmpl = QUAD["no_exo"](PHI) / u_no_pk        # normalized to 1.0 at the no-exo peak
th_on = KNEE["assist_on"](PHI)
lag_pct = LATENCY_S / CYCLE_T["assist_on"] * 100
emg = []
for a_th in np.round(np.arange(0.10, 0.91, 0.05), 2):
    shape = np.clip((u_tmpl - a_th) / (1 - a_th), 0, 1)
    shape = np.interp(PHI - lag_pct, PHI, shape, period=100)       # latency
    tau = shape * 0.2 * M                                          # same peak as the paper (0.2 N*m/kg)
    u, over = predict_activation(tau, eta=ETA)
    on = shape > 0.01
    idx = np.where(on)[0]
    # onset/offset: first/last active phase within the strike-centred window
    onset = float(PHI[idx[np.argmax(np.diff(np.r_[-10, idx]) > 1)]]) if idx.size else np.nan
    imp = tau.sum()
    pen_recovery = 100 * tau[PHI > 50].sum() / imp if imp else 0
    pen_ext = 100 * tau[th_on < 15].sum() / imp if imp else 0
    strike_red = pct(u[PHI <= 50].mean(), QUAD["no_exo"](PHI)[PHI <= 50].mean())
    emg.append(dict(a_th=float(a_th), peak_change=pct(u.max(), u_no_pk), strike_avg_change=strike_red,
                    avg_change=pct(u.mean(), u_no_avg), recovery_impulse_pct=pen_recovery,
                    extended_knee_impulse_pct=pen_ext, window_pct=float(100 * on.mean()),
                    J=-strike_red - 0.5 * (pen_recovery + pen_ext)))
best = max(emg, key=lambda d: d["J"])
# where does the recommended threshold sit in the cycle / knee angle?
sh = u_tmpl >= best["a_th"]
rise = PHI[np.where(sh)[0][0]] if sh[0] == 0 else PHI[np.where(~sh)[0][-1] + 1] - 100
fall = PHI[np.where(sh & (PHI < 60))[0][-1]]
best.update(onset_phase=float(rise), offset_phase=float(fall),
            knee_at_onset=float(KNEE["assist_on"](rise % 100)), knee_at_offset=float(KNEE["assist_on"](fall)))

print("Threshold study C: knee-angle trigger robustness...")
slopes, noises = [0.5, 1.0, 2.0, 3.0], [0.1, 0.3, 0.6, 1.0, 1.5]
trig_map = np.zeros((len(noises), len(slopes), 4))
for i, sn in enumerate(noises):
    for j, sl in enumerate(slopes):
        rng = np.random.default_rng(100 + i * 10 + j)
        t, _, thm, t_mkf, Ts = make_knee_signal(80, "assist_on", 1 / 200, rng, noise=sn)
        c = KneeExoController(th_slope=sl)
        trig_t = [ti for ti, x in zip(t, thm) if c.step(ti, x, 10.0)[2]]
        leads, per_cycle = [], np.zeros(80, int)
        for tt in trig_t:
            k = np.searchsorted(t_mkf, tt)            # next MKF
            if 1 < k <= 80:                           # skip start-up cycle
                per_cycle[k - 1] += 1
                leads.append((t_mkf[k] - tt) / Ts[k - 1] * 100)
        leads = np.array(leads)
        trig_map[i, j] = [np.mean(per_cycle[1:] == 0) * 100, leads.std() if leads.size else np.nan,
                          np.mean(per_cycle[1:] > 1) * 100, 100 - leads.mean() if leads.size else np.nan]
pd_nominal = trig_map[noises.index(0.3), slopes.index(1.0)]

# ============================================================================================
# 7. FIGURES
# ============================================================================================
C = dict(no="#555555", off="#b8b8b8", on="#e2401b", sim="#1f6fb2")
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False})

fig, ax = plt.subplots(2, 3, figsize=(13, 7))
a = ax[0, 0]
for k, c in (("assist_off", C["off"]), ("no_exo", C["no"]), ("assist_on", C["on"])):
    a.plot(PHI, KNEE[k](PHI), c=c, label=k.replace("_", " "))
a.set(title="Knee angle (paper, Fig. 10a)", ylabel="deg", xlabel="kick cycle %"); a.legend(frameon=False)
a = ax[0, 1]
a.plot(PHI, TORQ["assist_on"](PHI), c=C["on"], label="paper (assist on)")
a.plot(PHI, tau_on / M, c=C["sim"], ls="--", label="simulated controller")
a.fill_between(PHI, (tau_on - base["tau_profile_sd"]) / M, (tau_on + base["tau_profile_sd"]) / M, color=C["sim"], alpha=.15)
a.set(title="Exo knee-extension torque", ylabel="N·m/kg", xlabel="kick cycle %"); a.legend(frameon=False)
a = ax[0, 2]
a.plot(PHI, M_DEMAND, c=C["no"], label="EMG-driven quad moment (no exo)")
a.plot(PHI, Mh_no, c=C["sim"], ls=":", label="hydrodynamic demand model")
a.plot(PHI, tau_on, c=C["on"], label="exo torque (sim)")
a.set(title="Knee extension moment budget", ylabel="N·m", xlabel="kick cycle %"); a.legend(frameon=False)
a = ax[1, 0]
for k, c in (("assist_off", C["off"]), ("no_exo", C["no"]), ("assist_on", C["on"])):
    a.plot(PHI, QUAD[k](PHI), c=c, label=f"paper {k.replace('_', ' ')}")
a.plot(PHI, u_on_pred, c=C["sim"], ls="--", label="model assist on")
a.plot(PHI, u_off_pred, c=C["sim"], ls=":", label="model assist off")
a.axvline(50, c="k", lw=.5, ls="--")
a.set(title="Quadriceps activation", ylabel="normalized EMG", xlabel="kick cycle %"); a.legend(frameon=False, fontsize=7)
a = ax[1, 1]
lab = ["Peak\nassist-on", "Average\nassist-on", "Peak\nassist-off"]
paper_v = [-20.9, -7.5, 37.9]; paper_e = [7.5, 13.1, 23.2]
model_v = [val["assist_on"]["peak_change_pred"], val["assist_on"]["avg_change_pred"], val["assist_off"]["peak_change_pred"]]
x = np.arange(3)
a.bar(x - .18, paper_v, .36, yerr=paper_e, color=C["on"], alpha=.8, capsize=3, label="paper (mean ± SEM)")
a.bar(x + .18, model_v, .36, color=C["sim"], label="model")
a.axhline(0, c="k", lw=.5); a.set_xticks(x, lab)
a.set(title="Quadriceps change vs no-exo (%)", ylabel="%"); a.legend(frameon=False)
a = ax[1, 2]
for k, c in (("no_exo", C["no"]), ("assist_on", C["on"])):
    a.plot(PHI, GAST[k](PHI), c=c, label=k.replace("_", " "))
a.set(title="Gastrocnemius (paper reference, avg −20.6 %*)", ylabel="normalized EMG", xlabel="kick cycle %")
a.legend(frameon=False)
fig.tight_layout(); fig.savefig(f"{OUT}/fig1_validation.png", dpi=150); plt.close(fig)

fig, ax = plt.subplots(4, 1, figsize=(11, 8), sharex=True)
w = (base["t"] > base["t_mkf"][-5]) & (base["t"] < base["t_mkf"][-1])
tt = base["t"][w]
ax[0].plot(tt, base["theta_meas"][w], c=C["no"], lw=.8, label="IMU knee angle")
for tr in base["t"][w][base["trig"][w] > 0]:
    for a in ax:
        a.axvline(tr, c=C["sim"], lw=.6, ls="--")
for m in base["t_mkf"]:
    if tt[0] <= m <= tt[-1]:
        ax[0].axvline(m, c=C["on"], lw=.6)
ax[0].axhspan(PAPER["theta_min"], PAPER["theta_max"], color=C["sim"], alpha=.08)
ax[0].set(ylabel="knee (deg)", title="Controller time series (blue dashed = PD trigger, red = true MKF, band = 45–75° trigger window)")
ax[1].plot(tt, base["phase"][w], c=C["sim"]); ax[1].set(ylabel="phase p (%)")
ax[2].plot(tt, base["P_cmd"][w], c=C["no"], lw=.8, label="command, Eq. 3"); ax[2].plot(tt, base["P"][w], c=C["sim"], label="motor")
ax[2].plot(tt, x_free(base["theta"][w]), c=C["off"], ls=":", label="taut position")
ax[2].set(ylabel="pulley (deg)"); ax[2].legend(frameon=False, fontsize=7, ncol=3)
ax[3].plot(tt, base["F"][w], c=C["on"]); ax[3].axhline(160, c="k", lw=.5, ls=":")
ax[3].set(ylabel="cable force (N)", xlabel="time (s)")
fig.tight_layout(); fig.savefig(f"{OUT}/fig2_controller.png", dpi=150); plt.close(fig)

fig, ax = plt.subplots(1, 2, figsize=(11, 3.6))
ax[0].plot(it[:, 0], label="F(p_st) → 16 N"); ax[0].plot(it[:, 1], label="F(p_pk) → 160 N"); ax[0].plot(it[:, 2], label="F(p_ed) → 16 N")
ax[0].set(title=f"Eq. 4 iteration (K = 30 N/deg, k_cable = {ACT['k_cable']/1000:.0f} kN/m)", xlabel="kick #", ylabel="N"); ax[0].legend(frameon=False)
ax[1].plot(tt, base["motor_Nm"][w], c=C["sim"]); ax[1].axhline(PAPER["motor_rated_Nm"], c="k", ls=":", lw=.8)
ax[1].axhline(PAPER["motor_peak_Nm"], c="k", ls="--", lw=.8)
ax[1].set(title="Motor output torque vs rated (8) / peak (16 N·m)", xlabel="time (s)", ylabel="N·m")
fig.tight_layout(); fig.savefig(f"{OUT}/fig3_iteration_and_motor.png", dpi=150); plt.close(fig)

fig, ax = plt.subplots(1, 2, figsize=(11, 3.8))
tq = [d["torque_Nm_per_kg"] for d in dose]
ax[0].plot(tq, [d["peak_change"] for d in dose], "o-", c=C["on"], label="peak quad change")
ax[0].plot(tq, [d["avg_change"] for d in dose], "s-", c=C["sim"], label="average quad change")
ax[0].plot(tq, [-d["over_assist_pct"] for d in dose], "^:", c=C["no"], label="−over-assist (% strike)")
ax[0].axvline(0.2, c="k", ls=":", lw=.8); ax[0].errorbar([0.205], [-20.9], yerr=[7.5], fmt="*", c="k", ms=10, label="paper")
ax[0].axvline(F_motor_rated * R_K / M, c="grey", lw=.8); ax[0].text(F_motor_rated * R_K / M, 2, " motor rated", fontsize=7)
ax[0].set(title="A · Torque dose-response", xlabel="peak exo torque (N·m/kg)", ylabel="% vs no-exo"); ax[0].legend(frameon=False, fontsize=7)
ath = [d["a_th"] for d in emg]
ax[1].plot(ath, [-d["strike_avg_change"] for d in emg], "o-", c=C["on"], label="strike-phase quad reduction (%)")
ax[1].plot(ath, [d["recovery_impulse_pct"] + d["extended_knee_impulse_pct"] for d in emg], "s-", c=C["no"], label="misplaced torque (% impulse)")
ax[1].plot(ath, [d["J"] for d in emg], "k-", lw=2, label="objective J")
ax[1].axvline(best["a_th"], c=C["sim"], ls="--"); ax[1].text(best["a_th"], 1, f"  a_th = {best['a_th']:.2f}", color=C["sim"])
ax[1].set(title="B · Quadriceps-EMG onset threshold (0.2 N·m/kg, 60 ms latency)", xlabel="threshold (fraction of no-exo peak)", ylabel="%")
ax[1].legend(frameon=False, fontsize=7)
fig.tight_layout(); fig.savefig(f"{OUT}/fig4_thresholds.png", dpi=150); plt.close(fig)

fig, ax = plt.subplots(1, 2, figsize=(10, 3.4))
for k, (title, cm) in enumerate((("missed kicks (%)", "Reds"), ("trigger timing SD (% cycle)", "Blues"))):
    im = ax[k].imshow(trig_map[:, :, k], cmap=cm, aspect="auto", origin="lower")
    ax[k].set_xticks(range(len(slopes)), slopes); ax[k].set_yticks(range(len(noises)), noises)
    ax[k].set(xlabel="θ_slope (deg per 2 samples)", ylabel="IMU noise σ (deg)", title=f"C · {title}")
    for i in range(len(noises)):
        for j in range(len(slopes)):
            ax[k].text(j, i, f"{trig_map[i, j, k]:.1f}", ha="center", va="center", fontsize=8)
    plt.colorbar(im, ax=ax[k])
fig.tight_layout(); fig.savefig(f"{OUT}/fig5_trigger_robustness.png", dpi=150); plt.close(fig)

# animated knee module
try:
    from matplotlib.animation import FuncAnimation, PillowWriter
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.6), gridspec_kw=dict(width_ratios=[1.4, 1]))
    Ls = LEG["L_shank"]
    frames = np.linspace(0, 99, 60)

    def draw(f):
        a1.clear(); a2.clear()
        th = np.radians(KNEE["assist_on"](f)); tq = np.interp(f, PHI, tau_on)
        u = np.interp(f, PHI, u_on_pred); un = QUAD["no_exo"](f)
        knee = np.array([0, 0]); hip = np.array([-0.45, 0])
        ank = knee + Ls * np.array([np.cos(-th), np.sin(-th)])
        fin = ank + 0.6 * np.array([np.cos(-th - 0.15), np.sin(-th - 0.15)])
        a1.plot(*zip(hip, knee), c="#333", lw=8, solid_capstyle="round")
        a1.plot(*zip(knee, ank), c="#333", lw=6, solid_capstyle="round")
        a1.plot(*zip(ank, fin), c="#1f6fb2", lw=3)
        cab = plt.cm.Reds(0.25 + 0.75 * min(tq / 17, 1))
        top = knee + np.array([0, 0.1])
        a1.plot([hip[0] + .15, top[0], ank[0] * .45], [0.06, top[1], ank[1] * .45 + 0.06], c=cab, lw=2.5)
        a1.set(xlim=(-.55, 1.15), ylim=(-1.0, .35), aspect="equal", title=f"Kick {f:4.0f}%   knee {np.degrees(th):4.1f}°   exo {tq:4.1f} N·m")
        a1.axis("off")
        a2.bar(["quad\nno exo", "quad\nassist on"], [un, u], color=[C["no"], C["on"]])
        a2.set(ylim=(0, .65), title="Quadriceps activation")

    anim = FuncAnimation(fig, draw, frames=frames)
    anim.save(f"{OUT}/knee_module.gif", writer=PillowWriter(fps=15)); plt.close(fig)
except Exception as e:  # animation is optional
    print("GIF skipped:", e)

# ============================================================================================
# 8. RESULTS + REPORT
# ============================================================================================
thresholds = dict(
    knee_trigger=dict(theta_min_deg=45, theta_max_deg=75, theta_slope_deg=1.0, T_min_s=1.0,
                      missed_pct=float(pd_nominal[0]), timing_sd_pct=float(pd_nominal[1]),
                      double_trigger_pct=float(pd_nominal[2]), mean_trigger_phase_pct=float(pd_nominal[3])),
    quad_emg_onset=best,
    torque=dict(paper_Nm_per_kg=0.2, saturation_F_pk_N=F_sat, saturation_Nm_per_kg=F_sat * R_K / M,
                first_over_assist_F_pk_N=first_over, motor_rated_limited_F_N=F_motor_rated,
                motor_peak_limited_F_N=F_motor_peak),
)
results = dict(assumptions=dict(ACT=ACT, LEG=LEG, QUAD_FMAX=QUAD_FMAX, latency_s=LATENCY_S, U_floor=U_FLOOR),
               cycle_time_s=CYCLE_T, validation=val, design_loads=loads, dose_response=dose,
               emg_threshold_sweep=emg, thresholds=thresholds)
with open(f"{OUT}/results.json", "w") as f:
    json.dump(results, f, indent=2, default=float)

v = val["assist_on"]
report = f"""# Knee-extension module: simulation report

Source: Wu et al., IEEE T-RO 41 (2025), doi:10.1109/TRO.2025.3621405. The model is calibrated on one
paper number (peak quadriceps −20.9 %). Every other comparison below is an independent prediction.

## 1. Validation against the paper
| Metric | Model | Paper (mean ± SEM) |
|---|---|---|
| Exo peak torque (N·m/kg) | {v['exo_peak_Nm_per_kg_sim']:.3f} @ {v['exo_peak_phase_sim']:.0f} % | ≈0.205 @ ≈18 % (Fig. 10b) |
| Exo torque RMSE vs Fig. 10b | {v['torque_rmse_Nm_per_kg']:.3f} N·m/kg | – |
| Quad peak, assist-on vs no-exo | {v['peak_change_pred']:.1f} % (fitted) | −20.9 ± 7.5 %* |
| Quad average, assist-on vs no-exo | {v['avg_change_pred']:.1f} % | −7.5 ± 13.1 % (n.s.) |
| Quad peak timing, assist-on | {v['peak_phase_pred']:.0f} % | ≈{v['peak_phase_paper']:.0f} % |
| Quad curve RMSE vs Fig. 10c | {v['rmse_vs_paper_curve']:.3f} | – |
| Quad peak, assist-off vs no-exo | {val['assist_off']['peak_change_pred']:.1f} % | +37.9 ± 23.2 % (n.s.) |

* Effective transfer ratio η = **{ETA:.2f}** (fraction of exo torque that offloads the quadriceps).
* Implied quadriceps peak ≈ **{val['implied_quad_peak_MVC_pct']:.0f} % MVC**. Hydrodynamic peak knee-extension demand ≈ {val['hydro']['peak_extension_demand_Nm']:.0f} N·m.
* The assist-off increase in the paper is mostly behavioural (the divers changed their kinematics). The model captures only the mechanical part
  (added mass, drag and spring pretension), so it under-predicts that increase by design.

## 2. Design loads for SolidWorks (steady state, 160 N target)
| Quantity | Value |
|---|---|
| Peak cable force | {loads['cable_force_peak_N']:.0f} N (99th pct {loads['cable_force_p99_N']:.0f} N) |
| Peak knee assist torque | {loads['knee_torque_peak_Nm']:.1f} N·m |
| Peak motor output torque (incl. Bowden loss) | {loads['motor_output_torque_peak_Nm']:.2f} N·m (rated 8, peak 16) |
| Peak pulley speed | {loads['pulley_speed_peak_rad_s']:.1f} rad/s |
| Cable excursion per kick | {loads['cable_excursion_mm']:.0f} mm |
| Peak mechanical power | {loads['mech_power_peak_W']:.0f} W |
| Kicks until F_pk is within 5 % (Eq. 4) | {loads['iterations_to_within_5pct']} |

## 3. Thresholds for the future controller
**A. Knee-angle trigger (no EMG needed).** θ_min = 45°, θ_max = 75°, slope 0 < Δθ < 1° over 2 samples at 200 Hz, T_min = 1 s.
At 0.3° IMU noise the trigger fires at **{pd_nominal[3]:.1f} %** of the previous kick (paper: ≈90 %), with timing SD {pd_nominal[1]:.2f} % of the cycle, {pd_nominal[0]:.1f} % missed kicks and {pd_nominal[2]:.1f} % double triggers (see fig5).

**B. Quadriceps-EMG onset threshold.** a_th = **{best['a_th']:.2f} × no-exo peak** (≈ {best['a_th'] * u_no_pk:.2f} in the paper's units).
This sets the assist window from **{best['onset_phase']:.0f} % to {best['offset_phase']:.0f} %** of the kick cycle (knee ≈ {best['knee_at_onset']:.0f}° → {best['knee_at_offset']:.0f}°).
At that threshold: strike-phase quad reduction {-best['strike_avg_change']:.1f} %, peak {best['peak_change']:.1f} %, and {best['recovery_impulse_pct'] + best['extended_knee_impulse_pct']:.1f} % of the torque impulse lands in the recovery phase or at knee <15°.

**C. Torque magnitude.** {'The benefit saturates at about F_pk ≈ %d N (≈ %.2f N·m/kg).' % (F_sat, F_sat * R_K / M) if F_sat < F_list[-1] else 'No saturation up to 320 N (0.40 N·m/kg): the reduction scales ~linearly with torque (≈ %.1f %% peak quad per 0.1 N·m/kg). This is a model property, so find the real ceiling experimentally.' % (-dose[F_list.index(160)]['peak_change'] / 2)}
Over-assist (exo torque above the quadriceps demand) {'first exceeds 2 %% of the strike phase at F_pk = %s N.' % first_over if first_over else 'stays below 2 % of the strike phase across the whole sweep.'}
The motor limits delivered cable force to about {F_motor_rated:.0f} N at rated torque and {F_motor_peak:.0f} N at peak torque.
The paper's 160 N (0.2 N·m/kg) is inside the effective range.

## 4. Assumptions to replace with measurements
Cable/cuff series stiffness {ACT['k_cable']/1000:.0f} kN/m; spring pretension {ACT['F_pre']:.0f} N; Bowden efficiency {ACT['bowden_eff']};
lumped quadriceps (OpenSim gait2392, Fmax {QUAD_FMAX} N); fin 0.50 × 0.19 m, Cd 1.1; knee-only hydrodynamics (thigh held fixed);
kick-to-kick CV of {ACT['cycle_cv']*100:.0f} % (period) and {ACT['amp_cv']*100:.0f} % (amplitude); 60 ms EMG + actuator latency.
The paper's own curves were digitized from Fig. 10 (±~0.02 activation, ±~2° error).
"""
with open(f"{OUT}/REPORT.md", "w", encoding="utf-8") as f:
    f.write(report)
print(report)
