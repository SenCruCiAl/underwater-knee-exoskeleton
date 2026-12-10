"""
Generates the MJCF scenes:
  exo_diver.xml  prone diver doing flutter kicks in a 0.457 m/s flow, bilateral exosuit
  exo_bench.xml  the paper's benchtop moment-arm rig (Fig. 6a): mechanical leg + one exo side
and labels.json (part names shown by the label overlay).

Frames: x = toward the diver's head, z = up (the diver's back), y = diver's left.
Leg segments point along -x; knee flexion lifts the foot (+z); the exo cable runs on the
anterior side (-z) of the knee at R_KNEE from the knee axis.

Run:  python build_scene.py
"""
import json
import os

import numpy as np

from exo_params import (R_KNEE, R_PULLEY, J_ROTOR, GEAR_RATIO, F_PRETENSION, SPRING_RATE, THIGH_L, SHANK_L,
                        HIP_Y, SWIM_SPEED, RHO_WATER, VISC_WATER, S_LOADCELL, S_TERMINAL, N_MODULES, MODULE_PITCH,
                        TAU_PEAK)

HERE = os.path.dirname(os.path.abspath(__file__))
LABELS = {}          # site name -> text


def f(*v):
    return " ".join(f"{x:.6g}" for x in v)


def label(site, text):
    LABELS[site] = text


# ------------------------------------------------------------------------------------------------
ASSETS = """
  <asset>
    <texture name="sky" type="skybox" builtin="gradient" rgb1="0.20 0.55 0.75" rgb2="0.01 0.08 0.18" width="512" height="512"/>
    <texture name="tiles" type="2d" builtin="checker" rgb1="0.80 0.92 0.97" rgb2="0.62 0.82 0.92" width="512" height="512" mark="edge" markrgb="0.35 0.55 0.65"/>
    <texture name="grid" type="2d" builtin="checker" rgb1="0.82 0.82 0.80" rgb2="0.74 0.74 0.72" width="512" height="512"/>
    <material name="pool" texture="tiles" texrepeat="16 16" reflectance="0.15"/>
    <material name="lab_floor" texture="grid" texrepeat="10 10" reflectance="0.1"/>
    <material name="neoprene" rgba="0.10 0.11 0.13 1" specular="0.2" shininess="0.2"/>
    <material name="neoprene_blue" rgba="0.08 0.22 0.45 1" specular="0.2"/>
    <material name="skin" rgba="0.85 0.68 0.56 1"/>
    <material name="fin" rgba="0.05 0.30 0.85 1" specular="0.4" shininess="0.6"/>
    <material name="fin_pocket" rgba="0.08 0.08 0.10 1"/>
    <material name="tank" rgba="0.95 0.78 0.10 1" specular="0.7" shininess="0.8"/>
    <material name="bcd" rgba="0.13 0.14 0.17 1" specular="0.1"/>
    <material name="nylon" rgba="0.88 0.88 0.84 1"/>
    <material name="alu" rgba="0.74 0.76 0.79 1" specular="0.9" shininess="0.9" reflectance="0.15"/>
    <material name="alu_glass" rgba="0.70 0.74 0.80 0.30" specular="0.9" shininess="0.9"/>
    <material name="cover_glass" rgba="0.15 0.15 0.18 0.35" specular="0.6"/>
    <material name="steel" rgba="0.62 0.64 0.66 1" specular="1" shininess="0.9" reflectance="0.2"/>
    <material name="dark_steel" rgba="0.28 0.29 0.31 1" specular="0.8" shininess="0.8"/>
    <material name="brass" rgba="0.80 0.62 0.25 1" specular="1" shininess="0.9"/>
    <material name="copper" rgba="0.80 0.45 0.25 1" specular="1" shininess="0.9"/>
    <material name="windings" rgba="0.78 0.40 0.18 0.45" specular="0.8"/>
    <material name="magnet_n" rgba="0.80 0.15 0.15 1"/>
    <material name="magnet_s" rgba="0.15 0.25 0.80 1"/>
    <material name="disc_green" rgba="0.20 0.80 0.35 1" specular="0.5"/>
    <material name="pulley_teal" rgba="0.20 0.75 0.65 1" specular="0.6"/>
    <material name="spring" rgba="0.35 0.45 0.95 1" specular="1" shininess="1"/>
    <material name="block_red" rgba="0.90 0.25 0.12 1"/>
    <material name="block_orange" rgba="0.98 0.55 0.10 1"/>
    <material name="rubber" rgba="0.05 0.05 0.05 1"/>
    <material name="tpu" rgba="0.12 0.12 0.13 1" specular="0.15" shininess="0.1"/>
    <material name="strap" rgba="0.20 0.22 0.26 1"/>
    <material name="imu" rgba="0.98 0.45 0.05 1" specular="0.4"/>
    <material name="loadcell" rgba="0.75 0.78 0.80 1" specular="1"/>
    <material name="pcb" rgba="0.05 0.45 0.20 1"/>
    <material name="chip" rgba="0.08 0.08 0.08 1"/>
    <material name="battery" rgba="0.10 0.35 0.75 1" specular="0.4"/>
    <material name="lemo" rgba="0.70 0.70 0.72 1" specular="1"/>
    <material name="rail" rgba="0.55 0.57 0.60 1" specular="1"/>
    <material name="slider" rgba="0.15 0.45 0.95 1" specular="0.7"/>
    <material name="table" rgba="0.45 0.33 0.22 1"/>
    <material name="frame" rgba="0.35 0.36 0.38 1" specular="0.8"/>
    <material name="surface" rgba="0.55 0.80 0.95 0.12"/>
    <material name="lane" rgba="0.05 0.12 0.35 1"/>
""" + "".join(f'    <mesh name="{n}" file="{n}.stl"/>\n' for n in (
    "sun_gear", "planet_gear", "ring_gear", "carrier_plate", "driving_disc", "cable_pulley", "torsion_spring",
    "cover_dish", "capsule_shell", "capsule_lid", "thigh_cuff", "shank_cuff", "thigh_strap", "shank_strap",
    "bcd_jacket", "thigh_flesh", "shank_flesh", "torso_flesh", "fin_blade", "fin_pocket",
    "hinge_bracket")) + """    <mesh name="waist_belt" file="waist_belt.stl" scale="1 1.2 1"/>
  </asset>
"""

DEFAULTS = """
  <default>
    <geom contype="0" conaffinity="0" group="1"/>
    <site group="4" size="0.004" rgba="1 0 1 0.6"/>
    <default class="body"><geom group="0" material="neoprene"/></default>
    <default class="shell"><geom group="2"/></default>
    <default class="fluid"><geom group="3" rgba="0.3 0.6 1 0.15" fluidshape="ellipsoid"/></default>
    <default class="internal"><geom fluidshape="ellipsoid" fluidcoef="0 0 0 0 0"/></default>
  </default>
"""

ANG_DRIVE = np.radians(150.0)          # driving-block angle on the disc
BLOCK_GAP = 0.25                       # rad between block centres when the clutch is engaged


# ------------------------------------------------------------------------------------------------
# Actuation system (Fig. 2 / Fig. 3). Capsule frame: drum axis = +z, lid top at z = 0.004.
# ------------------------------------------------------------------------------------------------
def capsule_xml(S, pos):
    rb = 0.034                                        # block radius
    ad, ap = ANG_DRIVE, ANG_DRIVE + BLOCK_GAP
    stop_ang = ANG_DRIVE - 4.15 - BLOCK_GAP           # end stop just behind the disc's lower limit (-4.1 rad)
    magnets = "".join(
        f'<geom type="box" size="0.004 0.0025 0.012" pos="{f(0.0285*np.cos(a), 0.0285*np.sin(a), -0.008)}" '
        f'euler="0 0 {a:.4f}" material="{"magnet_n" if k % 2 else "magnet_s"}"/>'
        for k, a in enumerate(np.linspace(0, 2 * np.pi, 8, endpoint=False)))
    rc = (12 + 24) * 1.2e-3 / 2                       # carrier radius (sun + planet pitch radii)
    planets = "".join(f"""
          <body name="planet_{S}{k}" pos="{f(rc*np.cos(a), rc*np.sin(a), -0.007)}">
            <joint name="planet_{S}{k}" type="hinge" axis="0 0 1"/>
            <inertial pos="0 0 0" mass="0.01" diaginertia="1e-6 1e-6 1e-6"/>
            <geom class="internal" type="mesh" mesh="planet_gear" material="steel"/>
          </body>""" for k, a in enumerate(np.radians([60, 180, 300])))
    pins = "".join(f'<geom class="internal" type="cylinder" size="0.0025 0.008" pos="{f(rc*np.cos(a), rc*np.sin(a), -0.004)}" material="dark_steel"/>'
                   for a in np.radians([60, 180, 300]))
    ports = "".join(f'<geom type="cylinder" size="0.0055 0.008" pos="{f(x, y, 0.010)}" material="lemo"/>'
                    f'<geom type="cylinder" size="0.0035 0.003" pos="{f(x, y, 0.020)}" material="rubber"/>'
                    for x, y in ((-0.135, 0.030), (-0.115, 0.030), (-0.095, 0.030)))
    for i, n in enumerate(["Force-signal port (load cell)", "Kinematic port (IMUs)", "COM port (Wi-Fi/SD module)"]):
        label(f"lbl_port{i}_{S}", n)
    for nm, t in (("capsule", "Waterproof CNC aluminium capsule (0.5 MPa / 50 m)"),
                  ("battery", "Li-ion battery 48 V 2600 mAh"), ("driver", "Motor driver"),
                  ("mcu", "STM32H743 controller, 200 Hz loop"), ("motor", "BLDC motor (312 W)"),
                  ("ring", "6:1 planetary reducer (ring fixed)"), ("disc", "Driving disc + driving block"),
                  ("pulley", "Cable pulley r = 43.5 mm + driven block"), ("tspring", "Pretensioned spiral torsion spring"),
                  ("stop", "End stop"), ("seal", "Rotary seal + O-ring"), ("sheathport", "Bowden sheath exit"),
                  ("switch", "Contactless magnetic ON/OFF switch")):
        label(f"lbl_{nm}_{S}", t)
    return f"""
      <body name="capsule_{S}" pos="{f(*pos)}">
        <geom class="shell" type="mesh" mesh="capsule_shell" material="alu_glass" name="shell_{S}"/>
        <geom class="shell" type="mesh" mesh="capsule_lid" material="alu_glass" name="lid_{S}"/>
        <geom type="box" size="0.040 0.044 0.024" pos="-0.100 0 -0.046" material="battery" name="battery_{S}"/>
        <geom type="box" size="0.022 0.040 0.0012" pos="-0.035 0 -0.066" material="pcb"/>
        <geom type="box" size="0.008 0.010 0.003" pos="-0.035 0.012 -0.0625" material="chip"/>
        <geom type="box" size="0.032 0.038 0.0012" pos="-0.100 0 -0.016" material="pcb"/>
        <geom type="box" size="0.009 0.009 0.0018" pos="-0.095 -0.010 -0.0135" material="chip"/>
        <geom type="box" size="0.010 0.006 0.0015" pos="-0.122 0.020 -0.0135" material="lemo"/>
        {ports}
        <geom type="cylinder" size="0.006 0.004" pos="-0.135 -0.030 0.007" material="block_red"/>
        <geom type="cylinder" size="0.008 0.002" pos="-0.070 -0.035 0.006" material="rubber"/>
        <geom type="cylinder" size="0.034 0.017" pos="0 0 -0.052" material="windings" name="stator_{S}"/>
        <geom class="internal" type="mesh" mesh="ring_gear" pos="0 0 -0.024" material="dark_steel"/>
        <geom type="cylinder" size="0.012 0.0025" pos="0 0 0.0015" material="rubber"/>
        <geom type="box" size="0.004 0.004 0.004" pos="{f(rb*np.cos(stop_ang), rb*np.sin(stop_ang), 0.011)}" euler="0 0 {stop_ang:.4f}" material="dark_steel"/>
        <geom type="cylinder" size="0.006 0.011" pos="-0.030 -0.0435 0.016" euler="0 1.5708 0" material="lemo"/>
        <geom class="shell" type="mesh" mesh="cover_dish" pos="0 0 0.036" material="cover_glass" name="cover_{S}"/>
        <site name="cable_tan_{S}" pos="0 -0.0435 0.016"/>
        <site name="port_{S}" pos="-0.042 -0.0435 0.016"/>
        <site name="lbl_capsule_{S}" pos="-0.15 -0.05 0.0"/>
        <site name="lbl_battery_{S}" pos="-0.100 0.044 -0.04"/>
        <site name="lbl_driver_{S}" pos="-0.035 -0.04 -0.066"/>
        <site name="lbl_mcu_{S}" pos="-0.095 -0.035 -0.016"/>
        <site name="lbl_motor_{S}" pos="0.034 0 -0.052"/>
        <site name="lbl_ring_{S}" pos="0.036 0.01 -0.024"/>
        <site name="lbl_stop_{S}" pos="{f(rb*np.cos(stop_ang), rb*np.sin(stop_ang), 0.015)}"/>
        <site name="lbl_seal_{S}" pos="0.012 0 0.003"/>
        <site name="lbl_sheathport_{S}" pos="-0.042 -0.0435 0.016"/>
        <site name="lbl_switch_{S}" pos="-0.135 -0.030 0.011"/>
        {"".join(f'<site name="lbl_port{i}_{S}" pos="{f(x, y, 0.021)}"/>' for i, (x, y) in enumerate(((-0.135, 0.030), (-0.115, 0.030), (-0.095, 0.030))))}
        <body name="rotor_{S}" pos="0 0 -0.045">
          <joint name="rotor_{S}" type="hinge" axis="0 0 1"/>
          <inertial pos="0 0 0" mass="0.01" diaginertia="1e-6 1e-6 1e-6"/>
          <geom class="internal" type="cylinder" size="0.026 0.014" pos="0 0 -0.008" material="dark_steel"/>
          {magnets}
          <geom class="internal" type="cylinder" size="0.003 0.014" pos="0 0 0.012" material="steel"/>
          <geom class="internal" type="mesh" mesh="sun_gear" pos="0 0 0.021" material="steel"/>
        </body>
        <body name="carrier_{S}" pos="0 0 -0.017">
          <joint name="carrier_{S}" type="hinge" axis="0 0 1" range="-4.1 0.6" armature="{GEAR_RATIO**2*J_ROTOR:.6g}" damping="0.002"/>
          <inertial pos="0 0 0.01" mass="0.10" diaginertia="4e-5 4e-5 4e-5"/>
          <geom class="internal" type="mesh" mesh="carrier_plate" pos="0 0 -0.0005" material="steel"/>
          {pins}
          <geom type="cylinder" size="0.006 0.015" pos="0 0 0.012" material="steel"/>
          <geom type="mesh" mesh="driving_disc" pos="0 0 0.024" material="disc_green" name="disc_{S}"/>
          <geom type="box" size="0.004 0.004 0.0035" pos="{f(rb*np.cos(ad), rb*np.sin(ad), 0.0285)}" euler="0 0 {ad:.4f}" material="block_red"/>
          <site name="lbl_disc_{S}" pos="{f(rb*np.cos(ad), rb*np.sin(ad), 0.032)}"/>
          {planets}
          <body name="pulley_{S}" pos="0 0 0.033">
            <joint name="pulley_{S}" type="hinge" axis="0 0 1" range="0 6.0" damping="0.0005" solreflimit="0.0012 1" solimplimit="0.95 0.99 0.001"/>
            <inertial pos="0 0 0" mass="0.06" diaginertia="5e-5 5e-5 5e-5"/>
            <geom class="internal" type="mesh" mesh="cable_pulley" material="pulley_teal" name="pulley_{S}"/>
            <geom type="cylinder" size="0.0437 0.0011" material="block_orange"/>
            <geom type="box" size="0.004 0.004 0.003" pos="{f(rb*np.cos(ap), rb*np.sin(ap), -0.0045)}" euler="0 0 {ap:.4f}" material="block_orange"/>
            <geom type="box" size="0.0042 0.0042 0.0008" pos="{f(rb*np.cos(ap)-0.0, rb*np.sin(ap), -0.0083)}" euler="0 0 {ap:.4f}" material="rubber"/>
            <geom class="internal" type="mesh" mesh="torsion_spring" pos="0 0 0.0115" material="spring" name="tspring_{S}"/>
            <geom type="cylinder" size="0.008 0.005" pos="0 0 0.011" material="dark_steel"/>
            <site name="lbl_pulley_{S}" pos="0.046 0 0"/>
            <site name="lbl_tspring_{S}" pos="0.03 0.0 0.015"/>
          </body>
        </body>
      </body>"""


# ------------------------------------------------------------------------------------------------
# Leg-worn components (Fig. 4) and leg segments
# ------------------------------------------------------------------------------------------------

def leg_xml(S, ypos, bench=False):
    lat = -1.0 if S == "R" else 1.0                   # lateral direction (y sign)
    R = R_KNEE
    kx = -THIGH_L
    for nm, t in (("thighcuff", "Thigh cuff (3D-printed TPU, 3 buckles)"), ("shankcuff", "Shank cuff (TPU)"),
                  ("rail", "Linear guideway THK SSEBW9-200"), ("terminal", "Bowden sheath terminal"),
                  ("loadcell", "In-line load cell Futek LSB 210"), ("imu_t", "Thigh IMU (Xsens, DP100 sealed)"),
                  ("imu_s", "Shank IMU (Xsens)"), ("chain", "Continuum structure: rotation-limited modules"),
                  ("loop", "Dynamic Waist Strap wire loop")):
        if not (bench and nm == "loop"):
            label(f"lbl_{nm}_{S}", t)
    straps_t = "".join(
        f'<geom type="mesh" mesh="thigh_strap" pos="{f(kx+0.06+dx, 0, 0)}" xyaxes="0 0 1 0 -1 0" material="strap"/>'
        f'<geom type="box" size="0.006 0.009 0.003" pos="{f(kx+0.06+dx, lat*0.089*np.sin(0.85), 0.089*np.cos(0.85))}" euler="{-lat*0.85:.3f} 0 0" material="dark_steel"/>'
        for dx in (0.025, 0.070, 0.115))
    straps_s = "".join(
        f'<geom type="mesh" mesh="shank_strap" pos="{f(-0.06-dx, 0, 0)}" xyaxes="0 0 1 0 1 0" material="strap"/>'
        f'<geom type="box" size="0.006 0.008 0.003" pos="{f(-0.06-dx, lat*0.066*np.sin(0.85), 0.066*np.cos(0.85))}" euler="{-lat*0.85:.3f} 0 0" material="dark_steel"/>'
        for dx in (0.02, 0.06, 0.10))
    if bench:
        thigh_vis = f"""
          <geom type="box" size="{f(THIGH_L/2, 0.02, 0.02)}" pos="{f(-THIGH_L/2, 0, 0)}" material="frame"/>
          <geom type="cylinder" size="0.060 0.025" pos="{f(kx, 0, 0)}" zaxis="0 1 0" material="alu" name="mech_knee"/>
          <geom type="cylinder" size="0.065 0.008" pos="{f(kx, 0.038, 0)}" zaxis="0 1 0" material="dark_steel" name="torque_sensor"/>"""
        shank_vis = f"""
          <geom type="box" size="{f(SHANK_L/2, 0.02, 0.02)}" pos="{f(-SHANK_L/2, 0, 0)}" material="frame"/>"""
        cuff_t_pos, cuff_s_pos = kx + 0.06, -0.06
    else:
        thigh_vis = f"""
          <geom class="body" type="mesh" mesh="thigh_flesh" xyaxes="0 0 1 0 -1 0"/>
          <geom class="fluid" type="capsule" fromto="{f(0, 0, 0, kx, 0, 0)}" size="0.068"/>"""
        shank_vis = f"""
          <geom class="body" type="mesh" mesh="shank_flesh" xyaxes="0 0 1 0 -1 0"/>
          <geom class="fluid" type="capsule" fromto="{f(0, 0, 0, -SHANK_L, 0, 0)}" size="0.048"/>"""
        cuff_t_pos, cuff_s_pos = kx + 0.06, -0.06
    hip_joint = "" if bench else f'<joint name="hip_{S}" type="hinge" axis="0 -1 0" range="-0.8 0.8" damping="0.5"/>'
    foot = "" if bench else f"""
          <body name="foot_{S}" pos="{f(-SHANK_L, 0, 0)}">
            <inertial pos="-0.20 0 0" mass="2.2" diaginertia="0.004 0.03 0.03"/>
            <geom type="mesh" mesh="fin_pocket" xyaxes="0 0 1 0 1 0" pos="0.03 0 0" material="fin_pocket" group="0"/>
            <geom type="mesh" mesh="fin_blade" xyaxes="-1 0 0 0 1 0" pos="-0.10 0 0" material="fin" group="0" name="fin_{S}"/>
            <geom class="fluid" type="box" size="0.25 0.092 0.003" pos="-0.36 0 0"/>
            <geom class="fluid" type="capsule" fromto="0 0 0 -0.14 0 0" size="0.035"/>
            {'<site name="lbl_fin" pos="-0.40 0 0.01"/>' if S == "R" else ""}
          </body>"""
    inertia_t = 'mass="8.6" pos="-0.19 0 0" diaginertia="0.03 0.15 0.15"'
    inertia_s = 'mass="4.5" pos="-0.18 0 0" diaginertia="0.008 0.065 0.065"'
    if bench:
        inertia_t = 'mass="2.0" pos="-0.2 0 0" diaginertia="0.01 0.04 0.04"'
        inertia_s = 'mass="1.5" pos="-0.2 0 0" diaginertia="0.005 0.03 0.03"'
    knee_rng = "-0.15 2.1"
    return f"""
        <body name="thigh_{S}" pos="{f(0, ypos, 0)}">
          {hip_joint}
          <inertial {inertia_t}/>
          {thigh_vis}
          <geom type="mesh" mesh="thigh_cuff" pos="{f(cuff_t_pos, 0, 0)}" xyaxes="0 0 1 0 -1 0" material="tpu" name="thighcuff_{S}"/>
          {straps_t}
          <geom type="box" size="0.105 0.009 0.0035" pos="{f(kx+0.105, 0, -0.0905)}" material="rail" name="rail_{S}"/>
          <geom type="box" size="0.012 0.012 0.004" pos="{f(kx+0.215, 0, -0.088)}" material="dark_steel"/>
          <geom type="cylinder" size="0.0045 0.010" pos="{f(kx+S_TERMINAL+0.008, 0, -R)}" zaxis="1 0 0" material="dark_steel" name="terminal_{S}"/>
          <geom type="box" size="0.018 0.012 0.006" pos="{f(kx+0.17, lat*0.050, -0.083)}" euler="{lat*0.5:.3f} 0 0" material="imu" name="imu_t_{S}"/>
          <geom type="sphere" size="0.005" pos="{f(kx+0.20, 0, -0.088)}" material="steel"/>
          <geom type="sphere" size="0.005" pos="{f(kx+0.20, 0, 0.088)}" material="steel"/>
          <geom class="fluid" type="cylinder" size="{R:.5f} 0.012" pos="{f(kx, 0, 0)}" zaxis="0 1 0" name="wrap_{S}"/>
          <site name="knee_side_{S}" pos="{f(kx, 0, -0.25)}"/>
          <site name="terminal_{S}" pos="{f(kx+S_TERMINAL, 0, -R)}"/>
          <site name="sheath_t1_{S}" pos="{f(kx+S_TERMINAL+0.025, 0, -R-0.002)}"/>
          <site name="sheath_t2_{S}" pos="{f(kx+0.30, lat*0.060, -0.080)}"/>
          <site name="sheath_t3_{S}" pos="{f(kx+0.38, lat*0.085, -0.020)}"/>
          <site name="imu_thigh_{S}" pos="{f(kx+0.17, lat*0.050, -0.083)}"/>
          <site name="cuff_front_{S}" pos="{f(kx+0.20, 0, -0.090)}"/>
          <site name="cuff_back_{S}" pos="{f(kx+0.20, 0, 0.090)}"/>
          <site name="lbl_thighcuff_{S}" pos="{f(kx+0.13, lat*0.08, 0.02)}"/>
          <site name="lbl_rail_{S}" pos="{f(kx+0.12, 0, -0.095)}"/>
          <site name="lbl_terminal_{S}" pos="{f(kx+S_TERMINAL+0.01, 0, -R)}"/>
          <site name="lbl_imu_t_{S}" pos="{f(kx+0.17, lat*0.050, -0.09)}"/>
          <site name="lbl_loop_{S}" pos="{f(kx+0.20, 0, 0.09)}"/>
          <body name="shank_{S}" pos="{f(kx, 0, 0)}">
            <joint name="knee_{S}" type="hinge" axis="0 1 0" range="{knee_rng}" damping="0.5"/>
            <inertial {inertia_s}/>
            {shank_vis}
            <geom type="mesh" mesh="shank_cuff" pos="{f(cuff_s_pos, 0, 0)}" xyaxes="0 0 1 0 1 0" material="tpu" name="shankcuff_{S}"/>
            {straps_s}
            <geom type="box" size="0.012 0.0095 0.0035" pos="{f(-S_LOADCELL-0.012, 0, -R+0.001)}" material="loadcell" name="loadcell_{S}"/>
            <geom type="cylinder" size="0.0022 0.006" pos="{f(-S_LOADCELL+0.003, 0, -R+0.001)}" zaxis="1 0 0" material="steel"/>
            <geom type="box" size="0.014 0.016 0.006" pos="{f(-S_LOADCELL-0.034, 0, -R+0.010)}" material="dark_steel"/>
            <geom type="cylinder" size="0.0025 0.012" pos="{f(-S_LOADCELL-0.012, lat*0.012, -R+0.001)}" zaxis="0 1 0" material="rubber"/>
            <geom type="box" size="0.018 0.012 0.006" pos="{f(-0.175, lat*0.030, -0.064)}" euler="{lat*0.4:.3f} 0 0" material="imu" name="imu_s_{S}"/>
            <site name="loadcell_{S}" pos="{f(-S_LOADCELL, 0, -R)}"/>
            <site name="imu_shank_{S}" pos="{f(-0.175, lat*0.030, -0.064)}"/>
            <site name="lbl_shankcuff_{S}" pos="{f(-0.12, lat*0.07, 0.02)}"/>
            <site name="lbl_loadcell_{S}" pos="{f(-S_LOADCELL-0.012, 0, -R-0.004)}"/>
            <site name="lbl_imu_s_{S}" pos="{f(-0.175, lat*0.030, -0.07)}"/>
            <site name="lbl_chain_{S}" pos="{f(0.0, 0, -R-0.004)}"/>
            {foot}
          </body>
        </body>"""


def chain_mocap_xml(S):
    """Continuum-structure modules and the guideway slider: kinematic (mocap) bodies placed every frame
    on the cable's wrap path (shank line -> 99 mm arc -> thigh line). Module frame: x = chain tangent,
    z = toward the leg."""
    out = []
    for i in range(N_MODULES):
        psi = 7.5 if 5 <= i <= 14 else (4.0 if i in (3, 4, 15, 16) else 0.0)     # hinge limits psi_i [PAPER values]
        long = (i % 3 == 0)
        L = 0.028 if long else 0.016
        out.append(f"""
    <body name="mod_{S}{i}" mocap="true">
      <geom type="mesh" mesh="hinge_bracket" pos="0 0 0.004" material="steel"/>
      <geom type="box" size="{f(L/2, 0.007, 0.001)}" pos="{f(0.0065, 0.0, -0.0015)}" material="spring"/>
      <geom type="cylinder" size="0.0025 0.0095" pos="-0.0045 0 -0.0015" zaxis="0 1 0" material="copper"/>
      <geom type="cylinder" size="0.0025 0.0095" pos="0.0045 0 -0.0015" zaxis="0 1 0" material="copper"/>
    </body><!-- psi = {psi} deg -->""")
    out.append(f"""
    <body name="slider_{S}" mocap="true">
      <geom type="box" size="0.015 0.0135 0.0045" pos="0 0 0.003" material="slider"/>
      <geom type="box" size="0.006 0.006 0.003" pos="-0.016 0 0.0" material="dark_steel"/>
    </body>""")
    return "".join(out)


def tendons_xml(S, bench=False):
    hip = "" if bench else f'<site site="hipclip_{S}"/>'
    sheath_mid = f'<site site="sheath_t3_{S}"/>' if not bench else f'<site site="bench_sheath_{S}"/>'
    loops = "" if bench else f"""
    <spatial name="loop_front_{S}" width="0.0011" rgba="0.75 0.78 0.82 1">
      <site site="belt_front_{S}"/><site site="cuff_front_{S}"/>
    </spatial>
    <spatial name="loop_back_{S}" width="0.0011" rgba="0.75 0.78 0.82 1">
      <site site="belt_back_{S}"/><site site="cuff_back_{S}"/>
    </spatial>"""
    return f"""
    <spatial name="cable_{S}" width="0.0013" rgba="1 0.55 0.1 1">
      <site site="terminal_{S}"/>
      <geom geom="wrap_{S}" sidesite="knee_side_{S}"/>
      <site site="loadcell_{S}"/>
    </spatial>
    <spatial name="sheath_{S}" width="0.0042" rgba="0.06 0.06 0.07 1">
      <site site="port_{S}"/>{hip}{sheath_mid}<site site="sheath_t2_{S}"/><site site="sheath_t1_{S}"/>
    </spatial>
    <spatial name="cable_in_{S}" width="0.0013" rgba="1 0.55 0.1 1">
      <site site="cable_tan_{S}"/><site site="port_{S}"/>
    </spatial>{loops}
    <fixed name="tspring_{S}" stiffness="{SPRING_RATE}" springlength="{F_PRETENSION*R_PULLEY/SPRING_RATE:.6g}">
      <joint joint="carrier_{S}" coef="1"/><joint joint="pulley_{S}" coef="1"/>
    </fixed>"""


def equality_xml(S):
    return (f'\n    <joint joint1="rotor_{S}" joint2="carrier_{S}" polycoef="0 {GEAR_RATIO} 0 0 0" solref="0.002 1"/>'
            + "".join(f'\n    <joint joint1="planet_{S}{k}" joint2="carrier_{S}" polycoef="0 {-(12/24)*(GEAR_RATIO-1)} 0 0 0" solref="0.002 1"/>'
                      for k in range(3)))


PARAMS = [  # name, range, default  (shown as sliders in the viewer's Control panel)
    ("SET_mode_0noexo_1off_2on", (0, 2), 2),
    ("SET_Fpk_target_N", (0, 320), 160),
    ("SET_assist_onset_shift_pct", (-15, 5), 0),
    ("SET_kinematics_0paper_1fixed", (0, 1), 0),
    ("SET_kick_variability", (0, 1), 1),
    ("SET_imu_noise_deg", (0, 2), 0.3),
    ("SET_exploded_view", (0, 1), 0),
    ("SET_capsule_opacity", (0, 1), 0.3),
]
BENCH_PARAMS = [
    ("SET_knee_angle_deg", (0, 90), 40),
    ("SET_cable_force_N", (0, 100), 40),
    ("SET_auto_sweep_0off_1on", (0, 1), 1),
    ("SET_exploded_view", (0, 1), 0),
    ("SET_capsule_opacity", (0, 1), 0.3),
]


def params_xml(params):
    acts = "".join(f'\n    <general name="{n}" joint="param_j" gainprm="0" biasprm="0 0 0" ctrlrange="{lo} {hi}"/>'
                   for n, (lo, hi), _ in params)
    return acts


PARAM_BODY = """
    <body name="params" pos="0 0 -5">
      <joint name="param_j" type="slide" axis="1 0 0" range="-1 1"/>
      <inertial pos="0 0 0" mass="1" diaginertia="1 1 1"/>
    </body>"""


def header(name, extra_option=""):
    return f"""<mujoco model="{name}">
  <!-- generated by build_scene.py: edit that file, not this one -->
  <compiler angle="radian" inertiafromgeom="false" meshdir="meshes" autolimits="true"/>
  <option timestep="0.0005" integrator="implicitfast" {extra_option}/>
  <visual>
    <global offwidth="1920" offheight="1080" azimuth="-120" elevation="-18"/>
    <quality shadowsize="4096" offsamples="8"/>
    <headlight ambient="0.38 0.42 0.46" diffuse="0.55 0.55 0.55" specular="0.15 0.15 0.15"/>
    <map znear="0.005" zfar="60"/>
    <scale framelength="0.2" framewidth="0.01"/>
  </visual>
{ASSETS}{DEFAULTS}"""


# ------------------------------------------------------------------------------------------------
def build_diver():
    LABELS.clear()
    for nm, t in (("tank", "Diving cylinder"), ("bcd", "BCD jacket"), ("frame", "Nylon mounting frame"),
                  ("belt", "Dynamic Waist Strap"), ("fin", "Fins (0.50 x 0.19 m)")):
        label(f"lbl_{nm}", t)
    caps = capsule_xml("R", (0.06, -0.105, 0.215)) + capsule_xml("L", (0.06, 0.105, 0.215))
    legs = leg_xml("R", -HIP_Y) + leg_xml("L", HIP_Y)
    xml = header("underwater_knee_exoskeleton",
                 f'gravity="0 0 0" density="{RHO_WATER}" viscosity="{VISC_WATER}" wind="{-SWIM_SPEED} 0 0"')
    xml += f"""
  <worldbody>
    <light name="sun" directional="true" pos="0 0 4" dir="0.2 0.1 -1" diffuse="0.7 0.75 0.8" castshadow="true"/>
    <light name="fill" pos="-0.5 -2 1.5" dir="0.2 1 -0.6" diffuse="0.3 0.3 0.35" castshadow="false"/>
    <geom name="pool_floor" type="plane" size="25 25 0.1" pos="0 0 -1.15" material="pool" group="0"/>
    {"".join(f'<geom type="box" size="25 0.1 0.002" pos="0 {y} -1.148" material="lane" group="0"/>' for y in (-2.5, 2.5))}
    <geom name="water_surface" type="box" size="25 25 0.001" pos="0 0 0.85" material="surface" group="0"/>
    <body name="look_legs" pos="-0.55 0 0"/>
    <camera name="overview" pos="0.15 -1.65 0.55" mode="targetbody" target="look_legs" fovy="45"/>
    <camera name="knee_closeup_R" pos="-0.25 -0.55 -0.45" mode="targetbody" target="shank_R" fovy="40"/>
    <body name="look_actuator" pos="0.0 -0.07 0.29"/>
    <camera name="actuators" pos="-0.30 -0.50 0.60" mode="targetbody" target="look_actuator" fovy="45"/>
    <camera name="side" pos="-0.4 -3.2 0.0" mode="targetbody" target="look_legs" fovy="40"/>
    <camera name="from_behind" pos="-2.6 -0.9 0.35" mode="targetbody" target="look_legs" fovy="40"/>
    <body name="torso" pos="0 0 0">
      <geom class="body" type="mesh" mesh="torso_flesh" xyaxes="0 0 -1 0 1 0"/>
      <geom class="body" type="capsule" fromto="0.56 0 0 0.62 0 0" size="0.055" material="neoprene"/>
      <geom class="body" type="sphere" size="0.105" pos="0.71 0 0.0" material="neoprene_blue"/>
      <geom type="box" size="0.02 0.07 0.035" pos="0.79 0 -0.03" material="rubber" group="0"/>
      <geom type="box" size="0.004 0.06 0.028" pos="0.812 0 -0.03" rgba="0.3 0.5 0.7 0.6" group="0"/>
      <geom type="cylinder" size="0.016 0.02" pos="0.80 0 -0.085" zaxis="1 0 0" material="dark_steel" group="0"/>
      <geom class="body" type="capsule" fromto="0.48 -0.20 -0.02 0.32 -0.17 -0.17" size="0.045"/>
      <geom class="body" type="capsule" fromto="0.32 -0.17 -0.17 0.50 -0.05 -0.20" size="0.038"/>
      <geom class="body" type="capsule" fromto="0.48 0.20 -0.02 0.32 0.17 -0.17" size="0.045"/>
      <geom class="body" type="capsule" fromto="0.32 0.17 -0.17 0.50 0.05 -0.20" size="0.038"/>
      <geom type="sphere" size="0.042" pos="0.53 -0.04 -0.20" material="neoprene" group="0"/>
      <geom type="sphere" size="0.042" pos="0.53 0.04 -0.20" material="neoprene" group="0"/>
      <geom type="mesh" mesh="bcd_jacket" pos="0.08 0 0" xyaxes="0 0 1 0 -1 0" material="bcd" group="0"/>
      <geom type="cylinder" fromto="0.13 0 0.290 0.66 0 0.290" size="0.085" material="tank" group="0" name="tank"/>
      <geom type="sphere" size="0.085" pos="0.66 0 0.29" material="tank" group="0"/>
      <geom type="cylinder" size="0.022 0.035" pos="0.77 0 0.29" zaxis="1 0 0" material="steel" group="0"/>
      <geom type="cylinder" size="0.02 0.012" pos="0.80 0 0.32" material="dark_steel" group="0"/>
      <geom type="cylinder" fromto="0.30 0 0.290 0.34 0 0.290" size="0.088" material="rubber" group="0"/>
      <geom type="cylinder" fromto="0.50 0 0.290 0.54 0 0.290" size="0.088" material="rubber" group="0"/>
      <geom type="box" size="0.13 0.19 0.006" pos="0.02 0 0.135" material="nylon" name="mount_frame"/>
      <geom type="mesh" mesh="waist_belt" pos="-0.005 0 0" xyaxes="0 0 1 0 -1 0" material="strap" name="belt"/>
      <geom type="box" size="0.03 0.03 0.008" pos="-0.005 0 -0.165" material="dark_steel"/>
      {"".join(f'<geom type="box" size="0.03 0.006 0.004" pos="{f(-0.005, s*0.193, 0)}" material="steel"/>' for s in (-1, 1))}
      <site name="hipclip_R" pos="-0.06 -0.185 0.06"/>
      <site name="hipclip_L" pos="-0.06 0.185 0.06"/>
      <site name="belt_front_R" pos="-0.005 -0.09 -0.155"/>
      <site name="belt_front_L" pos="-0.005 0.09 -0.155"/>
      <site name="belt_back_R" pos="-0.005 -0.09 0.150"/>
      <site name="belt_back_L" pos="-0.005 0.09 0.150"/>
      <site name="valve" pos="0.80 0 0.30"/>
      <site name="hose_mid" pos="0.70 -0.14 0.12"/>
      <site name="mouth" pos="0.80 -0.02 -0.08"/>
      <site name="lbl_tank" pos="0.40 0 0.38"/>
      <site name="lbl_bcd" pos="0.25 -0.17 0.12"/>
      <site name="lbl_frame" pos="0.12 0 0.145"/>
      <site name="lbl_belt" pos="-0.005 -0.2 -0.05"/>
      {caps}
      {legs}
    </body>
    {chain_mocap_xml("R")}{chain_mocap_xml("L")}
    {PARAM_BODY}
  </worldbody>
  <tendon>
    {tendons_xml("R")}{tendons_xml("L")}
    <spatial name="hose" width="0.008" rgba="0.05 0.05 0.06 1">
      <site site="valve"/><site site="hose_mid"/><site site="mouth"/>
    </spatial>
  </tendon>
  <equality>{equality_xml("R")}{equality_xml("L")}
  </equality>
  <actuator>{params_xml(PARAMS)}
    <motor name="motor_R" joint="carrier_R" ctrlrange="{-TAU_PEAK} {TAU_PEAK}"/>
    <motor name="motor_L" joint="carrier_L" ctrlrange="{-TAU_PEAK} {TAU_PEAK}"/>
    <motor name="cable_R" tendon="cable_R" ctrlrange="-3000 0"/>
    <motor name="cable_L" tendon="cable_L" ctrlrange="-3000 0"/>
    <motor name="hip_R" joint="hip_R" ctrlrange="-800 800"/>
    <motor name="knee_R" joint="knee_R" ctrlrange="-800 800"/>
    <motor name="hip_L" joint="hip_L" ctrlrange="-800 800"/>
    <motor name="knee_L" joint="knee_L" ctrlrange="-800 800"/>
  </actuator>
  <sensor>
    <framequat name="imu_thigh_R" objtype="site" objname="imu_thigh_R"/>
    <framequat name="imu_shank_R" objtype="site" objname="imu_shank_R"/>
    <framequat name="imu_thigh_L" objtype="site" objname="imu_thigh_L"/>
    <framequat name="imu_shank_L" objtype="site" objname="imu_shank_L"/>
    <actuatorfrc name="loadcell_R" actuator="cable_R"/>
    <actuatorfrc name="loadcell_L" actuator="cable_L"/>
    <jointpos name="encoder_R" joint="carrier_R"/>
    <jointpos name="encoder_L" joint="carrier_L"/>
  </sensor>
</mujoco>
"""
    return xml



def build_bench():
    LABELS.clear()
    for nm, t in (("torque_sensor", "Knee torque sensor (20 N*m)"), ("mech_knee", "Mechanical knee joint (d 120 mm)")):
        label(f"lbl_{nm}", t)
    caps = capsule_xml("R", (0.0, 0.0, 0.074))
    xml = header("exo_benchtop_moment_arm", 'gravity="0 0 0"')
    xml += f"""
  <worldbody>
    <light name="top" pos="0 0 3" dir="0 0 -1" diffuse="0.8 0.8 0.8" castshadow="true"/>
    <light name="fill" pos="-1 -2 2" dir="0.4 1 -0.6" diffuse="0.3 0.3 0.3" castshadow="false"/>
    <geom name="floor" type="plane" size="5 5 0.1" material="lab_floor" group="0"/>
    <geom type="box" size="0.55 0.35 0.02" pos="-0.25 0 0.80" material="table" group="0"/>
    {"".join(f'<geom type="box" size="0.02 0.02 0.40" pos="{f(x, y, 0.40)}" material="frame" group="0"/>' for x in (-0.75, 0.25) for y in (-0.3, 0.3))}
    <geom type="box" size="0.04 0.04 0.12" pos="0.15 -0.22 0.94" material="frame" group="0"/>
    <body name="look_legs" pos="-0.25 -0.22 1.05"/>
    <camera name="overview" pos="0.2 -1.4 1.55" mode="targetbody" target="look_legs" fovy="45"/>
    <camera name="knee_closeup_R" pos="-0.45 -0.65 0.85" mode="targetbody" target="shank_R" fovy="40"/>
    <camera name="actuators" pos="0.25 -0.25 1.20" mode="targetbody" target="capsule_R" fovy="45"/>
    <body name="table_top" pos="0.05 0.12 0.82">
      <geom type="box" size="0.10 0.08 0.004" pos="-0.05 0 0.002" material="nylon"/>
      {caps}
      <site name="bench_sheath_R" pos="-0.10 -0.20 0.06"/>
    </body>
    <body name="mech_leg_base" pos="0.15 -0.22 1.06">
      {leg_xml("R", 0.0, bench=True)}
      <site name="lbl_torque_sensor" pos="{f(-THIGH_L, 0.05, 0.06)}"/>
      <site name="lbl_mech_knee" pos="{f(-THIGH_L, -0.03, 0.065)}"/>
    </body>
    {chain_mocap_xml("R")}
    {PARAM_BODY}
  </worldbody>
  <tendon>
    {tendons_xml("R", bench=True)}
  </tendon>
  <equality>{equality_xml("R")}
  </equality>
  <actuator>{params_xml(BENCH_PARAMS)}
    <motor name="motor_R" joint="carrier_R" ctrlrange="{-TAU_PEAK} {TAU_PEAK}"/>
    <motor name="cable_R" tendon="cable_R" ctrlrange="-3000 0"/>
    <motor name="knee_lock_R" joint="knee_R" ctrlrange="-2000 2000"/>
  </actuator>
  <sensor>
    <actuatorfrc name="loadcell_R" actuator="cable_R"/>
    <actuatorfrc name="torque_sensor" actuator="knee_lock_R"/>
    <jointpos name="encoder_R" joint="carrier_R"/>
  </sensor>
</mujoco>
"""
    return xml


if __name__ == "__main__":
    labels = {}
    x = build_diver()
    labels["diver"] = dict(LABELS)
    open(os.path.join(HERE, "exo_diver.xml"), "w").write(x)
    x = build_bench()
    labels["bench"] = dict(LABELS)
    open(os.path.join(HERE, "exo_bench.xml"), "w").write(x)
    json.dump({"labels": labels, "params": {"diver": PARAMS, "bench": BENCH_PARAMS}},
              open(os.path.join(HERE, "labels.json"), "w"), indent=1)
    print("wrote exo_diver.xml, exo_bench.xml, labels.json")
