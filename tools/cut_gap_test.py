"""Cuts a short fit test: one piece of the rail and three pieces of the inlay with different gaps.

So one print shows which gap fits this printer. Dots on the side tell the inlay pieces apart.
Usage: python cut_gap_test.py <stl dir> <out dir>
"""
import sys
from pathlib import Path

import trimesh

LENGTH = 25.0
RAIL_FROM_X = 170.0       # plain piece of the rail, without screws and pins
INLAY_FROM_X = 34.0       # plain piece of the inlay, without glyphs
POCKET_HALF_WIDTH = 11.0
LOWER_PART_Z = (-27.7, 0.0)
CHANNEL_HALF_WIDTH = 6.0  # wider than the plane channel, so the fill never closes it
GAPS_MM = {1: 0.10, 2: 0.15, 3: 0.20}
FAR = 100.0


def box(low, high):
    return trimesh.creation.box(bounds=[low, high])


def cut_out(part, from_x):
    return trimesh.boolean.intersection([part, box([from_x, -FAR, -FAR], [from_x + LENGTH, FAR, FAR])], engine="manifold")


def with_gap(piece, gap):
    """Moves the two sliding sides of the lower part. The hold tongues on them stay as they are."""
    half_width = POCKET_HALF_WIDTH - gap
    low, high = piece.bounds
    tongue_z = (-23.85, -20.15)
    beside = [box([low[0] - 1, side[0], z[0]], [high[0] + 1, side[1], z[1]])
              for side in ((half_width, 14), (-14, -half_width))
              for z in ((LOWER_PART_Z[0] - 1, tongue_z[0]), (tongue_z[1], LOWER_PART_Z[1]))]
    fill = [box([low[0], side[0], LOWER_PART_Z[0]], [high[0], side[1], LOWER_PART_Z[1]])
            for side in ((CHANNEL_HALF_WIDTH, half_width), (-half_width, -CHANNEL_HALF_WIDTH))]
    filled = trimesh.boolean.union([piece, *fill], engine="manifold")
    return trimesh.boolean.difference([filled, *beside], engine="manifold")


def with_dots(piece, count):
    low, high = piece.bounds
    dots = []
    for number in range(count):
        dot = trimesh.creation.cylinder(radius=1.5, height=2.0)
        dot.apply_transform(trimesh.geometry.align_vectors([0, 0, 1], [0, 1, 0]))
        dot.apply_translation([low[0] + 6 + number * 6, high[1], 12])
        dots.append(dot)
    return trimesh.boolean.difference([piece, *dots], engine="manifold")


if __name__ == "__main__":
    source, target = Path(sys.argv[1]), Path(sys.argv[2])
    target.mkdir(parents=True, exist_ok=True)
    rail = cut_out(trimesh.load(source / "rail.stl"), RAIL_FROM_X)
    rail.export(target / "gap_test_rail.stl")
    inlay = cut_out(trimesh.load(source / "inlay.stl"), INLAY_FROM_X)
    for dots, gap in GAPS_MM.items():
        piece = with_dots(with_gap(inlay, gap), dots)
        piece.export(target / f"gap_test_inlay_{dots}.stl")
        placed = piece.copy().apply_translation([RAIL_FROM_X - INLAY_FROM_X, 0, 0])
        overlap = trimesh.boolean.intersection([placed, rail], engine="manifold").volume
        print(f"{dots} dot(s): gap {gap:.2f} mm, closed {piece.is_watertight}, pieces {len(piece.split())}, overlap with the rail {overlap:.3f} mm3")
