"""
OpenSim model of the knee-extension module of the underwater scuba exoskeleton
(Wu et al., IEEE T-RO 41:6364-6381, 2025, doi:10.1109/TRO.2025.3621405).

Model (diver prone, sagittal plane, +x = toward the feet, +y = dorsal/up):
  ground --weld--> thigh --pin (knee_angle, flexion +)--> shank --weld--> foot --weld--> fin
  * Gravity off: the diver is trimmed neutrally buoyant with the BCD.
  * Water: added-mass bodies (cylinder rho*pi*r^2 for the shank, flat plate rho*pi*(b/2)^2 for the fin)
    plus quadratic drag on the knee coordinate (ExpressionBasedCoordinateForce).
  * Muscles crossing the knee (Rajagopal 2016 / gait2392 strengths): rectus femoris, vastus lateralis,
    vastus medialis, vastus intermedius, biceps femoris long + short head, semitendinosus,
    gastrocnemius medial + lateral. Tendon slack lengths are recomputed for this geometry.
  * Exo (with_exo=True): leg-worn parts (1.4 kg) and the Bowden cable as a PathActuator running from the
    thigh cuff to the shank cuff over a wrap cylinder of radius 99.01 mm, i.e. the paper's benchtop
    robotic moment arm, standing in for the continuum structure.

Run with the OpenSim conda env:  python build_model.py   ->  knee_exosuit.osim, knee_no_exo.osim
"""
import math
import os

import opensim as osim

HERE = os.path.dirname(os.path.abspath(__file__))

RHO = 996.5                  # water at ~27 C (paper's pool temperature)
BODY_MASS, HEIGHT = 80.0, 1.79
L_SHANK = 0.246 * HEIGHT     # 0.44 m
D_SHANK, CD_SHANK = 0.10, 1.0
FIN_START, FIN_LEN, FIN_W, CD_FIN = 0.10, 0.50, 0.19, 1.1
EXO_MOMENT_ARM = 0.09901     # m, paper Fig. 6
EXO_LEG_MASS = 1.4           # kg per leg (<1/3 of the 9 kg exo shared by two legs)
EXO_OPT_FORCE = 100.0        # N per unit control of the cable actuator

# name: (Fmax N, optimal fibre length m, pennation deg, knee angle deg at which the fibre is optimal,
#        origin on thigh (x, y), via/insertion on shank (x, y), wrap)
MUSCLES = {
    "rect_fem":   (1169, 0.114, 5, 60, (-0.30, -0.05), (0.08, -0.05), "quad"),
    "vas_lat":    (1871, 0.084, 5, 60, (-0.22, -0.05), (0.08, -0.05), "quad"),
    "vas_med":    (1294, 0.089, 5, 60, (-0.20, -0.05), (0.08, -0.05), "quad"),
    "vas_int":    (1365, 0.087, 3, 60, (-0.24, -0.05), (0.08, -0.05), "quad"),
    "bifem_lh":   (896, 0.109, 0, 30, (-0.32, 0.045), (0.05, 0.035), None),
    "bifem_sh":   (804, 0.173, 23, 30, (-0.16, 0.040), (0.05, 0.035), None),
    "semiten":    (410, 0.201, 5, 30, (-0.33, 0.040), (0.07, 0.030), None),
    "gas_med":    (1558, 0.060, 17, 10, (-0.03, 0.035), (L_SHANK, 0.045), None),
    "gas_lat":    (683, 0.064, 8, 10, (-0.03, 0.035), (L_SHANK, 0.045), None),
}
QUAD_WRAP_R = 0.045          # patellar-tendon moment arm about the knee centre (m)


def hydro_params():
    """Drag coefficient on the knee coordinate and added-mass bodies (mass, distance from knee)."""
    n = 400
    rs = [L_SHANK * (i + 0.5) / n for i in range(n)]
    drs = L_SHANK / n
    rf = [L_SHANK + FIN_START + FIN_LEN * (i + 0.5) / n for i in range(n)]
    drf = FIN_LEN / n
    c_drag = (0.5 * RHO * CD_SHANK * D_SHANK * sum(r ** 3 for r in rs) * drs
              + 0.5 * RHO * CD_FIN * FIN_W * sum(r ** 3 for r in rf) * drf)
    ma_s = RHO * math.pi * (D_SHANK / 2) ** 2          # kg per metre of shank
    ma_f = RHO * math.pi * (FIN_W / 2) ** 2            # kg per metre of fin blade
    I_s, I_f = ma_s * sum(r * r for r in rs) * drs, ma_f * sum(r * r for r in rf) * drf
    m_s, m_f = ma_s * L_SHANK, ma_f * FIN_LEN
    return c_drag, (m_s, math.sqrt(I_s / m_s)), (m_f, math.sqrt(I_f / m_f))


def _body(name, mass, com, rg):
    I = mass * rg * rg
    return osim.Body(name, mass, osim.Vec3(*com), osim.Inertia(I * 0.1, I, I))


def build(with_exo=True, path=None):
    model = osim.Model()
    model.setName("knee_exosuit" if with_exo else "knee_no_exo")
    model.setGravity(osim.Vec3(0, 0, 0))

    thigh = _body("thigh", 0.1 * BODY_MASS, (-0.18, 0, 0), 0.1)
    m_sh = 0.0465 * BODY_MASS
    shank = _body("shank", m_sh, (0.433 * L_SHANK, 0, 0), 0.302 * L_SHANK)
    foot = _body("foot", 0.0145 * BODY_MASS, (0.05, 0, 0), 0.05)
    fin = _body("fin", 0.9, (FIN_START + FIN_LEN / 2, 0, 0), FIN_LEN / 3.5)
    c_drag, (m_as, r_as), (m_af, r_af) = hydro_params()
    water_sh = _body("water_added_mass_shank", m_as, (r_as, 0, 0), 0.01)
    water_fin = _body("water_added_mass_fin", m_af, (r_af - L_SHANK, 0, 0), 0.01)
    for b in (thigh, shank, foot, fin, water_sh, water_fin):
        model.addBody(b)

    model.addJoint(osim.WeldJoint("hip_fixed", model.getGround(), osim.Vec3(0), osim.Vec3(0),
                                  thigh, osim.Vec3(0), osim.Vec3(0)))
    knee = osim.PinJoint("knee", thigh, osim.Vec3(0), osim.Vec3(0), shank, osim.Vec3(0), osim.Vec3(0))
    q = knee.updCoordinate()
    q.setName("knee_angle")
    q.setRangeMin(math.radians(-10)); q.setRangeMax(math.radians(100))
    model.addJoint(knee)
    model.addJoint(osim.WeldJoint("ankle_fixed", shank, osim.Vec3(L_SHANK, 0, 0), osim.Vec3(0),
                                  foot, osim.Vec3(0), osim.Vec3(0)))
    model.addJoint(osim.WeldJoint("fin_strap", foot, osim.Vec3(0), osim.Vec3(0), fin, osim.Vec3(0), osim.Vec3(0)))
    model.addJoint(osim.WeldJoint("water_sh", shank, osim.Vec3(0), osim.Vec3(0), water_sh, osim.Vec3(0), osim.Vec3(0)))
    model.addJoint(osim.WeldJoint("water_fin", foot, osim.Vec3(0), osim.Vec3(0), water_fin, osim.Vec3(0), osim.Vec3(0)))

    # quadratic drag resisting knee rotation; smooth |qdot| for the optimizer
    drag = osim.ExpressionBasedCoordinateForce("knee_angle", f"-{c_drag:.4f}*qdot*sqrt(qdot^2+0.0004)")
    drag.setName("water_drag")
    model.addForce(drag)

    quad_wrap = osim.WrapCylinder()
    quad_wrap.setName("patella_wrap")
    quad_wrap.set_radius(QUAD_WRAP_R); quad_wrap.set_length(0.1); quad_wrap.set_quadrant("-y")
    thigh.addWrapObject(quad_wrap)

    for name, (fmax, lopt, penn, _, o, ins, wrap) in MUSCLES.items():
        m = osim.DeGrooteFregly2016Muscle()
        m.setName(name)
        m.set_max_isometric_force(fmax)
        m.set_optimal_fiber_length(lopt)
        m.set_tendon_slack_length(0.2)                      # replaced in calibrate_tendons()
        m.set_pennation_angle_at_optimal(math.radians(penn))
        m.set_max_contraction_velocity(10)
        m.set_ignore_tendon_compliance(True)
        m.addNewPathPoint(f"{name}_origin", thigh, osim.Vec3(o[0], o[1], 0))
        m.addNewPathPoint(f"{name}_insertion", shank, osim.Vec3(ins[0], ins[1], 0))
        if wrap == "quad":
            m.updGeometryPath().addPathWrap(quad_wrap)
        model.addForce(m)

    reserve = osim.CoordinateActuator("knee_angle")
    reserve.setName("knee_reserve"); reserve.setOptimalForce(10.0)
    reserve.setMinControl(-20); reserve.setMaxControl(20)
    model.addForce(reserve)

    if with_exo:
        cuffs = _body("exo_leg_parts", EXO_LEG_MASS, (0.5 * L_SHANK, -0.06, 0), 0.05)
        model.addBody(cuffs)
        model.addJoint(osim.WeldJoint("exo_cuff_mount", shank, osim.Vec3(0), osim.Vec3(0),
                                      cuffs, osim.Vec3(0), osim.Vec3(0)))
        cont = osim.WrapCylinder()
        cont.setName("continuum_structure")
        cont.set_radius(EXO_MOMENT_ARM); cont.set_length(0.12); cont.set_quadrant("-y")
        thigh.addWrapObject(cont)
        cable = osim.PathActuator()
        cable.setName("exo_cable")
        cable.setOptimalForce(EXO_OPT_FORCE)
        cable.setMinControl(0); cable.setMaxControl(4.0)            # cable can only pull (0-400 N)
        cable.addNewPathPoint("thigh_cuff", thigh, osim.Vec3(-0.15, -EXO_MOMENT_ARM - 0.004, 0))
        cable.addNewPathPoint("shank_cuff_loadcell", shank, osim.Vec3(0.24, -EXO_MOMENT_ARM - 0.004, 0))
        cable.updGeometryPath().addPathWrap(cont)
        model.addForce(cable)

    model.finalizeConnections()
    calibrate_tendons(model)
    out = path or os.path.join(HERE, "knee_exosuit.osim" if with_exo else "knee_no_exo.osim")
    model.printToXML(out)
    return out


def calibrate_tendons(model):
    """Set each tendon slack length so the fibre is at optimal length at its reference knee angle."""
    state = model.initSystem()
    coord = model.getCoordinateSet().get("knee_angle")
    for name, (_, lopt, penn, q_opt, *_rest) in MUSCLES.items():
        coord.setValue(state, math.radians(q_opt))
        model.realizePosition(state)
        m = osim.DeGrooteFregly2016Muscle.safeDownCast(model.getForceSet().get(name))
        L = m.getLength(state)
        m.set_tendon_slack_length(L - lopt * math.cos(math.radians(penn)))
    model.finalizeFromProperties()


def moment_arms(osim_path, names=None, angles=range(0, 91, 10)):
    model = osim.Model(osim_path)
    state = model.initSystem()
    coord = model.getCoordinateSet().get("knee_angle")
    names = names or [n for n in MUSCLES] + (["exo_cable"] if model.getForceSet().contains("exo_cable") else [])
    table = {}
    for n in names:
        f = model.getForceSet().get(n)
        path = osim.PathActuator.safeDownCast(f).getGeometryPath() if n == "exo_cable" else \
            osim.Muscle.safeDownCast(f).getGeometryPath()
        row = []
        for a in angles:
            coord.setValue(state, math.radians(a))
            model.realizePosition(state)
            row.append(path.computeMomentArm(state, coord))
        table[n] = row
    return list(angles), table


if __name__ == "__main__":
    p1 = build(True)
    p2 = build(False)
    ang, ma = moment_arms(p1)
    print("Wrote", p1, "and", p2)
    print("Moment arms (mm, + = extensor) at knee angles", ang)
    for n, r in ma.items():
        print(f"  {n:10s}", " ".join(f"{-1000 * v:6.1f}" for v in r))
