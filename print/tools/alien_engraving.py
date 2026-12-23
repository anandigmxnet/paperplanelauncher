"""Writes the SolidCraft steps that engrave the alien glyph strip into both V walls of the rail.

Usage: python3 alien_engraving.py <outlines.json> <steps.json>
The outlines come from trace_glyphs.py.
"""
import json
import sys

ENGRAVE_DEPTH = 0.6
STRIP_START_X = 50.0       # behind this the parked sled covers the wall
STRIP_BOTTOM_Z = -2.8      # keeps the strip between the sled track and the rounded wall top
LEFT, RIGHT = 1, -1        # wall side: sign of its y coordinate


def polygon_area(p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / 2


def bounds(loop):
    xs, zs = [p[0] for p in loop], [p[1] for p in loop]
    return min(xs), min(zs), max(xs), max(zs)


def lies_inside(loop, hole):
    a, b = bounds(loop), bounds(hole)
    return a[0] > b[0] and a[1] > b[1] and a[2] < b[2] and a[3] < b[3]


def split_by_nesting(shapes):
    """Strokes inside a closed glyph (the eye in the triangle) get their own cut, so no outline sits three deep."""
    holes = [h for s in shapes for h in s["holes"]]
    inner = [s for s in shapes if any(lies_inside(s["outer"], h) for h in holes)]
    outer = [s for s in shapes if s not in inner]
    return outer, inner


def on_wall(loop, wall_side, strip_length):
    """Places a strip outline on a wall so the glyphs read left to right when seen from outside."""
    placed = []
    for x, z in loop:
        along = STRIP_START_X + (strip_length - x if wall_side == LEFT else x)
        placed.append([round(along, 3), round(wall_side * (STRIP_BOTTOM_Z + z), 3)])
    return placed


def pocket(name, shapes, wall_side, strip_length):
    plane = {"origin": [0, f"{wall_side}*rail_w/2", 0], "x_dir": [1, 0, 0], "y_dir": [0, 0, wall_side]}
    steps = [{"command": "sketch.create", "params": {"plane": plane, "name": name + "Sketch"}}]
    for shape in shapes:
        for loop in [shape["outer"]] + shape["holes"]:
            steps.append({"command": "sketch.line", "params": {"closed": True, "points": on_wall(loop, wall_side, strip_length)}})
    steps.append({"command": "sketch.finish", "params": {}})
    steps.append({"command": "solid.extrude", "params": {"sketch": name + "Sketch", "distance": ENGRAVE_DEPTH, "operation": "cut", "targets": ["rail"], "name": name}})
    return steps


def main(outlines_path, steps_path):
    shapes = json.load(open(outlines_path))
    strip_length = max(p[0] for s in shapes for p in s["outer"])
    outer, inner = split_by_nesting(shapes)
    steps = []
    for wall_side, tag in ((LEFT, "L"), (RIGHT, "R")):
        steps += pocket("V6_AlienGlyphs" + tag, outer, wall_side, strip_length)
        steps += pocket("V6_AlienGlyphEyes" + tag, inner, wall_side, strip_length)
        steps.append({"command": "measure", "params": {"summary": True, "body": "rail"}})
    json.dump(steps, open(steps_path, "w"))
    area = sum(polygon_area(s["outer"]) - sum(map(polygon_area, s["holes"])) for s in shapes)
    print(f"{len(outer)} + {len(inner)} strokes per wall, expected removed volume {2 * ENGRAVE_DEPTH * area:.1f} mm3 ({ENGRAVE_DEPTH * area:.1f} per wall)")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
