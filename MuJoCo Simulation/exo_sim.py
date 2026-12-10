"""
Simulation core shared by the interactive viewer (run_sim.py), the benchtop rig (run_bench.py) and the
headless checks (check_sim.py).

Physics per 0.5 ms step (mj_step1 -> forces -> mj_step2):
  * Bowden cable = unilateral series spring (K_CABLE, C_CABLE) between the pulley and the leg tendon.
    The leg tendon wraps a 99.01 mm cylinder at the knee, so the assist torque comes from the cable
    geometry. Bowden friction is a capstan efficiency that depends on the cable's direction of travel.
  * clutch = the pulley's joint limit relative to the driving disc (one-way: the disc can push the pulley
    to spool, the pulley can always run ahead). Spiral spring = fixed-tendon spring (~0.435 N*m).
  * motor = position loop at the reducer output (41 Hz bandwidth [PAPER]), saturated at 16 N*m and
    by a linear torque-speed line. Rotor, sun and planets turn through gear-coupling constraints.
  * diver = hip and knee torque servos that reproduce the paper's measured kinematics in water
    (MuJoCo ellipsoid fluid model: drag, lift and added mass in a 0.457 m/s flow). The knee servo
    torque is the knee-extensor "muscle" demand the exo offloads.
  * controller = the paper's algorithm at 200 Hz, fed by the simulated IMUs (+ noise) and load cell.
"""
import json
import math
import os

import mujoco
import numpy as np

from exo_controller import KneeExoController
from exo_params import (BATTERY_WH, BODY_MASS, BOWDEN_EFF, CHAIN_LEN, COND_LABEL, CONDS, CTRL, C_CABLE, CYCLE_T,
                        GEAR_RATIO, HIP_AMP, HIP_MEAN, HIP_PEAK_PHASE, J_ROTOR, KM2, KNEE, K_CABLE, MODULE_PITCH,
                        N_MODULES, OMEGA_NOLOAD, POS_BW_HZ, P_IDLE, R_KNEE, R_PULLEY, S_LOADCELL, TAU_PEAK,
                        TORQUE_PAPER, x_free)

HERE = os.path.dirname(os.path.abspath(__file__))
KNEE_MEAN = {c: float(KNEE[c](np.linspace(0, 100, 401)).mean()) for c in CONDS}
_GRID = np.linspace(0, 100, 2001)                       # lookup tables: splines are too slow per 0.5 ms step
KNEE_TAB = {c: (KNEE[c](_GRID).tolist(), KNEE[c](_GRID, 1).tolist()) for c in CONDS}


def clamp(x, lo, hi):
    return lo if x < lo else hi if x > hi else x


def lut(tab, ph):
    u = ph * 20.0
    i = min(int(u), 1999)
    f = u - i
    return tab[i] + (tab[i + 1] - tab[i]) * f
MODE_COND = {0: "no_exo", 1: "assist_off", 2: "assist_on"}
NBIN = 101


def rot(v, axis, ang):
    """Rodrigues rotation of vector v about unit axis by ang (rad)."""
    c, s = np.cos(ang), np.sin(ang)
    return v * c + np.cross(axis, v) * s + axis * np.dot(axis, v) * (1 - c)


def frame_quat(x, z):
    y = np.cross(z, x)
    mat = np.column_stack([x, y, z]).ravel()
    q = np.zeros(4)
    mujoco.mju_mat2Quat(q, mat)
    return q


class Kick:
    """Flutter-kick trajectory for one leg: the paper's mean knee curve (Fig. 10a) with kick-to-kick
    variability in period (6 %) and amplitude (4 %), plus a hip sinusoid."""

    def __init__(self, phase0, rng):
        self.phase, self.rng = phase0, rng
        self.T, self.A0, self.A1, self.n = CYCLE_T["assist_on"], 1.0, 1.0, 0

    def advance(self, dt, cond, var):
        self.phase += dt / self.T
        if self.phase >= 1.0:
            self.phase -= 1.0
            self.n += 1
            self.T = CYCLE_T[cond] * (1 + 0.06 * var * self.rng.standard_normal())
            self.A0, self.A1 = self.A1, 1 + 0.04 * var * self.rng.standard_normal()
            return True
        return False

    def targets(self, cond):
        ph = self.phase * 100
        A = self.A0 * (1 - self.phase) + self.A1 * self.phase
        mean = KNEE_MEAN[cond]
        val, der = KNEE_TAB[cond]
        k = mean + A * (lut(val, ph) - mean)
        kd = A * lut(der, ph) * 100 / self.T
        amp, pk = HIP_AMP[cond] * A, HIP_PEAK_PHASE[cond] / 100
        w = 2 * math.pi / self.T
        a = 2 * math.pi * (self.phase - pk)
        h = HIP_MEAN + amp * math.cos(a)
        hd = -amp * w * math.sin(a)
        r = math.pi / 180
        return k * r, kd * r, h * r, hd * r


class Leg:
    def __init__(self, sim, S):
        m = sim.m
        self.S = S
        jid = lambda n: m.joint(n).id
        self.q_car, self.v_car = m.jnt_qposadr[jid(f"carrier_{S}")], m.jnt_dofadr[jid(f"carrier_{S}")]
        self.q_pul, self.v_pul = m.jnt_qposadr[jid(f"pulley_{S}")], m.jnt_dofadr[jid(f"pulley_{S}")]
        self.q_knee, self.v_knee = m.jnt_qposadr[jid(f"knee_{S}")], m.jnt_dofadr[jid(f"knee_{S}")]
        self.has_hip = sim.scene == "diver"
        if self.has_hip:
            self.q_hip, self.v_hip = m.jnt_qposadr[jid(f"hip_{S}")], m.jnt_dofadr[jid(f"hip_{S}")]
            self.a_hip, self.a_knee = m.actuator(f"hip_{S}").id, m.actuator(f"knee_{S}").id
            self.s_imu_t = m.sensor_adr[m.sensor(f"imu_thigh_{S}").id]
            self.s_imu_s = m.sensor_adr[m.sensor(f"imu_shank_{S}").id]
        else:
            self.a_knee = m.actuator(f"knee_lock_{S}").id
        self.a_motor, self.a_cable = m.actuator(f"motor_{S}").id, m.actuator(f"cable_{S}").id
        self.ten = m.tendon(f"cable_{S}").id
        self.b_pulley, self.b_thigh, self.b_shank = (m.body(f"pulley_{S}").id, m.body(f"thigh_{S}").id,
                                                     m.body(f"shank_{S}").id)
        self.mocap = [m.body_mocapid[m.body(f"mod_{S}{i}").id] for i in range(N_MODULES)]
        self.mocap_slider = m.body_mocapid[m.body(f"slider_{S}").id]
        self.L0 = 0.0
        self.reset(sim)

    def reset(self, sim, phase0=0.0):
        self.kick = Kick(phase0, sim.rng)
        self.ctrl = KneeExoController()
        self.T = 0.0            # cable tension at the load cell (N)
        self.T_motor = 0.0      # tension at the pulley (Bowden friction included)
        self.P_cmd = np.radians(self.ctrl.P0)
        self.Pd_cmd = 0.0
        self.tau_motor = 0.0
        self.tau_exo = 0.0      # exo torque on the knee (N*m, + = extension)
        self.tau_muscle = 0.0   # knee servo torque (N*m, + = extension)
        self.knee_meas = 0.0
        self.energy_J = 0.0
        self.trigger_phases = []
        self._bins_reset()
        self.last = {}          # cond -> dict of phase arrays (last complete kick)
        self.kicks = []         # per-kick summary dicts
        self.cond_at_start, self.mode_changed = None, False

    def _bins_reset(self):
        self.acc = {k: np.zeros(NBIN) for k in ("exo", "muscle", "cable", "knee", "motor")}
        self.cnt = np.zeros(NBIN)


class ExoSim:
    def __init__(self, scene="diver", seed=1):
        self.scene = scene
        path = os.path.join(HERE, "exo_diver.xml" if scene == "diver" else "exo_bench.xml")
        self.m = mujoco.MjModel.from_xml_path(path)
        self.d = mujoco.MjData(self.m)
        meta = json.load(open(os.path.join(HERE, "labels.json")))
        self.labels = meta["labels"][scene]
        self.param_defs = meta["params"][scene]
        self.param_id = {n: self.m.actuator(n).id for n, _, _ in self.param_defs}
        self.rng = np.random.default_rng(seed)
        self.sides = ["R", "L"] if scene == "diver" else ["R"]
        self.dt = self.m.opt.timestep
        self.n_ctrl = int(round(1 / (CTRL["f_ctrl"] * self.dt)))
        self.legs = {S: Leg(self, S) for S in self.sides}
        J_out = GEAR_RATIO ** 2 * J_ROTOR + 4e-5 + 5e-5
        wn = 2 * np.pi * POS_BW_HZ
        self.kp_motor, self.kd_motor = J_out * wn ** 2, 2 * 0.7 * J_out * wn
        self._save_visual_defaults()
        self._calibrate_cable()
        self.reset()

    # ---------------------------------------------------------------- setup
    def _calibrate_cable(self):
        """Rest length of each leg tendon with the knee straight: cable just taut at pulley angle 0."""
        mujoco.mj_resetData(self.m, self.d)
        mujoco.mj_forward(self.m, self.d)
        for leg in self.legs.values():
            leg.L0 = self.d.ten_length[leg.ten]

    def _save_visual_defaults(self):
        m = self.m
        self.geom_group0 = m.geom_group.copy()
        self.tendon_group0 = m.tendon_group.copy()
        self.geom_pos0 = m.geom_pos.copy()
        self.site_pos0 = m.site_pos.copy()
        self.tendon_rgba0 = m.tendon_rgba.copy()
        self.tendon_width0 = m.tendon_width.copy()
        self.mat_glass = [m.material(n).id for n in ("alu_glass", "cover_glass")]
        self.mat_glass_rgba0 = m.mat_rgba[self.mat_glass].copy()
        # exo parts that disappear in NO-EXO mode
        self.exo_geoms = np.where((m.geom_group == 1) | (m.geom_group == 2))[0]
        self.exo_tendons = [i for i in range(m.ntendon) if m.tendon(i).name.split("_")[0] in
                            ("cable", "sheath", "loop")]
        # exploded-view offsets (body frame); capsule stack along the drum axis, cuffs posterior, sensors anterior
        off = np.zeros((m.ngeom, 3))
        name = lambda i: m.geom(i).name
        mesh = lambda i: m.mesh(m.geom_dataid[i]).name if m.geom_type[i] == mujoco.mjtGeom.mjGEOM_MESH else ""
        for g in range(m.ngeom):
            b = m.body(m.geom_bodyid[g]).name
            n, me = name(g), mesh(g)
            if b.startswith("capsule_"):
                if n.startswith("stator"):
                    off[g] = (0, 0, -0.07)
                elif me == "ring_gear":
                    off[g] = (0, 0, 0.02)
                elif n.startswith("cover"):
                    off[g] = (0, 0, 0.18)
                elif n.startswith("lid"):
                    off[g] = (0, 0, 0.03)
            elif b.startswith("carrier_"):
                is_disc = n.startswith("disc") or m.geom_matid[g] == m.material("block_red").id
                off[g] = (0, 0, 0.075 if is_disc else 0.045)
            elif b.startswith("planet_"):
                off[g] = (0, 0, 0.045)
            elif b.startswith("pulley_"):
                off[g] = (0, 0, 0.135 if me == "torsion_spring" else 0.105)
            elif (b.startswith("thigh_") or b.startswith("shank_")) and m.geom_group[g] == 1:
                if "cuff" in me or "strap" in me or self.geom_pos0[g][2] > 0.03:
                    off[g] = (0, 0, 0.10)
                else:
                    off[g] = (0, 0, -0.035)
        self.explode_off = off
        soff = np.zeros((m.nsite, 3))
        for s in range(m.nsite):
            n = m.site(s).name
            if not n.startswith("lbl_"):
                continue
            key = n[4:].rsplit("_", 1)[0]
            soff[s] = {"motor": (0, 0, -0.07), "ring": (0, 0, 0.02), "disc": (0, 0, 0.075),
                       "pulley": (0, 0, 0.105), "tspring": (0, 0, 0.135), "thighcuff": (0, 0, 0.10),
                       "shankcuff": (0, 0, 0.10), "imu_t": (0, 0, -0.035), "imu_s": (0, 0, -0.035),
                       "loadcell": (0, 0, -0.035), "rail": (0, 0, -0.035), "terminal": (0, 0, -0.035),
                       "chain": (0, 0, -0.05)}.get(key, (0, 0, 0))
        self.site_explode_off = soff

    def param(self, name):
        return float(self.d.ctrl[self.param_id[name]])

    def set_param(self, name, value):
        self.d.ctrl[self.param_id[name]] = value

    @property
    def mode(self):
        return int(round(self.param("SET_mode_0noexo_1off_2on"))) if self.scene == "diver" else 2

    def reset(self, overrides=None):
        m, d = self.m, self.d
        mujoco.mj_resetData(m, d)
        for n, _, v in self.param_defs:
            self.set_param(n, v)
        for n, v in (overrides or {}).items():
            self.set_param(n, v)
        self.ctrl_count = 0
        self.mode_prev = self.mode
        self.hist = {k: [] for k in ("t", "T_R", "T_L", "tm_R", "tm_L", "knee_R", "knee_L", "Ftgt")}
        self.events = []
        if self.scene == "diver":
            for S, ph in (("R", 0.0), ("L", 0.5)):
                leg = self.legs[S]
                leg.reset(self, ph)
                k, kd, h, hd = leg.kick.targets(self.kin_cond())
                d.qpos[leg.q_knee], d.qvel[leg.v_knee] = k, kd
                d.qpos[leg.q_hip], d.qvel[leg.v_hip] = h, hd
                self._init_pulley(leg, k)
        else:
            leg = self.legs["R"]
            leg.reset(self)
            k = np.radians(self.param("SET_knee_angle_deg"))
            d.qpos[leg.q_knee] = k
            self._init_pulley(leg, k)
            self.bench = dict(step=-1, t_step=0.0, results=[], cur=[], angle_i=0, F_i=0, done=False,
                              fit={}, auto_prev=None)
        mujoco.mj_forward(m, d)
        self.t_prev = d.time

    def _init_pulley(self, leg, knee_rad):
        d, m = self.d, self.m
        d.qpos[leg.q_car] = np.radians(leg.ctrl.P0)
        d.qpos[m.joint(f"rotor_{leg.S}").qposadr[0]] = GEAR_RATIO * d.qpos[leg.q_car]     # gear-consistent start
        for k in range(3):
            d.qpos[m.joint(f"planet_{leg.S}{k}").qposadr[0]] = -(12 / 24) * (GEAR_RATIO - 1) * d.qpos[leg.q_car]
        taut = np.radians(x_free(np.degrees(knee_rad))) + 0.002
        d.qpos[leg.q_pul] = max(0.0, taut - d.qpos[leg.q_car])
        leg.P_cmd = d.qpos[leg.q_car]

    def cond(self):
        return MODE_COND[self.mode]

    def kin_cond(self):
        if self.scene != "diver":
            return "assist_on"
        return "assist_on" if self.param("SET_kinematics_0paper_1fixed") > 0.5 else self.cond()

    # ---------------------------------------------------------------- physics
    def _cable(self, leg, attached=True):
        m, d = self.m, self.d
        L, Ld = d.ten_length[leg.ten], d.ten_velocity[leg.ten]
        phi = d.qpos[leg.q_car] + d.qpos[leg.q_pul]
        phid = d.qvel[leg.v_car] + d.qvel[leg.v_pul]
        delta = L - leg.L0 + R_PULLEY * phi
        deltad = Ld + R_PULLEY * phid
        T = max(0.0, K_CABLE * delta + C_CABLE * deltad) if (delta > 0 and attached) else 0.0
        v_spool = R_PULLEY * phid                       # + = cable moving toward the motor
        T_motor = T * BOWDEN_EFF ** (-math.tanh(v_spool / 0.01))
        leg.T, leg.T_motor = T, T_motor
        d.ctrl[leg.a_cable] = -T
        axis = d.xmat[leg.b_pulley].reshape(3, 3)[:, 2]
        d.xfrc_applied[leg.b_pulley, 3:6] = -T_motor * R_PULLEY * axis
        if not attached:                               # NO-EXO: no cable; pulley wound in by its spring
            d.xfrc_applied[leg.b_pulley, 3:6] = 0.0

    def _motor(self, leg):
        d = self.d
        q, qd = d.qpos[leg.q_car], d.qvel[leg.v_car]
        tau = self.kp_motor * (leg.P_cmd - q) + self.kd_motor * (leg.Pd_cmd - qd)
        lim = TAU_PEAK * max(0.0, 1 - abs(qd) / OMEGA_NOLOAD) if tau * qd > 0 else TAU_PEAK
        tau = clamp(tau, -lim, lim)
        d.ctrl[leg.a_motor] = tau
        leg.tau_motor = tau
        leg.energy_J += (max(0.0, tau * qd) + tau ** 2 / KM2 + P_IDLE) * self.dt

    def _imu_knee_deg(self, leg, noise):
        sd = self.d.sensordata

        def pitch(adr):
            q = sd[adr:adr + 4]
            mat = np.zeros(9)
            mujoco.mju_quat2Mat(mat, q)
            x = mat.reshape(3, 3)[:, 0]
            return np.arctan2(x[2], x[0])

        ang = np.degrees(pitch(leg.s_imu_t) - pitch(leg.s_imu_s))
        return ang + noise * self.rng.standard_normal()

    def step(self):
        if self.scene == "bench":
            return self._step_bench()
        m, d = self.m, self.d
        mujoco.mj_step1(m, d)
        mode, cond, kcond = self.mode, self.cond(), self.kin_cond()
        if mode != self.mode_prev:
            for leg in self.legs.values():
                leg.mode_changed = True
            self.events.append((d.time, f"mode -> {COND_LABEL[cond]}"))
            self.mode_prev = mode
        tick = (self.ctrl_count % self.n_ctrl == 0)
        self.ctrl_count += 1
        var = self.param("SET_kick_variability")
        noise = self.param("SET_imu_noise_deg")
        F_pk = self.param("SET_Fpk_target_N")
        shift = self.param("SET_assist_onset_shift_pct")
        for leg in self.legs.values():
            # --- diver kinematics (hip/knee servos)
            k, kd, h, hd = leg.kick.targets(kcond)
            tk = 2500.0 * (k - d.qpos[leg.q_knee]) + 60.0 * (kd - d.qvel[leg.v_knee])
            th = 3000.0 * (h - d.qpos[leg.q_hip]) + 80.0 * (hd - d.qvel[leg.v_hip])
            d.ctrl[leg.a_knee], d.ctrl[leg.a_hip] = clamp(tk, -800, 800), clamp(th, -800, 800)
            leg.tau_muscle = -d.ctrl[leg.a_knee]
            # --- exo
            self._cable(leg, attached=(mode != 0))
            if tick:
                leg.knee_meas = self._imu_knee_deg(leg, noise)
                leg.ctrl.set_force(F_pk)
                leg.ctrl.set_onset_shift(shift)
                F_meas = leg.T + 0.5 * self.rng.standard_normal()
                P_deg, p, trig = leg.ctrl.step(d.time, leg.knee_meas, F_meas)
                if trig:
                    leg.trigger_phases = (leg.trigger_phases + [leg.kick.phase * 100])[-50:]
                P_new = math.radians(P_deg if mode == 2 else leg.ctrl.P0)
                leg.Pd_cmd = (P_new - leg.P_cmd) / (self.n_ctrl * self.dt)   # velocity feed-forward
                leg.P_cmd = P_new
            self._motor(leg)
        mujoco.mj_step2(m, d)
        for leg in self.legs.values():
            leg.tau_exo = -(d.qfrc_actuator[leg.v_knee] - d.ctrl[leg.a_knee])
            if tick:
                self._record(leg, cond)
            if leg.kick.advance(self.dt, kcond, var):
                self._finish_kick(leg, cond)
        if self.ctrl_count % 20 == 0:
            self._hist_push()

    # ---------------------------------------------------------------- telemetry
    def _record(self, leg, cond):
        b = int(leg.kick.phase * 100)
        a = leg.acc
        a["exo"][b] += leg.tau_exo / BODY_MASS
        a["muscle"][b] += leg.tau_muscle
        a["cable"][b] += leg.T
        a["knee"][b] += np.degrees(self.d.qpos[leg.q_knee])
        a["motor"][b] += leg.tau_motor
        leg.cnt[b] += 1
        if leg.cond_at_start is None:
            leg.cond_at_start = cond

    def _finish_kick(self, leg, cond):
        ok = leg.cnt > 0
        valid = (leg.cond_at_start == cond and not leg.mode_changed and ok.sum() > 90)
        if ok.sum() > 50:
            ph = np.arange(NBIN)[ok]
            curves = {k: np.interp(np.arange(NBIN), ph, v[ok] / leg.cnt[ok]) for k, v in leg.acc.items()}
            if valid:
                mus = curves["muscle"]
                ext = np.maximum(mus, 0)
                summary = dict(cond=cond, kin=self.kin_cond(), t=self.d.time,
                               muscle_peak_strike=float(ext[:51].max()), muscle_avg=float(ext.mean()),
                               exo_peak=float(curves["exo"].max()), exo_peak_phase=float(curves["exo"].argmax()),
                               cable_peak=float(curves["cable"].max()),
                               motor_peak=float(np.abs(curves["motor"]).max()),
                               knee_rom=float(curves["knee"].max() - curves["knee"].min()))
                leg.kicks.append(summary)
                leg.last[cond] = curves
        leg._bins_reset()
        leg.cond_at_start, leg.mode_changed = None, False

    def _hist_push(self):
        h, d = self.hist, self.d
        h["t"].append(d.time)
        for S in ("R", "L"):
            leg = self.legs.get(S)
            h["T_" + S].append(leg.T if leg else 0.0)
            h["tm_" + S].append(leg.tau_motor if leg else 0.0)
            h["knee_" + S].append(np.degrees(d.qpos[leg.q_knee]) if leg else 0.0)
        h["Ftgt"].append(self.param("SET_Fpk_target_N") if self.scene == "diver" else self.param("SET_cable_force_N"))
        if len(h["t"]) > 400:
            for k in h:
                h[k] = h[k][-400:]

    def stats(self, side="R", n=6):
        """Mean of the last n valid kicks per condition (same kinematics source as now)."""
        out = {}
        leg = self.legs[side]
        for c in CONDS:
            ks = [k for k in leg.kicks if k["cond"] == c][-n:]
            if ks:
                out[c] = {key: float(np.mean([k[key] for k in ks])) for key in ks[0] if key not in ("cond", "kin")}
                out[c]["n"] = len(ks)
        return out

    def battery_pct(self, side):
        return 100.0 * (1 - self.legs[side].energy_J / 3600.0 / BATTERY_WH)

    # ---------------------------------------------------------------- benchtop rig (Fig. 6a)
    ANGLES = list(range(10, 80, 10))
    FORCES = list(range(10, 90, 10)) + list(range(70, 0, -10))
    HOLD = 0.5

    def _step_bench(self):
        m, d, leg, B = self.m, self.d, self.legs["R"], self.bench
        mujoco.mj_step1(m, d)
        auto = self.param("SET_auto_sweep_0off_1on") > 0.5
        if auto and not B["done"]:
            if B["step"] < 0 or d.time - B["t_step"] > self.HOLD:
                if B["step"] >= 0 and B["cur"]:
                    arr = np.array(B["cur"])
                    B["results"].append((self.ANGLES[B["angle_i"]], arr[:, 0].mean(), arr[:, 1].mean()))
                B["cur"] = []
                B["step"] += 1
                B["angle_i"], B["F_i"] = divmod(B["step"], len(self.FORCES))
                if B["F_i"] == 0 and B["angle_i"] > 0:
                    self._fit_angle(self.ANGLES[B["angle_i"] - 1])
                if B["angle_i"] >= len(self.ANGLES):
                    B["done"] = True
                else:
                    self.set_param("SET_knee_angle_deg", self.ANGLES[B["angle_i"]])
                    self.set_param("SET_cable_force_N", self.FORCES[B["F_i"]])
                B["t_step"] = d.time
        k_tgt = np.radians(self.param("SET_knee_angle_deg"))
        F_tgt = self.param("SET_cable_force_N")
        tau_lock = 5000.0 * (k_tgt - d.qpos[leg.q_knee]) - 60.0 * d.qvel[leg.v_knee]
        d.ctrl[leg.a_knee] = tau_lock
        self._cable(leg)
        if self.ctrl_count % self.n_ctrl == 0:           # force loop on the motor position (simplified actuator)
            leg.P_cmd += np.radians(1.3 * (F_tgt - leg.T) * self.n_ctrl * self.dt)
            leg.P_cmd = float(np.clip(leg.P_cmd, -4.0, 0.5))
            leg.Pd_cmd = 0.0
        self.ctrl_count += 1
        self._motor(leg)
        mujoco.mj_step2(m, d)
        leg.tau_exo = -(d.qfrc_actuator[leg.v_knee] - d.ctrl[leg.a_knee])
        if auto and not B["done"] and d.time - B["t_step"] > self.HOLD * 0.5:
            B["cur"].append((leg.T, d.ctrl[leg.a_knee]))       # (cable force, torque-sensor reading)
        if self.ctrl_count % 20 == 0:
            self._hist_push()

    def _fit_angle(self, ang):
        rows = np.array([(F, tq) for a, F, tq in self.bench["results"] if a == ang])
        if len(rows) > 2:
            slope, icpt = np.polyfit(rows[:, 0], rows[:, 1], 1)
            self.bench["fit"][ang] = slope * 1000.0           # mm

    # ---------------------------------------------------------------- visuals (call before rendering)
    def update_visuals(self):
        m, d = self.m, self.d
        e = self.param("SET_exploded_view")
        m.geom_pos[:] = self.geom_pos0 + e * self.explode_off
        m.site_pos[:] = self.site_pos0 + e * self.site_explode_off
        op = self.param("SET_capsule_opacity")
        m.mat_rgba[self.mat_glass, 3] = op * np.array([1.0, 1.15])
        hide = self.mode == 0
        m.geom_group[self.exo_geoms] = np.where(hide, 5, self.geom_group0[self.exo_geoms])
        for t in self.exo_tendons:
            m.tendon_group[t] = 5 if hide else self.tendon_group0[t]
        for leg in self.legs.values():
            self._place_chain(leg, e)
            x = min(leg.T / 250.0, 1.0)
            for t in (leg.ten, m.tendon(f"cable_in_{leg.S}").id):
                m.tendon_rgba[t] = (1.0, 0.55 * (1 - x) + 0.08, 0.10 * (1 - x), 1.0)
                m.tendon_width[t] = 0.0013 + 0.0017 * x

    def _place_chain(self, leg, explode=0.0):
        d = self.d
        K = d.xpos[leg.b_shank].copy()
        Rs = d.xmat[leg.b_shank].reshape(3, 3)
        Rt = d.xmat[leg.b_thigh].reshape(3, 3)
        ax, u_s, n_s = Rs[:, 1], -Rs[:, 0], -Rs[:, 2]
        u_t, n_t = Rt[:, 0], -Rt[:, 2]
        th = max(0.0, d.qpos[leg.q_knee])
        rr = R_KNEE - 0.007 + 0.05 * explode
        arc = R_KNEE * th

        def at(sigma, r):
            if sigma <= S_LOADCELL:
                return K + (S_LOADCELL - sigma) * u_s + r * n_s, -u_s, n_s
            if sigma <= S_LOADCELL + arc:
                beta = (sigma - S_LOADCELL) / R_KNEE
                n = rot(n_s, ax, -beta)
                return K + r * n, rot(-u_s, ax, -beta), n
            s = sigma - S_LOADCELL - arc
            return K + s * u_t + r * n_t, u_t, n_t

        for i, mid in enumerate(leg.mocap):
            p, t, n = at((i + 0.5) * MODULE_PITCH, rr)
            d.mocap_pos[mid] = p
            d.mocap_quat[mid] = frame_quat(t, -n)
        p, t, n = at(CHAIN_LEN + 0.012, R_KNEE - 0.0035 + 0.04 * explode)
        d.mocap_pos[leg.mocap_slider] = p
        d.mocap_quat[leg.mocap_slider] = frame_quat(t, -n)
