"""Writes the SolidCraft steps that engrave the alien pattern into both V walls of the rail.

Usage: python3 alien_engraving.py <steps.json>
The pattern is a row of alien script glyphs and an alien head at the nose.
"""
import json
import math
import random
import sys

ENGRAVE_DEPTH = 0.6
EYE_DEPTH = 1.2            # eyes are cut deeper so they stand out in one colour
GLYPH_START_X, GLYPH_END_X = 48.0, 240.0
GLYPH_PITCH = 16.0
GLYPH_BOTTOM_Z, GLYPH_HEIGHT = 4.0, 12.0
BAR_WIDTH = 1.8
SLOT_X = (0.0, 3.6, 7.2)   # three stroke columns per glyph
LEAN = 0.2                 # strokes lean forward, like fast handwriting
HEAD_X, HEAD_TOP_Z, HEAD_CHIN_Z = 262.0, 20.0, -3.0


def leaning(x, z):
    return (x + LEAN * z, z)


def bar(x, z_from, z_to):
    corners = [(x, z_from), (x + BAR_WIDTH, z_from), (x + BAR_WIDTH, z_to), (x, z_to)]
    return [leaning(cx, cz) for cx, cz in corners]


def diamond(x, z):
    half = BAR_WIDTH / 2 + 0.3
    centre = x + BAR_WIDTH / 2
    return [leaning(cx, cz) for cx, cz in ((centre - half, z), (centre, z - half * 1.4), (centre + half, z), (centre, z + half * 1.4))]


def strokes_for_slot(kind, x):
    """The strokes of one glyph column; pieces never touch, so every piece is its own clean pocket."""
    h = GLYPH_HEIGHT
    return {
        "full": [bar(x, 0, h)],
        "top": [bar(x, h * 0.45, h)],
        "bottom": [bar(x, 0, h * 0.55)],
        "split": [bar(x, 0, h * 0.4), bar(x, h * 0.6, h)],
        "dot_low": [bar(x, h * 0.4, h), diamond(x, h * 0.13)],
        "dot_high": [bar(x, 0, h * 0.6), diamond(x, h * 0.87)],
        "dot": [diamond(x, h * 0.5)],
        "empty": [],
    }[kind]


def glyph_row():
    rng = random.Random(51)
    kinds = ["full", "top", "bottom", "split", "dot_low", "dot_high", "dot", "empty"]
    loops = []
    x = GLYPH_START_X
    while x + 11 <= GLYPH_END_X:
        chosen = [rng.choice(kinds) for _ in SLOT_X]
        if all(k in ("empty", "dot") for k in chosen):
            chosen[1] = "full"
        for slot, kind in zip(SLOT_X, chosen):
            for loop in strokes_for_slot(kind, slot):
                loops.append([(x + px, GLYPH_BOTTOM_Z + pz) for px, pz in loop])
        x += GLYPH_PITCH
    return loops


def alien_head():
    """Big rounded skull that narrows to a small chin."""
    skull_z, half_width = 11.0, 11.0
    points = []
    for i in range(0, 13):                      # skull dome, front to back
        a = math.pi * i / 12
        points.append((HEAD_X + half_width * math.cos(a), skull_z + (HEAD_TOP_Z - skull_z) * math.sin(a)))
    for i in range(1, 8):                       # back cheek down to the chin
        t = i / 8
        points.append((HEAD_X - half_width * (1 - t) ** 0.55 * (1 - 0.82 * t) - 1.6 * t, skull_z - (skull_z - HEAD_CHIN_Z) * t))
    points.append((HEAD_X - 1.6, HEAD_CHIN_Z))
    points.append((HEAD_X + 1.6, HEAD_CHIN_Z))
    for i in range(7, 0, -1):                   # front cheek up again
        t = i / 8
        points.append((HEAD_X + half_width * (1 - t) ** 0.55 * (1 - 0.82 * t) + 1.6 * t, skull_z - (skull_z - HEAD_CHIN_Z) * t))
    return points


def alien_eye(side):
    """Slanted almond eye; side is +1 for the front eye, -1 for the rear one."""
    centre_x, centre_z, length, height, tilt = HEAD_X + side * 4.9, 8.6, 3.6, 1.9, side * 0.5
    points = []
    for i in range(12):
        a = 2 * math.pi * i / 12
        ex, ez = length * math.cos(a), height * math.sin(a) * (1 - 0.35 * abs(math.cos(a)))
        points.append((centre_x + ex * math.cos(tilt) - ez * math.sin(tilt), centre_z + ex * math.sin(tilt) + ez * math.cos(tilt)))
    return points


def pocket(name, loops, wall_side, depth):
    """Sketch on the outer wall face and a cut into the wall; wall_side is +1 (left) or -1 (right)."""
    plane = {"origin": [0, f"{wall_side}*rail_w/2", 0], "x_dir": [1, 0, 0], "y_dir": [0, 0, wall_side]}
    steps = [{"command": "sketch.create", "params": {"plane": plane, "name": name + "Sketch"}}]
    for loop in loops:
        flat = [[round(x, 3), round(wall_side * z, 3)] for x, z in loop]
        steps.append({"command": "sketch.line", "params": {"closed": True, "points": flat}})
    steps.append({"command": "sketch.finish", "params": {}})
    steps.append({"command": "solid.extrude", "params": {"sketch": name + "Sketch", "distance": depth, "operation": "cut", "targets": ["rail"], "name": name}})
    return steps


def polygon_area(p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / 2


def main(out_path):
    glyphs, head, eyes = glyph_row(), alien_head(), [alien_eye(1), alien_eye(-1)]
    steps = []
    for wall_side, tag in ((1, "L"), (-1, "R")):
        steps += pocket("V6_AlienGlyphs" + tag, glyphs, wall_side, ENGRAVE_DEPTH)
        steps += pocket("V6_AlienHead" + tag, [head], wall_side, ENGRAVE_DEPTH)
        steps += pocket("V6_AlienEyes" + tag, eyes, wall_side, EYE_DEPTH)
    steps.append({"command": "measure", "params": {"summary": True, "body": "rail"}})
    json.dump(steps, open(out_path, "w"))
    removed = 2 * (ENGRAVE_DEPTH * (sum(map(polygon_area, glyphs)) + polygon_area(head)) + (EYE_DEPTH - ENGRAVE_DEPTH) * sum(map(polygon_area, eyes)))
    print(f"{len(glyphs)} glyph strokes per wall, expected removed volume {removed:.1f} mm3")
    return glyphs, head, eyes


if __name__ == "__main__":
    main(sys.argv[1])
