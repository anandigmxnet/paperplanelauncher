"""Pushes the turning parts sideways: does something stop them before they slip off their steel pin?

The collision run only turns the parts. It cannot see a part that is free to slide off.
Usage: python check_side_hold.py <stl dir>
"""
import sys
from pathlib import Path

import numpy as np
import trimesh

PIN_X = {"sear_l": 50.0, "sear_r": 50.0, "trigger": 115.0}
PIN_Z = -32.0
OUTWARD = {"sear_l": 1, "sear_r": -1, "trigger": 1}
FIXED_PARTS = ["rail", "hand_cover", "grip"]
SWING_ANGLES = (0, 4, 8, 12.5, 18.5)
STEP_MM = 0.1
LARGEST_PUSH_MM = 4.0
# The pin reaches this far into a sear or a trigger ear at rest.
LENGTH_ON_PIN_MM = 2.6
# At least this much must stay on the pin after the push.
SMALLEST_HOLD_MM = 1.5
# Touching faces of two meshes always share a sliver.
TOUCHING_MM3 = 0.02


def turned(part, name, angle):
    copy = part.copy()
    copy.apply_transform(trimesh.transformations.rotation_matrix(np.radians(angle), [0, 1, 0], [PIN_X[name], 0, PIN_Z]))
    return copy


def is_blocked(part, fixed):
    return any(trimesh.boolean.intersection([part, other], engine="manifold").volume > TOUCHING_MM3 for other in fixed)


def free_way(part, name, fixed):
    """How far the part slides outward before something stops it. None: nothing stops it."""
    for push in np.arange(STEP_MM, LARGEST_PUSH_MM + STEP_MM, STEP_MM):
        moved = part.copy()
        moved.apply_translation([0, OUTWARD[name] * push, 0])
        if is_blocked(moved, fixed):
            return float(push - STEP_MM)
    return None


def is_held(way):
    return way is not None and LENGTH_ON_PIN_MM - way >= SMALLEST_HOLD_MM


def describe(way):
    if way is None:
        return "nothing stops it"
    return f"stops after {way:.1f} mm, {LENGTH_ON_PIN_MM - way:.1f} mm stay on the pin"


def main(folder):
    fixed = [trimesh.load(folder / f"{name}.stl") for name in FIXED_PARTS]
    all_held = True
    for name in PIN_X:
        part = trimesh.load(folder / f"{name}.stl")
        for angle in SWING_ANGLES:
            way = free_way(turned(part, name, angle), name, fixed)
            all_held &= is_held(way)
            print(f"{name:8} at {angle:4} deg: {describe(way)}{'' if is_held(way) else '  FAULT'}")
    print("all parts are held" if all_held else "a part can slip off")
    return all_held


if __name__ == "__main__":
    sys.exit(0 if main(Path(sys.argv[1])) else 1)
