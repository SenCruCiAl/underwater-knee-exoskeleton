"""
Live MuJoCo-viewer captures of the same experiment runs, paused at the key moments in ../renders/plan.json
(run make_offscreen.py first).

    python make_viewer_shots.py              every case: headless pre-roll in up to 6 processes, one viewer at a time
    python make_viewer_shots.py live_e2      only cases whose name starts with a given prefix

Each case re-runs exactly the offscreen run's exp_common.run(**kwargs) with mujoco.viewer.launch_passive attached
1.5 s (sim) before its first key moment, stepping in real time. At each key physics step it stops stepping,
writes the values into the viewer's text overlay, and captures ONLY the viewer window (Win32 PrintWindow,
PW_RENDERFULLCONTENT). It never grabs the screen. The window is sent behind other windows and focus goes back
to the previous window, so it does not cover the user's work (PrintWindow still gets its full content).
"""
import json
import multiprocessing as mp
import os
import sys
import time

import numpy as np

import wincap

wincap.dpi_aware()                         # before GLFW starts: physical pixels for the capture

import mujoco  # noqa: E402
import mujoco.viewer as mv  # noqa: E402
from PIL import Image  # noqa: E402

import cases  # noqa: E402
from cases import RENDERS, RUNS, ProbeSim  # noqa: E402
import run_sim  # noqa: E402

PRE = 1.5                                  # s of live stepping in the viewer before the first key moment
LIVE = os.path.join(RENDERS, "live.json")
LOCK = None
FONT = mujoco.mjtFontScale.mjFONTSCALE_150
GRID = mujoco.mjtGridPos


class LiveSim(ProbeSim):
    job = ref = None
    held = False                           # this process holds the one-viewer-at-a-time lock

    def __init__(self, **kw):
        self.v, self.captures = None, []
        super().__init__(**kw)

    def step(self):
        super().step()
        j = self.job
        if j is None or self.ctrl_count < j["open"]:
            return
        if self.v is None:
            self._open()
        if self.ctrl_count == j["keys"][0]["step"]:
            self._capture(j["keys"].pop(0))
            if not j["keys"]:
                self._close()
                LiveSim.job = None
        elif self.ctrl_count % 33 == 0:    # ~60 viewer frames per sim second, paced to real time
            self._show()
            lag = self.wall0 + (self.d.time - self.sim0) - time.perf_counter()
            if lag > 0:
                time.sleep(lag)

    def _close(self):
        self.v.close()
        time.sleep(0.5)
        LOCK.release()
        LiveSim.held = False

    def _open(self):
        LOCK.acquire()
        LiveSim.held = True
        prev = wincap.user32.GetForegroundWindow()
        self.v = mv.launch_passive(self.m, self.d, show_left_ui=False, show_right_ui=False)
        self.v.cam.type = mujoco.mjtCamera.mjCAMERA_FIXED
        self.v.cam.fixedcamid = self.m.camera(self.job["camera"]).id
        self.v.opt.flags[mujoco.mjtVisFlag.mjVIS_TENDON] = 1
        self.figs = run_sim.Figures()
        for _ in range(100):
            self.hwnd, self.title = wincap.own_window()
            if self.hwnd:
                break
            time.sleep(0.05)
        wincap.place(self.hwnd, 40, 20, 1720, 1010)
        wincap.user32.SetWindowPos(self.hwnd, 1, 0, 0, 0, 0, 0x0001 | 0x0002 | 0x0010)  # HWND_BOTTOM, no activate
        if prev:
            wincap.user32.SetForegroundWindow(prev)
        self.wall0, self.sim0 = time.perf_counter(), self.d.time

    def _show(self, key=None):
        v = self.v
        with v.lock():
            self.update_visuals()
            run_sim.add_scene_overlays(self, v.user_scn, None)
        run = "LIVE viewer  " + RUNS[self.job["run"]][2].replace("  # ", "\n").replace(", noise", ",\n    noise")  # clear of the plots
        if key is None:
            texts = [(mujoco.mjtFontScale.mjFONTSCALE_100, GRID.mjGRID_TOPLEFT, *run_sim.hud_text(self, 1.0)),
                     (FONT, GRID.mjGRID_TOPRIGHT, self.job["case"], "")]
        else:
            rows = key["rows"]
            texts = [(FONT, GRID.mjGRID_TOPLEFT, "\n".join(["Case", "Key moment"] + [a for a, _, _ in rows]),
                      "\n".join([self.job["case"], key["tag"]] + [b.strip() for _, b, _ in rows])),
                     (FONT, GRID.mjGRID_TOP, "PAUSED", ""),
                     (mujoco.mjtFontScale.mjFONTSCALE_100, GRID.mjGRID_BOTTOMLEFT,
                      f"{run}\nmujoco.viewer.launch_passive, physics step {self.ctrl_count}", "")]
        v.set_texts(texts)
        if v.viewport is not None:
            self.figs.update(self)
            v.set_figures(self.figs.layout(v.viewport)[2:])     # cable force and motor torque, last 4 s
        v.sync()

    def _capture(self, key):
        r, i = self.ref, key["i"]
        same = bool(np.array_equal(self.d.qpos, r["qpos"][i]) and self.legs["R"].T == r["T"][i]
                    and self.legs["R"].tau_motor == r["tau"][i])
        for _ in range(60):                 # paused: no stepping, let the viewer draw the overlay for ~1 s
            self._show(key)
            time.sleep(1 / 60)
        for _ in range(3):
            ok, img = wincap.capture(self.hwnd)
            valid = ok and wincap.looks_valid(img)
            if valid:
                break
            time.sleep(0.5)
        Image.fromarray(img).save(os.path.join(RENDERS, key["file"]))
        self.captures.append(dict(file=key["file"], w=img.shape[1], h=img.shape[0], title=self.title,
                                  valid=bool(valid), state_match=same, t=float(self.d.time)))
        print(f"  {key['file']}: {img.shape[1]}x{img.shape[0]} valid={valid} state_match={same}", flush=True)


def init(lock):
    global LOCK
    LOCK = lock


def shoot(job):
    cases.exp_common.ProbeSim = LiveSim     # run() instantiates exp_common.ProbeSim
    LiveSim.ref = cases.load(job["run"])
    LiveSim.job = dict(job, keys=list(job["keys"]), open=job["keys"][0]["step"] - int(PRE / 5e-4))
    try:
        sim, summary = cases.exp_common.run(**RUNS[job["run"]][1]())
    finally:                                 # failed mid-capture: free the viewer slot for the other cases
        if LiveSim.held:
            LOCK.release()
            LiveSim.held = False
    ref = {k: v for k, v in LiveSim.ref["summary"].items() if k != "chatter_40_60s"}
    match = json.loads(json.dumps(summary, default=float)) == ref
    return dict(name=job["name"], captures=sim.captures, summary_match=match)


def main(prefixes):
    plan = json.load(open(os.path.join(RENDERS, "plan.json")))
    jobs = [x for x in plan["live"] if not prefixes or any(x["name"].startswith(p) for p in prefixes)]
    old = {x["name"]: x for x in json.load(open(LIVE))} if os.path.exists(LIVE) else {}
    with mp.Pool(min(6, len(jobs)), initializer=init, initargs=(mp.Lock(),)) as pool:
        for res in pool.imap_unordered(shoot, jobs):
            print(res["name"], "summary_match", res["summary_match"], flush=True)
            old[res["name"]] = res
            json.dump(list(old.values()), open(LIVE, "w"), indent=1)
    cases.write_manifest()


if __name__ == "__main__":
    main(sys.argv[1:])
