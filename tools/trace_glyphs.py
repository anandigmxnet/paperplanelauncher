"""Traces the black glyphs of a picture into outlines, in millimetres.

Usage: python3 trace_glyphs.py <picture> <outlines.json> <strip length mm>
Run with: uv run --with opencv-python-headless --with numpy python trace_glyphs.py ...
"""
import json
import sys

import cv2

SMOOTHING_SCALE = 4        # the picture is small; tracing an enlarged copy gives round strokes
OUTLINE_TOLERANCE_PX = 0.45
BAR_MARGIN_PX = 135        # the picture has black bars above and below the glyphs


def glyph_mask(picture_path):
    grey = cv2.imread(picture_path, cv2.IMREAD_GRAYSCALE)
    grey = grey[BAR_MARGIN_PX:grey.shape[0] - BAR_MARGIN_PX]
    big = cv2.resize(grey, None, fx=SMOOTHING_SCALE, fy=SMOOTHING_SCALE, interpolation=cv2.INTER_CUBIC)
    big = cv2.GaussianBlur(big, (0, 0), SMOOTHING_SCALE)
    return (big < 128).astype("uint8")


def outlines_in_pixels(mask):
    """Every stroke as {outer, holes}; a hole is the inside of a closed shape like the triangle."""
    contours, hierarchy = cv2.findContours(mask, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    simple = [cv2.approxPolyDP(c, OUTLINE_TOLERANCE_PX * SMOOTHING_SCALE, True).reshape(-1, 2) / SMOOTHING_SCALE for c in contours]
    shapes = {}
    for index, (_, _, _, parent) in enumerate(hierarchy[0]):
        if parent < 0:
            shapes[index] = {"outer": simple[index], "holes": []}
    for index, (_, _, _, parent) in enumerate(hierarchy[0]):
        if parent >= 0 and len(simple[index]) >= 3:
            shapes[parent]["holes"].append(simple[index])
    return list(shapes.values())


def to_millimetres(shapes, strip_length):
    """Scales the strip to its length; x runs along the strip, z up, both from the strip's lower left corner."""
    points = [p for s in shapes for p in s["outer"]]
    left, right = min(p[0] for p in points), max(p[0] for p in points)
    bottom = max(p[1] for p in points)
    scale = strip_length / (right - left)
    convert = lambda loop: [[round((x - left) * scale, 3), round((bottom - y) * scale, 3)] for x, y in loop]
    return [{"outer": convert(s["outer"]), "holes": [convert(h) for h in s["holes"]]} for s in shapes]


if __name__ == "__main__":
    picture, out_path, length = sys.argv[1], sys.argv[2], float(sys.argv[3])
    shapes = to_millimetres(outlines_in_pixels(glyph_mask(picture)), length)
    json.dump(shapes, open(out_path, "w"))
    height = max(p[1] for s in shapes for p in s["outer"])
    print(f"{len(shapes)} strokes, {sum(len(s['holes']) for s in shapes)} holes, "
          f"{sum(len(s['outer']) + sum(map(len, s['holes'])) for s in shapes)} points, strip {length} x {height:.1f} mm")
