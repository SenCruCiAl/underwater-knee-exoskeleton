"""
Evidence renders for the paper: shared run definitions, the per-step recorder, and scene rendering.

Imports Simulation D and the experiment harness unchanged. Each run is exactly exp_common.run(**kwargs),
with the case objects (ADCS, IMUS, ...) imported from the experiment scripts. The only addition is
RecSim, a ProbeSim subclass that copies the right leg's state after every 0.5 ms step inside the
recording window; it reads values and never writes them.
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..", "experiments")))
import exp_common  # noqa: E402  (also puts "MuJoCo Simulation/" on sys.path)
from exp_common import ImuPair, ProbeSim, SincADC  # noqa: E402
from e1_power_stage import GEAR, KT  # noqa: E402,F401
from e2_loadcell_adc import ADCS, CAP_N, UV_PER_N  # noqa: E402
from e3_imu_trigger import IMUS, SOFT_TISSUE_DEG  # noqa: E402
from e4_encoder import chatter  # noqa: E402

import mujoco  # noqa: E402
import run_sim  # noqa: E402  (project viewer: camera presets, scene overlays)

RENDERS = os.path.abspath(os.path.join(HERE, "..", "renders"))
CACHE = os.path.join(HERE, "_cache")
RESULTS = exp_common.OUT
T_KICK = 100.0                 # the rendered kick K is the first right-leg kick that starts after 100 s
WIN = (99.0, 118.0)            # recording window (s): covers kicks K .. K+5 and their triggers


def _adc(name):
    """Exactly as e2_loadcell_adc.main() builds each ADC."""
    odr, order, nv = ADCS[name]
    return SincADC(odr, order, noise_N=nv * 1e-3 / UV_PER_N, lsb_N=CAP_N / 2 ** 23)


def _adc_call(name):
    odr, order, nv = ADCS[name]
    return f'run(adc=SincADC({odr}, {order}, noise_N={nv}e-3/UV_PER_N, lsb_N=CAP_N/2**23))  # ADCS["{name}"]'


_ICM = "TDK ICM-42688-P"
# name: (label, kwargs for exp_common.run, the same call written out for the manifest)
RUNS = {
    "default": ("Sim D defaults (assist on, ideal sensors)", lambda: dict(log=True), "run(log=True)"),
    "adc_hx10": ("HX711 @ 10 SPS", lambda: dict(adc=_adc("HX711 @ 10 SPS")),
                 _adc_call("HX711 @ 10 SPS")),
    "adc_hx80": ("HX711 @ 80 SPS", lambda: dict(adc=_adc("HX711 @ 80 SPS")),
                 _adc_call("HX711 @ 80 SPS")),
    "adc_ads1k": ("ADS1220 @ 1000 SPS", lambda: dict(adc=_adc("ADS1220 @ 1000 SPS")),
                  _adc_call("ADS1220 @ 1000 SPS")),
    "imu_icm": ("ICM-42688-P, tau 0.5 s", lambda: dict(imu=ImuPair(**IMUS[_ICM], tau=0.5)),
                'run(imu=ImuPair(**IMUS["TDK ICM-42688-P"], tau=0.5))'),
    "imu_icm_soft": (f"ICM-42688-P, tau 0.5 s + {SOFT_TISSUE_DEG} deg/segment soft tissue",
                     lambda: dict(imu=ImuPair(**IMUS[_ICM], tau=0.5, slow_err_deg=SOFT_TISSUE_DEG)),
                     'run(imu=ImuPair(**IMUS["TDK ICM-42688-P"], tau=0.5, slow_err_deg=SOFT_TISSUE_DEG))'),
    "enc24": ("encoder 24 bit (reference)", lambda: dict(enc_bits=24, log=True), "run(enc_bits=24, log=True)"),
    "enc8": ("encoder 8 bit", lambda: dict(enc_bits=8, log=True), "run(enc_bits=8, log=True)"),
    "water_m0_full": ("no exo, water (1, 1)", lambda: dict(mode=0), "run(mode=0, water=(1, 1))"),
    "water_m0_low": ("no exo, water (0.5, 0.65)", lambda: dict(mode=0, water=(0.5, 0.65)),
                     "run(mode=0, water=(0.5, 0.65))"),
    "water_m2_low": ("assist on, water (0.5, 0.65)", lambda: dict(water=(0.5, 0.65)), "run(water=(0.5, 0.65))"),
}
COLS = ["t", "step", "kick", "phase", "T", "T_L", "tau", "qd", "tau_exo", "tau_mus", "knee", "knee_imu", "adc",
        "ntrig", "p", "F0", "F1", "F2"]


class RecSim(ProbeSim):
    def reset(self, overrides=None):
        super().reset(overrides)
        self.rec = []

    def step(self):
        super().step()
        if WIN[0] <= self.d.time <= WIN[1]:
            leg, d = self.legs["R"], self.d
            self.rec.append([d.time, self.ctrl_count, leg.kick.n, 100 * leg.kick.phase, leg.T, self.legs["L"].T,
                             leg.tau_motor, d.qvel[leg.v_car], leg.tau_exo, leg.tau_muscle,
                             np.degrees(d.qpos[leg.q_knee]), leg.knee_meas,
                             self.adc.read("R") if self.adc else np.nan, len(self.trig_times["R"]), leg.ctrl.p,
                             *leg.ctrl.F_at_keys, *d.qpos])


def simulate(name):
    """One full 120 s experiment run through exp_common.run(); saves the recording window + run summary."""
    exp_common.ProbeSim = RecSim          # run() instantiates exp_common.ProbeSim: swap in the recorder only
    sim, summary = exp_common.run(**RUNS[name][1]())
    if sim.enc_bits:                      # e4's own metric on e4's own window (its runs last 60 s)
        summary["chatter_40_60s"] = chatter(sim.log[:int(round(60.0 / sim.dt))])
    os.makedirs(CACHE, exist_ok=True)
    np.savez_compressed(os.path.join(CACHE, name + ".npz"), rec=np.array(sim.rec), mode=sim.mode,
                        summary=json.dumps(summary, default=float))
    return name


def load(name):
    z = np.load(os.path.join(CACHE, name + ".npz"))
    rec = z["rec"]
    r = {c: rec[:, i] for i, c in enumerate(COLS)}
    r.update(qpos=rec[:, len(COLS):], mode=int(z["mode"]), summary=json.loads(str(z["summary"])), name=name)
    return r


# ------------------------------------------------------------------------------------------------ manifest
PY = r'"%USERPROFILE%\miniconda3\envs\mujoco\python.exe"'
CMD = PY + r' "research\paper\render_scripts\{}" {}'
NOTES = """\
- **Single kick vs JSON means.** The results JSON and run summaries average the last 20 kicks, and each kick's
  peak is taken from its 1 %-phase-bin-averaged curve. The images show instantaneous values (0.5 ms physics
  step) of one kick, so peaks are higher than the binned means, and kick-to-kick variation (cable-force SD
  about 29 N) adds more. Where an overlay differs from the JSON by more than 3 %, the "Check" line says so.
- **E4** results JSON come from 60 s runs with chatter measured over 40-60 s. The renders use a kick at
  102-105 s of a 120 s run (identical up to 60 s); the Check line recomputes e4's own 40-60 s metric from that run.
- **E3** trigger spread in the JSON is the SD over about 49 kicks; the trigger sheet shows 6 kicks.
- **Water-load runs** have no results JSON; the Check line quotes each run's own 20-kick summary.
- **One run serves four cases.** `run(log=True)` is Sim D's default run. It is used for the Sim D baseline, E1,
  E2 "ideal" and water (1, 1) with assist on. `log=True` only records, so this run is identical to `run()` and
  `run(adc=None)` used by e2/e3.
- **Live captures** re-run the same `exp_common.run()` call with the viewer attached. The Check line confirms
  that the paused state is bit-identical to the recorded offscreen frame and that the run summary matches."""


def _vals(rows):
    return "; ".join(f"{a} {b.strip()}" for a, b, _ in rows[2:])


def write_manifest():
    plan = json.load(open(os.path.join(RENDERS, "plan.json")))
    lp = os.path.join(RENDERS, "live.json")
    live = {x["name"]: x for x in json.load(open(lp))} if os.path.exists(lp) else {}
    L = ["# Evidence images: Simulation D and experiments E1-E4", "",
         "Proof images that each simulation case ran, made by `research/paper/render_scripts/`. Every image comes",
         "from a full 120 s `exp_common.run(seed=1, ...)` of Simulation D (MuJoCo), with the case objects imported",
         "from the experiment scripts. Each case renders the same steady-state kick: right-leg kick "
         f"#{plan['kick']}, the first to start after {T_KICK:.0f} s.",
         "Same seed means the same kick sequence, so frames at the same sim time are paired across cases.", "",
         "Reproduce from the project root:", "",
         f"- offscreen renders: `{CMD.format('make_offscreen.py', '[file prefix]')}`",
         f"- live viewer captures (run after the offscreen script): `{CMD.format('make_viewer_shots.py', '[file prefix]')}`",
         "", "## Notes", "", NOTES, "", "## Offscreen renders (mujoco.Renderer)", ""]
    for im in plan["images"]:
        fr = [f for row in im["frames"] for f in row]
        L += [f"### {im['file']}", f"- Case: {im['case']}"]
        if im["kind"] == "key":
            f = fr[0]
            L += [f"- Type: offscreen key frame, 1600x900, camera `{im['camera']}`",
                  f"- Run: `{RUNS[f['run']][2]}`",
                  f"- Sim time / kick: {f['t']:.4f} s, kick #{f['kick']} at {f['phase']:.1f} % ({f['tag']})",
                  f"- Values shown: {_vals(f['rows'])}"]
        else:
            L += [f"- Type: offscreen range sheet, {len(fr)} tiles of 800x450, camera `{im['camera']}`",
                  f"- Run(s): " + ", ".join(f"`{RUNS[n][2]}`" for n in im["runs"]),
                  f"- Range: {im['header']}", "- Values shown, per tile:"]
            L += [f"  - {RUNS[f['run']][0]}, {f['t']:.4f} s, kick #{f['kick']} {f['phase']:.1f} %"
                  f"{' [' + f['tag'] + ']' if f['tag'] else ''}: {_vals(f['rows'])}" for f in fr]
        if im["check"]:
            L.append(f"- Check: {im['check']}")
        L += [f"- Reproduce: `{CMD.format('make_offscreen.py', im['file'][:-4])}`", ""]
    L += ["## Live viewer captures (mujoco.viewer.launch_passive, window-only Win32 PrintWindow)", ""]
    if not live:
        L += ["Not captured yet: run make_viewer_shots.py.", ""]
    for x in plan["live"]:
        got = live.get(x["name"])
        L += [f"### {', '.join(f['file'] for f in x['keys'])}", f"- Case: {x['case']}", f"- Run: `{RUNS[x['run']][2]}`, viewer camera `{x['camera']}`"]
        if not got:
            L += ["- NOT CAPTURED", ""]
            continue
        for c, f in zip(got["captures"], x["keys"]):
            L += [f"- Paused at {f['t']:.4f} s (physics step {f['step']}), kick #{f['kick']} at {f['phase']:.1f} % "
                  f"({f['tag']}): {_vals(f['rows'])}",
                  f"  - capture: {f['file']}, {c['w']}x{c['h']} px, window '{c['title']}', non-blank check "
                  f"{'passed' if c['valid'] else 'FAILED'}, state identical to the offscreen frame: {c['state_match']}"]
        L += [f"- Check: run summary after the viewer run equals the offscreen run's: {got['summary_match']}",
              f"- Reproduce: `{CMD.format('make_viewer_shots.py', x['name'])}`", ""]
    open(os.path.join(RENDERS, "MANIFEST.md"), "w", encoding="utf-8").write("\n".join(L))


# ------------------------------------------------------------------------------------------------ rendering
class Shell:
    """A Sim D model used only to draw recorded states (never stepped)."""

    def __init__(self):
        self.sim = ProbeSim()
        self.opt = mujoco.MjvOption()
        self.opt.flags[mujoco.mjtVisFlag.mjVIS_TENDON] = 1
        self.renderers = {}

    def render(self, r, i, camera, w, h):
        s = self.sim
        s.set_param("SET_mode_0noexo_1off_2on", r["mode"])
        s.d.qpos[:] = r["qpos"][i]
        s.legs["R"].T, s.legs["L"].T = r["T"][i], r["T_L"][i]
        mujoco.mj_forward(s.m, s.d)
        s.update_visuals()                       # cable colour/width from tension, chain modules, hide exo in mode 0
        mujoco.mj_kinematics(s.m, s.d)           # place the chain modules just moved
        rr = self.renderers.get((w, h))
        if rr is None:
            rr = self.renderers[(w, h)] = mujoco.Renderer(s.m, h, w)
        rr.update_scene(s.d, camera, self.opt)
        run_sim.add_scene_overlays(s, rr.scene, None, clear=False)   # force arrow at the load cell
        return rr.render()
