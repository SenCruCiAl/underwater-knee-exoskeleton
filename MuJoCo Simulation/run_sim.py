"""
Interactive 3D simulation of the underwater knee exoskeleton (MuJoCo viewer).

    python run_sim.py                 open the simulator
    python run_sim.py --record out.mp4 --seconds 20 --camera overview [--explode 0.6]   render a video

In the viewer:
  Right panel > Control      SET_* sliders: mode, F_pk, assist timing, kinematics, noise, exploded view, opacity
  F9  cycle mode  (No exo -> Assist off -> Assist on)        F10  cycle camera
  F11 part labels (leg / actuator / diver gear / off)   F12 exploded view on/off   F8 plots on/off
  [ / ]  F_pk -/+ 20 N        Space pause    Backspace reset    - / =  slower / faster (viewer)
  0 / 1 / 2  hide/show the diver / exo hardware / capsule shells (geom groups)
  Ctrl + right-drag on a body: push it (the servos and the exo react)
"""
import argparse
import time

import mujoco
import mujoco.viewer as mv
import numpy as np

from exo_params import BODY_MASS, COND_LABEL, CTRL, TAU_PEAK, TAU_RATED, TORQUE_PAPER
from exo_sim import ExoSim, MODE_COND

KEY_F8, KEY_F9, KEY_F10, KEY_F11, KEY_F12 = 297, 298, 299, 300, 301
KEY_LBRACKET, KEY_RBRACKET = 91, 93
CAMERAS = ["free", "overview", "knee_closeup_R", "actuators", "side", "from_behind"]
LABEL_SETS = {
    "leg parts": ("thighcuff", "shankcuff", "rail", "terminal", "loadcell", "imu_t", "imu_s", "chain", "loop", "fin"),
    "actuator parts": ("capsule", "battery", "driver", "mcu", "motor", "ring", "disc", "pulley", "tspring", "stop",
                       "seal", "sheathport", "switch", "port0", "port1", "port2", "torque_sensor", "mech_knee"),
    "diver gear": ("tank", "bcd", "frame", "belt", "fin", "loop", "capsule"),
}
LABEL_CYCLE = ["leg parts", "actuator parts", "diver gear", None]
C_ORANGE, C_CYAN, C_GREY, C_WHITE = (1.0, 0.55, 0.1), (0.2, 0.8, 1.0), (0.6, 0.6, 0.6), (0.95, 0.95, 0.95)
C_BLUE, C_RED, C_YELLOW = (0.35, 0.55, 1.0), (1.0, 0.25, 0.2), (1.0, 0.85, 0.2)


# ------------------------------------------------------------------------------------------------ overlays
def label_key(site):
    k = site[4:]
    return k[:-2] if k.endswith(("_R", "_L")) else k


def add_scene_overlays(sim, scn, labels_on, clear=True):
    """Part labels + a force arrow along the cable at each load cell, appended to a scene."""
    m, d = sim.m, sim.d
    if clear:
        scn.ngeom = 0

    def add(gtype, size, pos, rgba, label=None):
        if scn.ngeom >= scn.maxgeom:
            return None
        g = scn.geoms[scn.ngeom]
        mujoco.mjv_initGeom(g, gtype, np.asarray(size, float), np.asarray(pos, float), np.eye(3).ravel(),
                            np.asarray(rgba, np.float32))
        if label:
            g.label = label[:99]
        scn.ngeom += 1
        return g

    if sim.mode != 0:
        for leg in sim.legs.values():
            if leg.T < 2:
                continue
            p0 = d.site_xpos[m.site(f"loadcell_{leg.S}").id]
            k = d.xpos[leg.b_shank]
            u = k - p0
            u = u - np.dot(u, d.xmat[leg.b_shank].reshape(3, 3)[:, 1]) * d.xmat[leg.b_shank].reshape(3, 3)[:, 1]
            u /= np.linalg.norm(u) + 1e-9
            if scn.ngeom < scn.maxgeom:
                g = scn.geoms[scn.ngeom]
                mujoco.mjv_initGeom(g, mujoco.mjtGeom.mjGEOM_ARROW, np.zeros(3), np.zeros(3), np.eye(3).ravel(),
                                    np.array([1, 0.2, 0.1, 0.9], np.float32))
                mujoco.mjv_connector(g, mujoco.mjtGeom.mjGEOM_ARROW, 0.004, p0 - 0.012 * np.cross(u, [0, 1, 0]),
                                     p0 + u * (0.02 + 0.0009 * leg.T))
                scn.ngeom += 1
    if labels_on:
        wanted = LABEL_SETS[labels_on] if isinstance(labels_on, str) else None
        hide_exo = sim.mode == 0
        for site, text in sim.labels.items():
            if site.endswith("_L"):
                continue                                        # label one side only
            if wanted is not None and label_key(site) not in wanted:
                continue
            sid = m.site(site).id
            if hide_exo and not any(w in site for w in ("tank", "bcd", "fin")):
                continue
            pos = d.site_xpos[sid]
            add(mujoco.mjtGeom.mjGEOM_SPHERE, [0.004, 0, 0], pos, [1, 0.9, 0.2, 1])
            add(mujoco.mjtGeom.mjGEOM_LABEL, [0.02, 0, 0], pos, [1, 1, 1, 1], text)


def hud_text(sim, speed):
    d = sim.d
    leg = sim.legs["R"]
    st = sim.stats("R")
    cond = sim.cond()
    clutch = "ENGAGED" if d.qpos[leg.q_pul] < 0.02 else "free (transparent)"
    if sim.mode == 0:
        clutch = "exo removed"
    trig = np.median(leg.trigger_phases[-10:]) if leg.trigger_phases else float("nan")
    F = leg.ctrl.F_at_keys
    rows = [
        ("MODE", f"{COND_LABEL[cond]}   (kinematics: {sim.kin_cond().replace('_', ' ')})"),
        ("Time | kick (R)", f"{d.time:5.1f} s  x{speed:.2f} | #{leg.kick.n} at {leg.kick.phase*100:3.0f} %"),
        ("Knee angle (IMU)", f"{leg.knee_meas:5.1f} deg"),
        ("Cable force", f"{leg.T:5.0f} N   (F_pk target {sim.param('SET_Fpk_target_N'):.0f} N)"),
        ("Exo knee torque", f"{leg.tau_exo/BODY_MASS:5.3f} N*m/kg  ({leg.tau_exo:4.1f} N*m)"),
        ("Knee-extensor muscle", f"{max(leg.tau_muscle, 0):5.1f} N*m"),
        ("Motor torque", f"{leg.tau_motor:5.1f} N*m  (rated 8, peak 16)"),
        ("Clutch", clutch),
        ("Controller", f"p {min(leg.ctrl.p, 999):3.0f} %  T* {leg.ctrl.T_est:4.2f} s  trigger {trig:4.1f} % of kick"),
        ("Force @ key points", f"{F[0]:3.0f} / {F[1]:3.0f} / {F[2]:3.0f} N"),
        ("Battery R / L", f"{sim.battery_pct('R'):5.2f} / {sim.battery_pct('L'):5.2f} %"),
        ("Extensor peak|avg", "last kicks, right leg (vs NO EXO)"),
    ]
    base = st.get("no_exo")
    for c in ("no_exo", "assist_off", "assist_on"):
        if c not in st:
            rows.append((f"  {COND_LABEL[c][:10]}", "-- select this mode to measure --"))
            continue
        s = st[c]
        rel = ""
        if base and c != "no_exo":
            rel = (f"   ({100*(s['muscle_peak_strike']/base['muscle_peak_strike']-1):+.0f} % | "
                   f"{100*(s['muscle_avg']/base['muscle_avg']-1):+.0f} %)")
        rows.append((f"  {COND_LABEL[c][:10]}", f"{s['muscle_peak_strike']:5.1f} | {s['muscle_avg']:4.1f} N*m{rel}"))
    return "\n".join(r[0] for r in rows), "\n".join(r[1] for r in rows)


HELP = ("Control panel\nF9\nF10\nF11\nF12\nF8\n[  ]\nSpace\nBackspace\nTab\n0 / 1 / 2\nCtrl+R-drag",
        "SET_* sliders (right)\ncycle mode\ncamera (+ labels)\nlabel set\nexploded view\nplots\nF_pk -/+ 20 N\npause\nreset\nleft panel\n"
        "hide diver / exo / shells\npush a body")


def maximize_window(title_prefix="MuJoCo"):
    """Windows only: maximise the viewer window so the plots and HUD have room."""
    try:
        import ctypes
        from ctypes import wintypes
        user32 = ctypes.windll.user32
        hits = []

        @ctypes.WINFUNCTYPE(ctypes.c_bool, wintypes.HWND, wintypes.LPARAM)
        def cb(hwnd, _):
            n = user32.GetWindowTextLengthW(hwnd)
            if n:
                buf = ctypes.create_unicode_buffer(n + 1)
                user32.GetWindowTextW(hwnd, buf, n + 1)
                if buf.value.startswith(title_prefix):
                    hits.append(hwnd)
            return True

        user32.EnumWindows(cb, 0)
        for h in hits:
            user32.ShowWindow(h, 3)                      # SW_MAXIMIZE
        return bool(hits)
    except Exception:
        return False

# ------------------------------------------------------------------------------------------------ figures
def new_fig(title, xlabel, yrange, xrange=(0, 100), yfmt="%.0f", ygrid=5):
    f = mujoco.MjvFigure()
    mujoco.mjv_defaultFigure(f)
    f.title, f.xlabel = title, xlabel
    f.figurergba[:] = (0.02, 0.05, 0.09, 0.78)
    f.panergba[:] = (0.04, 0.08, 0.13, 0.9)
    f.gridsize[:] = (5, ygrid)
    f.xformat, f.yformat = "%.0f", yfmt
    f.range[0][:] = xrange
    f.range[1][:] = yrange
    f.flg_extend = 1
    f.flg_legend = 1
    f.legendrgba[:] = (0.0, 0.0, 0.0, 0.4)
    return f


def set_line(f, i, x, y, rgb, name):
    n = min(len(x), 1000)
    f.linepnt[i] = n
    if n:
        f.linedata[i][0:2 * n:2] = x[-n:]
        f.linedata[i][1:2 * n:2] = y[-n:]
    f.linergb[i] = rgb
    f.linename[i] = name


class Figures:
    def __init__(self):
        self.torque = new_fig("Exo knee torque [N*m/kg] vs kick phase", "kick phase (%)", (0, 0.3), yfmt="%.2f", ygrid=4)
        self.muscle = new_fig("Knee muscle torque [N*m] (+ = extensor)", "kick phase (%)", (-150, 150), ygrid=7)
        self.cable = new_fig("Cable force [N], last 4 s", "time (s)", (0, 300), (-4, 0), ygrid=4)
        self.motor = new_fig("Motor output torque [N*m], last 4 s", "time (s)", (-20, 20), (-4, 0), ygrid=5)
        self.ph = np.arange(101)
        self.paper = TORQUE_PAPER(self.ph)

    def update(self, sim):
        leg = sim.legs["R"]
        on = leg.last.get("assist_on")
        cur = leg.cnt > 0
        set_line(self.torque, 0, self.ph, self.paper, C_GREY, "paper Fig.10b")
        if on is not None:
            set_line(self.torque, 1, self.ph, on["exo"], C_ORANGE, "last kick")
        else:
            set_line(self.torque, 1, [], [], C_ORANGE, "last kick")
        cx = self.ph[cur]
        set_line(self.torque, 2, cx, leg.acc["exo"][cur] / leg.cnt[cur], C_YELLOW, "this kick")
        self.torque.range[1][1] = max(0.3, 1.15 * sim.param("SET_Fpk_target_N") * 0.099 / BODY_MASS)
        for i, (c, rgb) in enumerate((("no_exo", C_GREY), ("assist_off", C_BLUE), ("assist_on", C_ORANGE))):
            cv = leg.last.get(c)
            set_line(self.muscle, i, self.ph if cv is not None else [], cv["muscle"] if cv is not None else [],
                     rgb, COND_LABEL[c][:10])
        h = sim.hist
        if h["t"]:
            t = np.array(h["t"]) - h["t"][-1]
            set_line(self.cable, 0, t, np.array(h["T_R"]), C_ORANGE, "right")
            set_line(self.cable, 1, t, np.array(h["T_L"]), C_CYAN, "left")
            set_line(self.cable, 2, t, np.array(h["Ftgt"]), C_WHITE, "F_pk target")
            set_line(self.motor, 0, t, np.array(h["tm_R"]), C_ORANGE, "right")
            set_line(self.motor, 1, t, np.array(h["tm_L"]), C_CYAN, "left")
            ends = np.array([t[0], t[-1]])
            set_line(self.motor, 2, ends, np.array([TAU_RATED] * 2), C_YELLOW, "rated 8")
            set_line(self.motor, 3, ends, np.array([TAU_PEAK] * 2), C_RED, "peak 16")
            set_line(self.motor, 4, ends, -np.array([TAU_RATED] * 2), C_YELLOW, "")
            set_line(self.motor, 5, ends, -np.array([TAU_PEAK] * 2), C_RED, "")

    def layout(self, vp):
        w = vp.width // 4
        h = int(min(vp.height * 0.30, w * 0.75))
        figs = [self.torque, self.muscle, self.cable, self.motor]
        return [(mujoco.MjrRect(vp.left + i * w, vp.bottom, w, h), f) for i, f in enumerate(figs)]


# ------------------------------------------------------------------------------------------------ viewer app
class App:
    def __init__(self, autoclose=0.0):
        self.sim = ExoSim("diver")
        self.autoclose = autoclose
        self.label_i, self.figs_on = LABEL_CYCLE.index(None), True
        self.cam_i = 0
        self.pending = []

    def key(self, keycode):
        self.pending.append(keycode)

    def handle_keys(self, v):
        sim = self.sim
        while self.pending:
            k = self.pending.pop(0)
            if k == KEY_F9:
                sim.set_param("SET_mode_0noexo_1off_2on", (sim.mode + 1) % 3)
            elif k == KEY_F10:
                self.cam_i = (self.cam_i + 1) % len(CAMERAS)
                self.apply_camera(v)
                auto = {"knee_closeup_R": "leg parts", "actuators": "actuator parts"}.get(CAMERAS[self.cam_i])
                self.label_i = LABEL_CYCLE.index(auto) if auto else LABEL_CYCLE.index(None)
            elif k == KEY_F11:
                self.label_i = (self.label_i + 1) % len(LABEL_CYCLE)
            elif k == KEY_F12:
                sim.set_param("SET_exploded_view", 0.0 if sim.param("SET_exploded_view") > 0.5 else 1.0)
            elif k == KEY_F8:
                self.figs_on = not self.figs_on
                if not self.figs_on:
                    v.clear_figures()
            elif k in (KEY_LBRACKET, KEY_RBRACKET):
                F = sim.param("SET_Fpk_target_N") + (20 if k == KEY_RBRACKET else -20)
                sim.set_param("SET_Fpk_target_N", float(np.clip(F, 0, 320)))

    def apply_camera(self, v):
        name = CAMERAS[self.cam_i]
        if name == "free":
            v.cam.type = mujoco.mjtCamera.mjCAMERA_FREE
            v.cam.lookat[:] = (-0.45, 0.0, 0.0)
            v.cam.distance, v.cam.azimuth, v.cam.elevation = 2.0, 115.0, -15.0
        else:
            v.cam.type = mujoco.mjtCamera.mjCAMERA_FIXED
            v.cam.fixedcamid = self.sim.m.camera(name).id

    def run(self):
        sim = self.sim
        figs = Figures()
        with mv.launch_passive(sim.m, sim.d, key_callback=self.key, show_left_ui=False) as v:
            self.apply_camera(v)
            v.opt.flags[mujoco.mjtVisFlag.mjVIS_TENDON] = 1
            wall_ref, sim_ref = time.perf_counter(), sim.d.time
            last_time, frame = sim.d.time, 0
            t_start = time.perf_counter()
            speed = 1.0
            while v.is_running():
                t_frame = time.perf_counter()
                h = v._get_sim()
                paused = h is not None and not h.run
                if h is not None:
                    speed = mv.PERCENT_REALTIME[h.real_time_index] / 100.0
                self.handle_keys(v)
                if sim.d.time < last_time - 1e-9:          # Backspace reset from the viewer
                    sim.reset()
                    wall_ref, sim_ref = time.perf_counter(), sim.d.time
                if paused:
                    mujoco.mj_forward(sim.m, sim.d)
                    wall_ref, sim_ref = time.perf_counter(), sim.d.time
                else:
                    target = sim_ref + (time.perf_counter() - wall_ref) * speed
                    budget = t_frame + 0.75 / 60
                    while sim.d.time < target and time.perf_counter() < budget:
                        sim.step()
                    if target - sim.d.time > 0.2:           # can't keep up: drop real time, keep smooth
                        wall_ref, sim_ref = time.perf_counter(), sim.d.time
                last_time = sim.d.time
                with v.lock():
                    sim.update_visuals()
                    add_scene_overlays(sim, v.user_scn, LABEL_CYCLE[self.label_i])
                frame += 1
                if frame == 20 or frame == 90:
                    maximize_window()
                vp = v.viewport
                big = vp is not None and vp.height > 950
                font = mujoco.mjtFontScale.mjFONTSCALE_100 if big else mujoco.mjtFontScale.mjFONTSCALE_50
                t1, t2 = hud_text(sim, speed)
                texts = [(font, mujoco.mjtGridPos.mjGRID_TOPLEFT, t1, t2)]
                if paused or time.perf_counter() - t_start < 25:
                    texts.append((font, mujoco.mjtGridPos.mjGRID_TOPRIGHT, *HELP))
                if paused:
                    texts.append((mujoco.mjtFontScale.mjFONTSCALE_150, mujoco.mjtGridPos.mjGRID_TOP, "PAUSED", ""))
                v.set_texts(texts)
                if self.figs_on and frame % 3 == 0 and v.viewport is not None:
                    figs.update(sim)
                    v.set_figures(figs.layout(v.viewport))
                v.sync()
                dt = 1 / 60 - (time.perf_counter() - t_frame)
                if dt > 0:
                    time.sleep(dt)
                if self.autoclose and time.perf_counter() - t_start > self.autoclose:
                    print(f"autoclose: sim time {sim.d.time:.2f} s in {time.perf_counter()-t_start:.2f} s wall, "
                          f"{frame} frames, right-leg kicks {sim.legs['R'].kick.n}")
                    v.close()
                    break


# ------------------------------------------------------------------------------------------------ video
def record(path, seconds, camera, explode, mode, width=1280, height=720, fps=30, labels="leg parts", warmup=30.0):
    import imageio
    from PIL import Image, ImageDraw, ImageFont
    sim = ExoSim("diver")
    sim.reset(overrides={"SET_mode_0noexo_1off_2on": mode, "SET_exploded_view": explode})
    for _ in range(int(warmup / sim.dt)):            # let the force iteration converge first
        sim.step()
    r = mujoco.Renderer(sim.m, height, width)
    opt = mujoco.MjvOption()
    opt.flags[mujoco.mjtVisFlag.mjVIS_TENDON] = 1
    try:
        font = ImageFont.truetype("consola.ttf", 15)
    except OSError:
        font = ImageFont.load_default()
    w = imageio.get_writer(path, fps=fps, quality=8, macro_block_size=8)
    steps_per_frame = int(round(1 / fps / sim.dt))
    for fi in range(int(seconds * fps)):
        for _ in range(steps_per_frame):
            sim.step()
        sim.update_visuals()
        if camera == "free":
            cam = mujoco.MjvCamera()
            cam.lookat[:] = (-0.45, 0, 0.0)
            cam.distance, cam.azimuth, cam.elevation = 2.0, 115 + 35 * np.sin(2 * np.pi * fi / fps / 16), -15
            r.update_scene(sim.d, cam, opt)
        else:
            r.update_scene(sim.d, camera, opt)
        add_scene_overlays(sim, r.scene, labels, clear=False)
        img = Image.fromarray(r.render())
        dr = ImageDraw.Draw(img)
        t1, t2 = hud_text(sim, 1.0)
        lines = [f"{a:<26s}{b}" for a, b in zip(t1.split("\n"), t2.split("\n"))][:16]
        dr.rectangle([8, 8, 470, 18 * len(lines) + 16], fill=(5, 12, 22))
        dr.multiline_text((14, 12), "\n".join(lines), fill=(235, 235, 235), font=font, spacing=3)
        w.append_data(np.asarray(img))
    w.close()
    print("wrote", path)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--record", help="write an MP4 instead of opening the viewer")
    ap.add_argument("--seconds", type=float, default=15)
    ap.add_argument("--camera", default="overview", choices=CAMERAS)
    ap.add_argument("--explode", type=float, default=0.0)
    ap.add_argument("--mode", type=int, default=2, choices=[0, 1, 2])
    ap.add_argument("--labels", default="leg parts", choices=[k for k in LABEL_CYCLE if k] + ["none"])
    ap.add_argument("--warmup", type=float, default=30, help="simulated seconds before recording starts")
    ap.add_argument("--autoclose", type=float, default=0, help="close the viewer after N s (testing)")
    a = ap.parse_args()
    if a.record:
        record(a.record, a.seconds, a.camera, a.explode, a.mode, labels=None if a.labels == "none" else a.labels,
               warmup=a.warmup)
    else:
        App(a.autoclose).run()
