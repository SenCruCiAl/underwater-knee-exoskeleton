"""
Play a solved Moco simulation in OpenSim's 3D visualizer (Simbody).

  python view_simulation.py               -> menu
  python view_simulation.py assist_on     -> play that case directly

Muscles are drawn red when active and blue when relaxed. The exo cable is the extra line over the knee.
In the viewer window: drag to rotate, scroll to zoom. Use the Speed slider or the loop setting to replay.
"""
import os
import sys

import opensim as osim

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results_opensim")
CASES = {
    "1": ("no_exo", "Normal diving, no exoskeleton"),
    "2": ("assist_off", "Exoskeleton worn, motor off (spring only)"),
    "3": ("assist_on", "Exoskeleton assisting, 160 N (paper)"),
    "4": ("sweep_320", "Exoskeleton assisting, 320 N"),
    "5": ("adv_10", "160 N with onset 10 % earlier"),
}


def add_geometry(model):
    """Simple segment shapes so the leg is visible (the solver model has none)."""
    L = 0.44
    shapes = [
        ("thigh", osim.Cylinder(0.075, 0.21), osim.Vec3(-0.21, 0, 0), (0.85, 0.75, 0.65)),
        ("shank", osim.Cylinder(0.05, L / 2), osim.Vec3(L / 2, 0, 0), (0.85, 0.75, 0.65)),
        ("foot", osim.Brick(osim.Vec3(0.09, 0.03, 0.045)), osim.Vec3(0.07, 0, 0), (0.2, 0.2, 0.2)),
        ("fin", osim.Brick(osim.Vec3(0.25, 0.006, 0.095)), osim.Vec3(0.35, 0, 0), (0.12, 0.42, 0.66)),
    ]
    for body_name, geom, offset, rgb in shapes:
        body = model.getBodySet().get(body_name)
        rot = osim.Vec3(0, 0, -1.5708) if isinstance(geom, osim.Cylinder) else osim.Vec3(0)
        frame = osim.PhysicalOffsetFrame(f"{body_name}_geom_frame", body, osim.Transform(osim.Rotation(
            osim.SpaceRotationSequence, rot.get(0), osim.CoordinateAxis(0), rot.get(1), osim.CoordinateAxis(1),
            rot.get(2), osim.CoordinateAxis(2)), offset))
        body.addComponent(frame)
        geom.setColor(osim.Vec3(*rgb))
        frame.attachGeometry(geom.clone())
    if model.getBodySet().contains("exo_leg_parts"):
        cuff = osim.Brick(osim.Vec3(0.05, 0.012, 0.07)); cuff.setColor(osim.Vec3(0.1, 0.1, 0.1))
        for name, body, pos in (("thigh_cuff", "thigh", (-0.15, -0.085, 0)), ("shank_cuff", "shank", (0.24, -0.06, 0))):
            f = osim.PhysicalOffsetFrame(name + "_geom", model.getBodySet().get(body), osim.Transform(osim.Vec3(*pos)))
            model.getBodySet().get(body).addComponent(f)
            f.attachGeometry(cuff.clone())
        cable = osim.PathActuator.safeDownCast(model.getForceSet().get("exo_cable"))
        cable.getGeometryPath().setDefaultColor(osim.Vec3(1.0, 0.55, 0.0))
    model.finalizeConnections()


def play(case):
    model_file = os.path.join(RES, f"model_{case}.osim")
    sol_file = os.path.join(RES, f"solution_{case}.sto")
    if not (os.path.exists(model_file) and os.path.exists(sol_file)):
        sys.exit(f"Missing {case} results. Run run_opensim.bat first.")
    model = osim.Model(model_file)
    add_geometry(model)
    states = osim.MocoTrajectory(sol_file).exportToStatesTable()
    print(f"Playing '{case}'. Close the 3D window to finish.")
    osim.VisualizerUtilities.showMotion(model, states)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        play(sys.argv[1])
    else:
        while True:
            print("\nWhich simulation do you want to see?")
            for k, (_, desc) in CASES.items():
                print(f"  {k}. {desc}")
            choice = input("Type a number (or q to quit): ").strip().lower()
            if choice == "q":
                break
            if choice in CASES:
                play(CASES[choice][0])
