"""Turns the rail 45 degrees on the bed, because 300 mm only fits the 256 mm bed diagonally."""
import sys

import numpy as np

HEADER_BYTES = 84
TRIANGLE = np.dtype([("normal", "<f4", 3), ("corners", "<f4", (3, 3)), ("extra", "<u2")])


def turn_on_bed(path, degrees):
    raw = bytearray(open(path, "rb").read())
    triangles = np.frombuffer(raw, dtype=TRIANGLE, offset=HEADER_BYTES).copy()
    a = np.radians(degrees)
    turn = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]], dtype="<f4")
    triangles["corners"] = triangles["corners"] @ turn.T
    triangles["normal"] = triangles["normal"] @ turn.T
    corners = triangles["corners"].reshape(-1, 3)
    centre = (corners.min(axis=0) + corners.max(axis=0)) / 2
    triangles["corners"][:, :, :2] -= centre[:2]
    open(path, "wb").write(bytes(raw[:HEADER_BYTES]) + triangles.tobytes())
    return corners.max(axis=0) - corners.min(axis=0)


if __name__ == "__main__":
    print("size on bed", turn_on_bed(sys.argv[1], float(sys.argv[2])).round(1))
