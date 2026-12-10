"""
Builds STL meshes for every hardware part of the underwater knee exoskeleton
(Wu et al., IEEE T-RO 2025, Figs. 1-4) plus the diver's body segments.

Dimensions marked [PAPER] come from the paper; everything else is [ASSUMED]
from the figures and is meant to be replaced by SolidWorks exports later
(keep the same file names and the MJCF does not change).

Units: metres. Run:  python make_parts.py
"""
import os
import numpy as np
import trimesh
from shapely.geometry import Point, Polygon, LineString, box
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "meshes")
os.makedirs(OUT, exist_ok=True)


def save(mesh, name):
    mesh.export(os.path.join(OUT, name + ".stl"))
    print(f"  {name:22s} {len(mesh.faces):6d} faces  watertight={mesh.is_watertight}")


def extrude(poly, h, z0=0.0):
    m = trimesh.creation.extrude_polygon(poly, h)
    m.apply_translation([0, 0, z0])
    return m


def revolve(profile_rz, sections=96):
    """Revolve a closed (r, z) profile about the z axis."""
    pts = np.asarray(profile_rz, float)
    return trimesh.creation.revolve(pts, sections=sections)


# ----------------------------------------------------------------------------------------------
# Gears: 6:1 planetary reducer [PAPER ratio]. Ring fixed, sun = motor input, carrier = output.
# ratio = 1 + Zr/Zs = 1 + 60/12 = 6. Module 1.2 mm [ASSUMED].
# ----------------------------------------------------------------------------------------------
MOD, ZS, ZP, ZR = 1.2e-3, 12, 24, 60
GEAR_W = 0.010


def gear_outline(Z, m, internal=False):
    rp = m * Z / 2
    r_tip, r_root = (rp - m, rp + 1.25 * m) if internal else (rp + m, rp - 1.25 * m)
    pa = 2 * np.pi / Z
    pts = []
    for i in range(Z):
        a0 = i * pa
        for r, da in ((r_root, -0.27), (r_tip, -0.12), (r_tip, 0.12), (r_root, 0.27)):
            pts.append((r * np.cos(a0 + da * pa), r * np.sin(a0 + da * pa)))
    return Polygon(pts)


def make_gears():
    sun = gear_outline(ZS, MOD).difference(Point(0, 0).buffer(0.0025))
    save(extrude(sun, GEAR_W, -GEAR_W / 2), "sun_gear")
    planet = gear_outline(ZP, MOD).difference(Point(0, 0).buffer(0.003))
    for k in range(4):                       # lightening holes so the spin is visible
        a = k * np.pi / 2 + np.pi / 4
        planet = planet.difference(Point(0.0085 * np.cos(a), 0.0085 * np.sin(a)).buffer(0.0025))
    save(extrude(planet, GEAR_W, -GEAR_W / 2), "planet_gear")
    ring = Point(0, 0).buffer(MOD * ZR / 2 + 0.006, 128).difference(gear_outline(ZR, MOD, internal=True))
    save(extrude(ring, GEAR_W, -GEAR_W / 2), "ring_gear")
    carrier = Point(0, 0).buffer(0.030, 96)
    for k in range(3):
        a = k * 2 * np.pi / 3 + np.pi / 3
        carrier = carrier.difference(Point(0.020 * np.cos(a), 0.020 * np.sin(a)).buffer(0.006))
    save(extrude(carrier, 0.003, -0.0015), "carrier_plate")


# ----------------------------------------------------------------------------------------------
# Clutch-spring mechanism (Fig. 3): driving disc + driving block, cable pulley (r = 43.5 mm
# [PAPER]) + driven block, pretensioned spiral torsion spring, end stop.
# ----------------------------------------------------------------------------------------------
R_PULLEY = 0.0435


def make_clutch():
    disc = Point(0, 0).buffer(0.040, 128)
    for k in range(6):
        a = k * np.pi / 3
        disc = disc.difference(Point(0.024 * np.cos(a), 0.024 * np.sin(a)).buffer(0.0065))
    disc = disc.difference(Point(0, 0).buffer(0.004))
    save(extrude(disc, 0.004, -0.002), "driving_disc")

    # grooved, single-wrap cable pulley (revolved profile)
    g = R_PULLEY
    prof = [(0.006, -0.006), (g + 0.004, -0.006), (g + 0.004, -0.0035), (g, -0.0012), (g, 0.0012),
            (g + 0.004, 0.0035), (g + 0.004, 0.006), (0.006, 0.006)]
    pul = revolve(prof, 128)
    save(pul, "cable_pulley")

    # Archimedean spiral torsion spring, 6 turns, 0.8 mm strip, 7 mm wide [ASSUMED]
    t = np.linspace(0, 1, 1400)
    th = 2 * np.pi * 6 * t
    r = 0.009 + (0.034 - 0.009) * t
    line = LineString(np.c_[r * np.cos(th), r * np.sin(th)])
    spring = line.buffer(0.0004, cap_style=2, resolution=2)
    save(extrude(spring, 0.007, -0.0035), "torsion_spring")

    # protective cover dish over the pulley (shown semi-transparent)
    dish = [(0.0, 0.0), (0.056, 0.0), (0.056, 0.003), (0.053, 0.016), (0.0, 0.018)]
    save(revolve(dish + [(0.0, 0.0)], 96), "cover_dish")


# ----------------------------------------------------------------------------------------------
# Waterproof capsule (CNC aluminium, Fig. 2): electronics box + motor drum, Lemo port bosses.
# Local frame: drum axis = +z, drum centre at origin, electronics box toward -x.
# ----------------------------------------------------------------------------------------------
def make_capsule():
    outline = unary_union([box(-0.150, -0.055, 0.0, 0.055).buffer(0.010, 32),
                           Point(0, 0).buffer(0.060, 128)])
    shell = outline.difference(outline.buffer(-0.004))        # 4 mm wall
    walls = extrude(shell, 0.070, -0.070)
    floor = extrude(outline, 0.004, -0.074)
    save(trimesh.util.concatenate([walls, floor]), "capsule_shell")
    lid = outline.difference(Point(0, 0).buffer(0.044, 96))  # top plate with the shaft opening
    save(extrude(lid, 0.004, 0.0), "capsule_lid")


# ----------------------------------------------------------------------------------------------
# Shell generator: a thick cylindrical / conical band with optional window holes.
# Used for the TPU cuffs (3D-printed, 3 buckles), straps, the waist belt and the BCD.
# Axis = local z. ang0..ang1 = angular extent (0 rad = +x direction).
# ----------------------------------------------------------------------------------------------
def shell(r_of_z, z0, z1, ang0, ang1, thick, holes=(), nz=40, na=96):
    zs = np.linspace(z0, z1, nz + 1)
    angs = np.linspace(ang0, ang1, na + 1)
    keep = np.ones((nz, na), bool)
    zc, ac = 0.5 * (zs[:-1] + zs[1:]), 0.5 * (angs[:-1] + angs[1:])
    for (hz0, hz1, ha0, ha1) in holes:
        keep &= ~(((zc[:, None] > hz0) & (zc[:, None] < hz1)) & ((ac[None, :] > ha0) & (ac[None, :] < ha1)))

    def v(i, j, outer):
        r = r_of_z(zs[i]) + (thick if outer else 0.0)
        return (r * np.cos(angs[j]), r * np.sin(angs[j]), zs[i])

    V, F = [], []

    def quad(a, b, c, d):
        n = len(V)
        V.extend([a, b, c, d])
        F.extend([(n, n + 1, n + 2), (n, n + 2, n + 3)])

    for i in range(nz):
        for j in range(na):
            if not keep[i, j]:
                continue
            quad(v(i, j, 1), v(i, j + 1, 1), v(i + 1, j + 1, 1), v(i + 1, j, 1))      # outer
            quad(v(i, j, 0), v(i + 1, j, 0), v(i + 1, j + 1, 0), v(i, j + 1, 0))      # inner
            # side walls where the neighbour cell is empty / outside
            if i == 0 or not keep[i - 1, j]:
                quad(v(i, j, 0), v(i, j + 1, 0), v(i, j + 1, 1), v(i, j, 1))
            if i == nz - 1 or not keep[i + 1, j]:
                quad(v(i + 1, j, 0), v(i + 1, j, 1), v(i + 1, j + 1, 1), v(i + 1, j + 1, 0))
            if j == 0 or not keep[i, j - 1]:
                quad(v(i, j, 0), v(i, j, 1), v(i + 1, j, 1), v(i + 1, j, 0))
            if j == na - 1 or not keep[i, j + 1]:
                quad(v(i, j + 1, 0), v(i + 1, j + 1, 0), v(i + 1, j + 1, 1), v(i, j + 1, 1))
    m = trimesh.Trimesh(np.array(V), np.array(F), process=True)
    m.merge_vertices()
    m.fix_normals()
    return m


# Leg frame for cuffs: local z = along the segment (proximal +), anterior = +x of the mesh.
# The MJCF rotates these into place. Posterior gap closed by buckled straps.
def make_cuffs():
    gap = np.radians(70)                                             # posterior opening
    a0, a1 = gap / 2, 2 * np.pi - gap / 2                            # +x (0 rad) = posterior gap centre
    win = [(0.045, 0.085, np.radians(105), np.radians(150)),          # two windows per cuff (Fig. 4)
           (0.045, 0.085, np.radians(210), np.radians(255))]
    thigh = shell(lambda z: 0.068 + 0.10 * z, 0.0, 0.140, a0, a1, 0.004, win)
    save(thigh, "thigh_cuff")
    win_s = [(0.035, 0.075, np.radians(110), np.radians(150)),
             (0.035, 0.075, np.radians(210), np.radians(250))]
    shank = shell(lambda z: 0.058 - 0.05 * z, 0.0, 0.120, a0, a1, 0.004, win_s)
    save(shank, "shank_cuff")
    # buckled straps closing the posterior gap (3 per cuff)
    for name, r in (("thigh_strap", 0.086), ("shank_strap", 0.064)):
        save(shell(lambda z, r=r: r, -0.009, 0.009, -gap / 2 - 0.25, gap / 2 + 0.25, 0.0025, nz=2, na=24), name)
    # Dynamic Waist Strap belt (around the pelvis; axis = body long axis)
    belt = shell(lambda z: 0.165, -0.028, 0.028, 0.0, 2 * np.pi * 0.999, 0.006, nz=4, na=160)
    save(belt, "waist_belt")
    # BCD jacket over the back/sides of the torso
    bcd = shell(lambda z: 0.165 + 0.04 * np.sin(np.pi * z / 0.42), 0.0, 0.42,
                np.radians(-115), np.radians(115), 0.012, nz=24, na=80)
    save(bcd, "bcd_jacket")


# ----------------------------------------------------------------------------------------------
# Diver body segments (80 kg, 1.79 m; segment lengths after de Leva) as revolved shapes.
# Axis along local z, proximal end at z = 0, distal toward -z.
# ----------------------------------------------------------------------------------------------
def make_body():
    thigh = [(0, 0.03), (0.070, 0.02), (0.082, -0.06), (0.078, -0.18), (0.066, -0.32), (0.054, -0.42),
             (0.050, -0.45), (0, -0.46)]
    save(revolve(thigh + [(0, 0.03)], 64), "thigh_flesh")
    shank = [(0, 0.015), (0.050, 0.0), (0.054, -0.06), (0.056, -0.14), (0.046, -0.26), (0.034, -0.38),
             (0.030, -0.43), (0, -0.445)]
    save(revolve(shank + [(0, 0.015)], 64), "shank_flesh")
    torso = [(0, -0.05), (0.13, -0.02), (0.16, 0.10), (0.175, 0.28), (0.17, 0.44), (0.12, 0.54), (0.07, 0.58),
             (0, 0.59)]
    m = revolve(torso + [(0, -0.05)], 64)
    m.apply_scale([1.0, 1.25, 1.0])            # wider than deep (scaled in MJCF frame)
    save(m, "torso_flesh")
    # fin blade: tapered, slightly concave plate, 0.50 x 0.19 m [PAPER sim A fin size]
    blade = Polygon([(0.0, -0.075), (0.30, -0.095), (0.50, -0.095), (0.52, 0.0), (0.50, 0.095),
                     (0.30, 0.095), (0.0, 0.075)])
    blade = blade.difference(Polygon([(0.33, -0.012), (0.52, -0.004), (0.52, 0.004), (0.33, 0.012)]))  # split fin
    save(extrude(blade, 0.006, -0.003), "fin_blade")
    pocket = [(0, 0.0), (0.050, 0.0), (0.055, 0.06), (0.045, 0.15), (0.0, 0.17)]
    fp = revolve(pocket + [(0, 0.0)], 48)
    fp.apply_scale([0.7, 1.0, 1.0])
    save(fp, "fin_pocket")


# ----------------------------------------------------------------------------------------------
# Continuum-structure module (Fig. 4b): 304-steel hinge bracket with a stop lug.
# Plate springs (16 x 14 x 2 mm) and Cu shafts (d 5 mm) are primitives in the MJCF.
# ----------------------------------------------------------------------------------------------
def make_module():
    body = box(-0.0045, -0.012, 0.0045, 0.012).buffer(0.0015, 8)
    m = extrude(body, 0.008, -0.004)
    lug = trimesh.creation.box([0.004, 0.006, 0.006])
    lug.apply_translation([0.0, 0.0, 0.006])
    save(trimesh.util.concatenate([m, lug]), "hinge_bracket")


if __name__ == "__main__":
    print("Writing meshes to", OUT)
    make_gears()
    make_clutch()
    make_capsule()
    make_cuffs()
    make_body()
    make_module()
    print("done")
