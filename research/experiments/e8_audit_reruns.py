"""
E8: the datasheet-audit reruns, archived (previously scratch calculations).

1. HX711 @ 10 SPS with sinc filter order 1, 2 and 4 (the HX711 decimation filter is unpublished), against the
   ideal sensor, seed 1. Order 4 is the value used in E2/E5, so it is the upper bound.
2. Encoder non-idealities that E4 leaves out (seed 1, against a 24-bit reference):
   - AS5047P 14-bit with its datasheet angle noise (0.068 deg RMS at the rotor, drawn every 0.5 ms physics step);
   - AS5047P 14-bit with a 0.5 ms read delay;
   - AS5600 12-bit at its slowest filter setting, modelled as a 2 ms read delay.

    python e8_audit_reruns.py    ->  results/e8_audit.json
"""
import json
import os
from collections import deque
from multiprocessing import Pool

import numpy as np

import exp_common
from e2_loadcell_adc import ADCS, CAP_N, UV_PER_N
from e4_encoder import chatter
from exp_common import GEAR_RATIO, KM2, OMEGA_NOLOAD, OUT, P_IDLE, TAU_PEAK, ProbeSim, SincADC, clamp, run

SECONDS = 120.0
SEED = 1


class AuditSim(ProbeSim):
    """ProbeSim with encoder angle noise and read delay. With both at zero it behaves exactly like ProbeSim."""

    def __init__(self, enc_noise_deg=0.0, enc_delay_s=0.0, **kw):
        self.enc_noise, self.enc_delay = np.radians(enc_noise_deg), enc_delay_s
        self.rng_enc = np.random.default_rng(1234)
        self.enc_hist = {}
        super().__init__(**kw)

    def _motor(self, leg):
        if not (self.enc_noise or self.enc_delay):
            return super()._motor(leg)
        d = self.d
        q, qd = d.qpos[leg.q_car], d.qvel[leg.v_car]
        rotor = q * GEAR_RATIO + self.enc_noise * self.rng_enc.standard_normal()      # angle at the rotor
        lsb = 2 * np.pi / 2 ** (self.enc_bits or 24)
        h = self.enc_hist.setdefault(leg.S, deque(maxlen=max(1, int(round(self.enc_delay / self.dt))) + 1))
        h.append(np.round(rotor / lsb) * lsb / GEAR_RATIO)
        qm = h[0]                                                                       # oldest sample = delayed
        st = self.enc.setdefault(leg.S, [qm, 0.0])
        v = (qm - st[0]) / self.dt
        st[0] = qm
        st[1] += (v - st[1]) * self.dt / (self.dt + 1 / (2 * np.pi * 500.0))
        tau = self.kp_motor * (leg.P_cmd - qm) + self.kd_motor * (leg.Pd_cmd - st[1])
        lim = TAU_PEAK * max(0.0, 1 - abs(qd) / OMEGA_NOLOAD) if tau * qd > 0 else TAU_PEAK
        tau = clamp(tau, -lim, lim)
        d.ctrl[leg.a_motor] = tau
        leg.tau_motor = tau
        leg.energy_J += (max(0.0, tau * qd) + tau ** 2 / KM2 + P_IDLE) * self.dt
        if self.adc:
            self.adc.push(leg.S, d.time, leg.T)
        if self.do_log and leg.S == "R":
            self.log.append((d.time, tau, qd, leg.T, leg.kick.phase))


exp_common.ProbeSim = AuditSim  # run() builds exp_common.ProbeSim; AuditSim without extras is identical

CASES = [
    ("HX711", "ideal", {}),
    ("HX711", "order 1", {"order": 1}),
    ("HX711", "order 2", {"order": 2}),
    ("HX711", "order 4", {"order": 4}),
    ("encoder", "24-bit reference", {"enc_bits": 24}),
    ("encoder", "AS5047P 14-bit + 0.068 deg noise", {"enc_bits": 14, "enc_noise_deg": 0.068}),
    ("encoder", "AS5047P 14-bit + 0.5 ms delay", {"enc_bits": 14, "enc_delay_s": 0.5e-3}),
    ("encoder", "AS5600 12-bit + 2 ms delay", {"enc_bits": 12, "enc_delay_s": 2e-3}),
]


def job(case):
    group, name, kw = case
    kw = dict(kw)
    if "order" in kw:
        odr, _, nv = ADCS["HX711 @ 10 SPS"]
        kw["adc"] = SincADC(odr, kw.pop("order"), noise_N=nv * 1e-3 / UV_PER_N, lsb_N=CAP_N / 2 ** 23, seed=SEED)
    s, o = run(seconds=SECONDS, seed=SEED, log=group == "encoder", **kw)
    if group == "encoder":
        o["torque_chatter_Nm"] = chatter(s.log)
    o.update(group=group, case=name)
    return o


def main():
    with Pool(min(len(CASES), os.cpu_count() or 1)) as p:
        rows = p.map(job, CASES)
    ref = {r["group"]: r for r in rows if r["case"] in ("ideal", "24-bit reference")}
    for r in rows:
        b = ref[r["group"]]
        if r["group"] == "encoder":
            r["added_chatter_Nm"] = float(np.sqrt(max(0.0, r["torque_chatter_Nm"] ** 2 - b["torque_chatter_Nm"] ** 2)))
            r["energy_pct"] = 100 * (r["energy_Wh_per_min"] / b["energy_Wh_per_min"] - 1)
            print(f"{r['case']:36s} chatter {r['torque_chatter_Nm']:.3f} N*m (added {r['added_chatter_Nm']:.3f})"
                  f"  energy {r['energy_pct']:+.1f} %  cable {r['cable_peak']:.1f} N")
        else:
            r["overshoot_pct"] = 100 * (r["cable_peak"] / b["cable_peak"] - 1)
            print(f"HX711 10 SPS {r['case']:10s} cable {r['cable_peak']:.1f} N  ({r['overshoot_pct']:+.1f} %)")
    json.dump(rows, open(os.path.join(OUT, "e8_audit.json"), "w"), indent=1, default=float)


if __name__ == "__main__":
    main()
