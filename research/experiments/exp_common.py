"""
Shared harness for the semiconductor experiments (E1-E4).

It reuses Simulation D (MuJoCo Simulation/exo_sim.py) unchanged: same diver, hardware, physics and the
paper's controller. ProbeSim only swaps what the controller *measures* (IMU knee angle, load-cell force,
encoder angle) for models of real chips, and logs the motor's torque and speed for the power-stage study.
"""
import os
import sys
from collections import deque

import mujoco
import numpy as np

SIM_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "MuJoCo Simulation"))
sys.path.insert(0, SIM_DIR)

from exo_params import GEAR_RATIO, KM2, OMEGA_NOLOAD, P_IDLE, TAU_PEAK  # noqa: E402
from exo_sim import ExoSim, clamp  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(OUT, exist_ok=True)
G = 9.81


class SincADC:
    """Delta-sigma bridge ADC. Each conversion is a sinc^order filter (order cascaded boxcars, each one
    conversion period long) over the true force; the controller reads the latest finished conversion.
    noise_N is the RMS noise per conversion referred to force; lsb_N the code size; offset_N a zero shift."""

    def __init__(self, odr, order, noise_N=0.0, lsb_N=0.0, offset_N=0.0, dt=5e-4, seed=0):
        self.Tc, self.noise, self.lsb, self.offset = 1.0 / odr, noise_N, lsb_N, offset_N
        n = max(1, int(round(self.Tc / dt)))
        k = np.ones(n) / n
        for _ in range(order - 1):
            k = np.convolve(k, np.ones(n) / n)
        self.k = k
        self.rng = np.random.default_rng(seed)
        self.buf, self.out, self.next_t = {}, {}, {}

    def push(self, S, t, F):
        b = self.buf.setdefault(S, deque(maxlen=len(self.k)))
        b.append(F)
        if t >= self.next_t.get(S, 0.0) and len(b) == len(self.k):
            self.next_t[S] = t + self.Tc
            y = float(np.dot(self.k, b)) + self.offset + self.noise * self.rng.standard_normal()
            self.out[S] = round(y / self.lsb) * self.lsb if self.lsb > 0 else y

    def read(self, S):
        return self.out.get(S, 0.0)


class ImuPair:
    """Thigh + shank MEMS IMUs, each fused by a 1-D complementary filter (time constant tau) at 200 Hz.
    Gyro: white noise (noise density), Gauss-Markov bias (bias instability, 100 s) and a constant bias.
    Accelerometer: white noise plus the real error of using it as a tilt sensor while the leg accelerates
    (specific force = segment acceleration + 1 g of buoyancy support, from the MuJoCo segment motion)."""

    def __init__(self, gyro_nd, accel_nd_ug, bias_inst_dph, bias_const_dps=0.0, tau=0.5, bw=100.0, seed=0,
                 slow_err_deg=0.0):
        self.slow = np.radians(slow_err_deg)                 # soft-tissue / strap error: Gauss-Markov, 0.3 s
        self.sg = np.radians(gyro_nd) * np.sqrt(bw)          # rad/s per sample
        self.sa = accel_nd_ug * 1e-6 * np.sqrt(bw)           # g -> rad of tilt per sample
        self.bi = np.radians(bias_inst_dph / 3600.0)         # rad/s
        self.b0 = np.radians(bias_const_dps)
        self.tau = tau
        self.rng = np.random.default_rng(seed)
        self.st = {}

    def segment_error(self, key, pos, dt):
        """This segment's fused-angle error (rad), given the IMU's world position at this 200 Hz tick."""
        s = self.st.get(key)
        if s is None:
            s = self.st[key] = dict(p=[pos, pos], err=0.0, b=0.0, st=0.0)
        a = (pos - 2 * s["p"][1] + s["p"][0]) / dt ** 2       # world acceleration (2nd difference)
        s["p"] = [s["p"][1], pos]
        f = a + np.array([0.0, 0.0, G])                       # what an accelerometer senses (z up)
        delta = np.arctan2(f[0], f[2])                        # tilt error of 'up' in the sagittal (x-z) plane
        s["b"] += (-s["b"] / 100.0) * dt + self.bi * np.sqrt(2 * dt / 100.0) * self.rng.standard_normal()
        w_err = self.b0 + s["b"] + self.sg * self.rng.standard_normal()
        acc_err = delta + self.sa * self.rng.standard_normal()
        alpha = self.tau / (self.tau + dt)
        s["err"] = alpha * (s["err"] + w_err * dt) + (1 - alpha) * acc_err   # the filter is linear: run it on the error
        s["st"] += -s["st"] / 0.3 * dt + self.slow * np.sqrt(2 * dt / 0.3) * self.rng.standard_normal()
        return s["err"] + s["st"]


class ProbeSim(ExoSim):
    def __init__(self, imu=None, adc=None, enc_bits=None, log=False, seed=1, water=(1.0, 1.0), ctrl_factory=None):
        self.imu, self.adc, self.enc_bits, self.do_log = imu, adc, enc_bits, log
        self.ctrl_factory = ctrl_factory                     # None = the paper's iterative controller
        self.log, self.enc, self.kick_count, self.trig_times, self.knee_err = [], {}, {}, {}, []
        super().__init__("diver", seed=seed)
        self.site = {(S, seg): self.m.sensor_objid[self.m.sensor(f"imu_{seg}_{S}").id] for S in self.sides
                     for seg in ("thigh", "shank")}
        # Water-load sensitivity: scale the leg/fin geoms' drag coefficients (blunt, slender, angular) and
        # their added mass + added inertia (geom_fluid layout: [switch, 5 coefs, 3 virtual mass, 3 virtual inertia]).
        f = self.m.geom_fluid
        legs = f[:, 1] > 0                                   # internal parts have all-zero coefficients
        f[legs, 1:4] *= water[0]
        f[legs, 6:12] *= water[1]

    def reset(self, overrides=None):
        super().reset(overrides)
        for leg in self.legs.values():
            if self.ctrl_factory:
                leg.ctrl = self.ctrl_factory()
            self._wrap(leg)
        self.log, self.enc, self.knee_err = [], {}, []
        self.kick_count = {S: 0 for S in self.sides}
        self.trig_times = {S: [] for S in self.sides}

    def _wrap(self, leg):
        step0 = leg.ctrl.step

        def step(t, theta, F):
            out = step0(t, theta, self.adc.read(leg.S) if self.adc else F)
            if out[2]:
                self.trig_times[leg.S].append(t)
            return out
        leg.ctrl.step = step

    def _imu_knee_deg(self, leg, noise):
        if self.imu is None:
            return super()._imu_knee_deg(leg, noise)
        true = super()._imu_knee_deg(leg, 0.0)
        dt = self.n_ctrl * self.dt
        e = [self.imu.segment_error((leg.S, seg), self.d.site_xpos[self.site[(leg.S, seg)]].copy(), dt)
             for seg in ("thigh", "shank")]
        err = np.degrees(e[0] - e[1])
        if leg.S == "R":
            self.knee_err.append(err)
        return true + err

    def _motor(self, leg):
        """exo_sim._motor with an optional quantised encoder (rotor side) and a 500 Hz velocity filter."""
        d = self.d
        q, qd = d.qpos[leg.q_car], d.qvel[leg.v_car]
        qm, qdm = q, qd
        if self.enc_bits:
            lsb = 2 * np.pi / 2 ** self.enc_bits / GEAR_RATIO
            qm = np.round(q / lsb) * lsb
            st = self.enc.setdefault(leg.S, [qm, 0.0])
            v = (qm - st[0]) / self.dt
            st[0] = qm
            st[1] += (v - st[1]) * self.dt / (self.dt + 1 / (2 * np.pi * 500.0))
            qdm = st[1]
        tau = self.kp_motor * (leg.P_cmd - qm) + self.kd_motor * (leg.Pd_cmd - qdm)
        lim = TAU_PEAK * max(0.0, 1 - abs(qd) / OMEGA_NOLOAD) if tau * qd > 0 else TAU_PEAK
        tau = clamp(tau, -lim, lim)
        d.ctrl[leg.a_motor] = tau
        leg.tau_motor = tau
        leg.energy_J += (max(0.0, tau * qd) + tau ** 2 / KM2 + P_IDLE) * self.dt
        if self.adc:
            self.adc.push(leg.S, d.time, leg.T)
        if self.do_log and leg.S == "R":
            self.log.append((d.time, tau, qd, leg.T, leg.kick.phase))

    def _finish_kick(self, leg, cond):
        self.kick_count[leg.S] += 1
        super()._finish_kick(leg, cond)


def run(seconds=120.0, F_pk=160.0, seed=1, n_avg=20, mode=2, **probe):
    """One run with the paper's assist-on kinematics (mode 2 = assist on, 0 = no exo at the same kinematics).
    Returns (sim, summary of the last n_avg kicks, right leg).
    Same seed -> same kick sequence in every case, so cases are paired comparisons."""
    s = ProbeSim(seed=seed, **probe)
    s.reset(overrides={"SET_mode_0noexo_1off_2on": mode, "SET_kinematics_0paper_1fixed": 1.0,
                       "SET_Fpk_target_N": F_pk, "SET_assist_onset_shift_pct": 0.0})
    for _ in range(int(seconds / s.dt)):
        s.step()
    leg = s.legs["R"]
    cond = {0: "no_exo", 1: "assist_off", 2: "assist_on"}[mode]
    st = s.stats("R", n=n_avg).get(cond, {})
    peaks = np.array([k["cable_peak"] for k in leg.kicks if k["cond"] == cond][-n_avg:])
    ph = np.array(leg.trigger_phases[3:])
    gaps = np.diff(s.trig_times["R"])
    out = dict(exo_peak=st.get("exo_peak"), exo_peak_phase=st.get("exo_peak_phase"),
               cable_peak=st.get("cable_peak"), cable_peak_sd=float(peaks.std()) if len(peaks) else None,
               cable_err_rms=float(np.sqrt(np.mean((peaks - F_pk) ** 2))) if len(peaks) else None,
               muscle_peak=st.get("muscle_peak_strike"),
               muscle_avg=st.get("muscle_avg"), motor_peak=st.get("motor_peak"),
               trig_phase_median=float(np.median(ph)) if len(ph) else None,
               trig_phase_sd=float(np.std(ph)) if len(ph) else None,
               kicks=s.kick_count["R"], triggers=len(s.trig_times["R"]),
               missed=int(np.sum(gaps > 1.6 * np.median(gaps))) if len(gaps) > 2 else None,
               doubles=int(np.sum(gaps < 0.6 * np.median(gaps))) if len(gaps) > 2 else None,
               F_keys=[float(x) for x in leg.ctrl.F_at_keys],
               energy_Wh_per_min=(leg.energy_J / 3600) / (seconds / 60))
    if s.knee_err:
        e = np.array(s.knee_err[len(s.knee_err) // 3:])
        out.update(knee_err_rms=float(np.sqrt(np.mean(e ** 2))), knee_err_max=float(np.abs(e).max()))
    return s, out
