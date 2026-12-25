"""Takes a little off the sliding sides of the loader's pusher, because it jams in its guide.

Only head and carrier change, so the printed guide can stay in the machine.
Usage: python loosen_loader_pusher.py <stl dir of the loader's stage C> <out dir>
"""
import sys
from pathlib import Path

import trimesh

EXTRA_PLAY_MM = 0.2
FAR = 200.0


def trimmed(part, axes):
    """Cuts the outer faces back on the given axes; everything inside the part stays where it is."""
    low, high = part.bounds.copy()
    for axis in range(3):
        inset = EXTRA_PLAY_MM if axis in axes else -FAR
        low[axis] += inset
        high[axis] -= inset
    return trimesh.boolean.intersection([part, trimesh.creation.box(bounds=[low, high])], engine="manifold")


def gap_per_side(part, guide):
    """Largest sideways step in which part and guide do not touch yet, for x and y."""
    gaps = []
    for direction in ([1, 0, 0], [0, 1, 0]):
        step = 0.0
        while step < 1 and all(trimesh.boolean.intersection(
                [part.copy().apply_translation([s * (step + 0.05) * d for d in direction]), guide], engine="manifold").volume < 0.02
                for s in (1, -1)):
            step += 0.05
        gaps.append(round(step, 2))
    return gaps


if __name__ == "__main__":
    source, target = Path(sys.argv[1]), Path(sys.argv[2])
    guide = trimesh.load(source / "pusher_guide.stl")
    # The carrier hangs below the head. Only its width runs between the guide walls.
    for name, axes in (("pusher_head", (0, 1)), ("tongue_carrier", (1,))):
        old = trimesh.load(source / f"{name}.stl")
        new = trimmed(old, axes)
        new.export(target / f"{name}_loose.stl")
        print(name, "size", old.extents.round(2), "->", new.extents.round(2), "closed", new.is_watertight,
              "| play x, y:", gap_per_side(old, guide), "->", gap_per_side(new, guide))
