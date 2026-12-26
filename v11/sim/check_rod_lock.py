"""Tests the twist lock between the connection rod and its two studs.

It turns the rod upright, pushes it on, swings it into place and then tries to pull it off.
Only the rod and one partner take part, so nothing else can hold the rod.
Usage: python check_rod_lock.py <stl dir>
"""
import sys
from pathlib import Path

import numpy as np
import trimesh

STUDS = {"sear_l": 50.0, "trigger": 115.0}
STUD_Z = -21.0
UPRIGHT = {"sear_l": -90, "trigger": 90}   # both directions turn the rod upwards
ANGLES_IN_USE = (0, 4, 8, 12.5, 18.5)      # the trigger and the sears turn this far against the rod
LARGEST_PLAY_MM = 0.8
TOUCHING_MM3 = 0.02


def rod_at(rod, stud_x, angle, pulled_off=0.0):
    copy = rod.copy()
    copy.apply_transform(trimesh.transformations.rotation_matrix(np.radians(angle), [0, 1, 0], [stud_x, 0, STUD_Z]))
    copy.apply_translation([0, -pulled_off, 0])
    return copy


def touches(rod, partner):
    return trimesh.boolean.intersection([rod, partner], engine="manifold").volume > TOUCHING_MM3


def play_before_lock(rod, partner, stud_x, angle):
    """How far the rod can be pulled off before the wings stop it. None: it comes off."""
    for pull in np.arange(0.05, 3.5, 0.05):
        if touches(rod_at(rod, stud_x, angle, pull), partner):
            return float(pull)
    return None


def main(folder):
    rod = trimesh.load(folder / "link_l.stl")
    passed = True
    for name, stud_x in STUDS.items():
        partner = trimesh.load(folder / f"{name}.stl")
        upright = UPRIGHT[name]
        goes_on = not any(touches(rod_at(rod, stud_x, upright, pull), partner) for pull in np.arange(0, 3.6, 0.2))
        swings = not any(touches(rod_at(rod, stud_x, angle), partner) for angle in np.linspace(0, upright, 31))
        print(f"{name}: goes on upright {goes_on}, swings into place {swings}")
        passed &= goes_on and swings
        for angle in ANGLES_IN_USE:
            # A part turned by +a sees the rod turned by -a.
            play = play_before_lock(rod, partner, stud_x, -angle)
            is_locked = play is not None and play <= LARGEST_PLAY_MM
            print(f"  part turned {angle:4} deg: {'comes off  FAULT' if play is None else f'locked, {play:.2f} mm play'}")
            passed &= is_locked
    print("the rod is locked" if passed else "the lock does not work")
    return passed


if __name__ == "__main__":
    sys.exit(0 if main(Path(sys.argv[1])) else 1)
