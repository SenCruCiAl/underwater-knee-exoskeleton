"""
Benchtop rig (paper Fig. 6a): one exo side on a mechanical leg with a 120 mm knee and a torque sensor.
The knee is locked at 10..70 deg; at each angle the actuator pulls the cable 10 -> 80 -> 10 N and the
moment arm is the slope of knee torque vs cable force (paper: 99.01 +/- 2.99 mm).

    python run_bench.py            interactive (auto sweep on; switch it off in Control to drive by hand)
    python run_bench.py --headless print the sweep result only
"""
import argparse
import time

import mujoco
import mujoco.viewer as mv
import numpy as np

from exo_sim import ExoSim
from run_sim import (C_GREY, C_ORANGE, C_WHITE, C_YELLOW, KEY_F11, KEY_F12, LABEL_CYCLE, add_scene_overlays,
                     maximize_window, new_fig, set_line)

PAPER_ARM, PAPER_SD = 99.01, 2.99


def sweep_headless():
    sim = ExoSim("bench")
    n = int((len(sim.ANGLES) * len(sim.FORCES) + 2) * sim.HOLD / sim.dt)
    for _ in range(n):
        sim.step()
        if sim.bench["done"]:
            break
    return sim.bench["fit"]


def hud(sim):
    leg, B = sim.legs["R"], sim.bench
    tq = sim.d.ctrl[leg.a_knee]
    arm = 1000 * tq / leg.T if leg.T > 2 else float("nan")
    fits = "  ".join(f"{a}:{v:5.1f}" for a, v in sorted(B["fit"].items()))
    rows = [("RIG", "benchtop moment-arm test (paper Fig. 6)"),
            ("Knee angle", f"{np.degrees(sim.d.qpos[leg.q_knee]):5.1f} deg (locked)"),
            ("Cable force", f"{leg.T:5.1f} N   (target {sim.param('SET_cable_force_N'):.0f} N)"),
            ("Torque sensor", f"{tq:5.2f} N*m"),
            ("Torque / force", f"{arm:5.1f} mm"),
            ("Motor torque", f"{leg.tau_motor:5.2f} N*m"),
            ("Sweep", "done" if B["done"] else f"angle {B['angle_i']+1}/{len(sim.ANGLES)}, step {B['F_i']+1}/{len(sim.FORCES)}"),
            ("Fitted arm (mm)", fits or "--"),
            ("Paper", f"{PAPER_ARM} +/- {PAPER_SD} mm")]
    return "\n".join(r[0] for r in rows), "\n".join(r[1] for r in rows)


def run(autoclose=0.0):
    sim = ExoSim("bench")
    f_arm = new_fig("Moment arm [mm] vs knee angle", "knee angle (deg)", (80, 120), (0, 80), ygrid=5)
    f_tf = new_fig("Knee torque [N*m] vs cable force [N]", "cable force (N)", (0, 9), (0, 90), ygrid=4)
    st = dict(label_i=LABEL_CYCLE.index("actuator parts"), pending=[])

    def key(k):
        st["pending"].append(k)

    with mv.launch_passive(sim.m, sim.d, key_callback=key, show_left_ui=False) as v:
        v.cam.type = mujoco.mjtCamera.mjCAMERA_FREE
        v.cam.lookat[:] = (-0.12, -0.05, 0.98)
        v.cam.distance, v.cam.azimuth, v.cam.elevation = 1.25, -60.0, -25.0
        v.opt.flags[mujoco.mjtVisFlag.mjVIS_TENDON] = 1
        wall_ref, sim_ref, frame, t0 = time.perf_counter(), sim.d.time, 0, time.perf_counter()
        while v.is_running():
            tf = time.perf_counter()
            h = v._get_sim()
            paused = h is not None and not h.run
            speed = mv.PERCENT_REALTIME[h.real_time_index] / 100.0 if h is not None else 1.0
            while st["pending"]:
                k = st["pending"].pop(0)
                if k == KEY_F11:
                    st["label_i"] = (st["label_i"] + 1) % len(LABEL_CYCLE)
                elif k == KEY_F12:
                    sim.set_param("SET_exploded_view", 0.0 if sim.param("SET_exploded_view") > 0.5 else 1.0)
            if sim.d.time < sim.t_prev - 1e-9:
                sim.reset()
                wall_ref, sim_ref = time.perf_counter(), sim.d.time
            if paused:
                mujoco.mj_forward(sim.m, sim.d)
                wall_ref, sim_ref = time.perf_counter(), sim.d.time
            else:
                target = sim_ref + (time.perf_counter() - wall_ref) * speed
                while sim.d.time < target and time.perf_counter() < tf + 0.012:
                    sim.step()
                if target - sim.d.time > 0.2:
                    wall_ref, sim_ref = time.perf_counter(), sim.d.time
            sim.t_prev = sim.d.time
            with v.lock():
                sim.update_visuals()
                add_scene_overlays(sim, v.user_scn, LABEL_CYCLE[st["label_i"]])
            frame += 1
            if frame in (20, 90):
                maximize_window()
            vp = v.viewport
            font = mujoco.mjtFontScale.mjFONTSCALE_100 if vp is not None and vp.height > 950 else mujoco.mjtFontScale.mjFONTSCALE_50
            v.set_texts([(font, mujoco.mjtGridPos.mjGRID_TOPLEFT, *hud(sim))])
            if frame % 3 == 0 and vp is not None:
                fit = sim.bench["fit"]
                a = np.array(sorted(fit))
                set_line(f_arm, 0, [0, 80], [PAPER_ARM] * 2, C_GREY, "paper mean")
                set_line(f_arm, 1, [0, 80], [PAPER_ARM + PAPER_SD] * 2, (0.4, 0.4, 0.4), "+/- SD")
                set_line(f_arm, 2, [0, 80], [PAPER_ARM - PAPER_SD] * 2, (0.4, 0.4, 0.4), "")
                set_line(f_arm, 3, a, np.array([fit[x] for x in a]), C_ORANGE, "simulated")
                rows = np.array([(F, tq) for ang, F, tq in sim.bench["results"]]) if sim.bench["results"] else np.zeros((0, 2))
                set_line(f_tf, 0, rows[:, 0] if len(rows) else [], rows[:, 1] if len(rows) else [], C_YELLOW, "samples")
                set_line(f_tf, 1, [0, 90], [0, 0.09 * PAPER_ARM], C_WHITE, "99 mm line")
                w = vp.width // 4
                hgt = int(min(vp.height * 0.32, w * 0.8))
                v.set_figures([(mujoco.MjrRect(vp.left, vp.bottom, w, hgt), f_arm),
                               (mujoco.MjrRect(vp.left + w, vp.bottom, w, hgt), f_tf)])
            v.sync()
            dt = 1 / 60 - (time.perf_counter() - tf)
            if dt > 0:
                time.sleep(dt)
            if autoclose and time.perf_counter() - t0 > autoclose:
                print(f"autoclose: sim {sim.d.time:.1f} s, fitted angles {sorted(sim.bench['fit'])}")
                v.close()
                break


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--headless", action="store_true")
    ap.add_argument("--autoclose", type=float, default=0, help="close the viewer after N s (testing)")
    a = ap.parse_args()
    if a.headless:
        fit = sweep_headless()
        vals = np.array(list(fit.values()))
        for k, v in sorted(fit.items()):
            print(f"  knee {k:2d} deg: moment arm {v:6.2f} mm")
        print(f"mean {vals.mean():.2f} mm, SD {vals.std():.2f} mm   (paper {PAPER_ARM} +/- {PAPER_SD})")
    else:
        run(a.autoclose)
