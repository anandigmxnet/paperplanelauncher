"""Simulates pulling the sled back: how far must its foot turn the sears out of the way?

For each sled position it searches the smallest sear angle at which sled and sear do not overlap.
The snap-in works if that angle rises gently, stays under the stop, and falls back to 0 at the end.
Usage: python simulate_snap_in.py <stl dir>
"""
import sys
from pathlib import Path

import numpy as np
import trimesh

SEAR_PIVOT = [50.0, 0.0, -32.0]
STOP_ANGLE = 18.5
ANGLE_STEP = 0.25
# Touching faces of two meshes always share a sliver.
TOUCHING_MM3 = 0.02
CATCH_AREA = trimesh.creation.box(bounds=[[5, 15, -40], [35, 35, -10]])


def overlap(sled, sear, travel, angle):
    turned = sear.copy()
    turned.apply_transform(trimesh.transformations.rotation_matrix(np.radians(angle), [0, 1, 0], SEAR_PIVOT))
    moved = sled.copy()
    moved.apply_translation([travel, 0, 0])
    return trimesh.boolean.intersection([moved, turned], engine="manifold").volume


def smallest_free_angle(sled, sear, travel):
    for angle in np.arange(0, STOP_ANGLE + ANGLE_STEP, ANGLE_STEP):
        if overlap(sled, sear, travel, angle) < TOUCHING_MM3:
            return angle
    return None


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    sear = trimesh.load(folder / "sear_l.stl")
    catch = trimesh.boolean.intersection([trimesh.load(folder / "sled.stl"), CATCH_AREA], engine="manifold")
    print("lifts the tooth:", overlap(catch, sear, 2, 0) > overlap(catch, sear, 2, 8), "| lock at 2 mm:", round(overlap(catch, sear, 2, 0), 1), "mm3")
    for travel in [48, 44, 40, 36, 34, 32, 31, 30, 29, 28, 27, 26, 25, 24, 22, 20, 16, 12, 8, 4, 2, 1, 0.5, 0]:
        angle = smallest_free_angle(catch, sear, travel)
        print(f"sled {travel:>4} mm: ", "BLOCKED" if angle is None else f"sear at {angle:.2f} deg")
