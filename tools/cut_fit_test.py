"""Cuts a short piece out of rail and inlay, to test the sliding fit before the long prints.

Usage: python cut_fit_test.py <stl dir> <out dir> <from x> <to x>
"""
import sys
from pathlib import Path

import trimesh


def cut_piece(path, start, end):
    whole = trimesh.load(path)
    window = trimesh.creation.box(bounds=[[start, -100, -100], [end, 100, 100]])
    piece = trimesh.boolean.intersection([whole, window], engine="manifold")
    if not piece.is_watertight:
        sys.exit(f"{path.name}: the piece is not closed")
    return piece


if __name__ == "__main__":
    source, target = Path(sys.argv[1]), Path(sys.argv[2])
    for part in ("rail", "inlay"):
        piece = cut_piece(source / f"{part}.stl", float(sys.argv[3]), float(sys.argv[4]))
        piece.export(target / f"fit_test_{part}.stl")
        print(part, "volume", round(piece.volume), "size", piece.extents.round(1))
