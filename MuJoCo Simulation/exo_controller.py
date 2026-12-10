"""
The paper's controller (Wu et al. 2025, Sec. II-E), ported from KneeExoController in ../knee_exo_sim.py
(that module runs its whole study at import time, so it is copied here instead of imported).

  PD-point trigger (45 < theta < 75 deg, 0 < theta_k - theta_k-2 < 1 deg, > 1 s since last trigger)
  Eq. 1  T*_{i+1} = 2/3 T*_i + 1/3 T_i
  Eq. 2  p = dt / T*_{i+1} * 100 %
  Eq. 3  piecewise-linear motor-position profile through 3 key points (10 / 30 / 55 % of the control cycle)
  Eq. 4  P^{i+1} = P^i + (F_target - F_measured) / K   (sign: larger P spools more cable here)

Motor positions are pulley/disc angles in degrees (0 deg = cable just taut with the knee straight).
"""
import numpy as np

from exo_params import CTRL, KNEE, x_free


class KneeExoController:
    def __init__(self, F_pk=CTRL["F_pk"], onset_shift=0.0):
        self.th_min, self.th_max = CTRL["theta_min"], CTRL["theta_max"]
        self.th_slope, self.T_min, self.K = CTRL["theta_slope"], CTRL["T_min"], CTRL["K_iter"]
        self.p_key0 = np.array([CTRL["p_st"], CTRL["p_pk"], CTRL["p_ed"]], float)
        self.set_force(F_pk)
        self.set_onset_shift(onset_shift)
        exp_theta = KNEE["assist_on"]((self.p_key - 10) % 100)
        self.P_key = x_free(exp_theta) - 5.0            # start 5 deg slack, the iteration finds the force
        self.P0 = float(x_free(80.0))                   # baseline: slack for knee angles up to 80 deg
        self.T_est, self.t_start, self.started = 2.2, -10.0, False
        self.hist = []
        self.F_samples = [None, None, None]
        self.updated = True
        self.n_trig = 0
        self.last_trigger_phase = np.nan                # PD point as % of the previous kick (filled by the sim)
        self.F_at_keys = [np.nan, np.nan, np.nan]
        self.p = 999.0

    def set_force(self, F_pk):
        self.F_tgt = np.array([0.1 * F_pk, F_pk, 0.1 * F_pk])

    def set_onset_shift(self, shift_pct):
        self.p_key = self.p_key0 + shift_pct

    def _update_keys(self):
        if all(f is not None for f in self.F_samples):
            err = self.F_tgt - np.array(self.F_samples)
            self.P_key = self.P_key + err / self.K                      # Eq. (4)
            self.F_at_keys = list(self.F_samples)
        self.F_samples = [None, None, None]
        self.updated = True

    def step(self, t, theta_meas, F_meas):
        """Call at 200 Hz. Returns (motor position command in deg, phase %, triggered?)."""
        self.hist = (self.hist + [theta_meas])[-3:]
        trig = False
        if len(self.hist) == 3:
            d = self.hist[2] - self.hist[0]
            if self.th_min < theta_meas < self.th_max and 0 < d < self.th_slope and (t - self.t_start) > self.T_min:
                trig = True
        if trig:
            if not self.updated:
                self._update_keys()
            if self.started:
                self.T_est = 2 / 3 * self.T_est + 1 / 3 * (t - self.t_start)   # Eq. (1)
            self.t_start, self.started, self.updated = t, True, False
            self.n_trig += 1
        self.p = (t - self.t_start) / self.T_est * 100 if self.started else 999.0   # Eq. (2)
        for j, pk in enumerate(self.p_key):
            pk = max(pk, 0.5)                    # an onset shifted before the trigger is sampled right after it
            if self.F_samples[j] is None and pk <= self.p < pk + 5:
                self.F_samples[j] = F_meas
        if not self.updated and self.p >= self.p_key[2]:
            self._update_keys()
        return self.motor_profile(self.p), self.p, trig

    def motor_profile(self, p):                                          # Eq. (3)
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
