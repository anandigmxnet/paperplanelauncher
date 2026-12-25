"""Draws three ways to print the same block with a pin hole: as now, with more walls, with a modifier."""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
from matplotlib.path import Path
from matplotlib.patches import PathPatch

WIDTH, HEIGHT, HOLE_X, HOLE_Y, HOLE_R = 60.0, 34.0, 30.0, 17.0, 5.0
LINE = 0.9          # one printed line, drawn thicker than real so it shows
PLASTIC, INFILL, SOLID, BOX = "#2f6fb5", "#8fb8e0", "#e07b39", "#c0392b"


def clip_to_part(ax, artist, inset):
    """Keeps infill inside the walls and out of the hole."""
    outer = Path([(inset, inset), (WIDTH - inset, inset), (WIDTH - inset, HEIGHT - inset), (inset, HEIGHT - inset), (inset, inset)])
    angles = np.linspace(0, 2 * np.pi, 60)[::-1]
    hole = Path(np.c_[HOLE_X + (HOLE_R + inset) * np.cos(angles), HOLE_Y + (HOLE_R + inset) * np.sin(angles)])
    region = Path.make_compound_path(outer, hole)
    artist.set_clip_path(PathPatch(region, transform=ax.transData))


def draw_walls(ax, count):
    for i in range(count):
        d = LINE * (i + 0.5)
        ax.add_patch(Rectangle((d, d), WIDTH - 2 * d, HEIGHT - 2 * d, fill=False, ec=PLASTIC, lw=2.2))
        ax.add_patch(Circle((HOLE_X, HOLE_Y), HOLE_R + d, fill=False, ec=PLASTIC, lw=2.2))


def draw_grid(ax, inset, step):
    for x in np.arange(-HEIGHT, WIDTH, step):
        for slope in (1, -1):
            ys = [0, HEIGHT]
            xs = [x, x + HEIGHT] if slope == 1 else [x + HEIGHT, x]
            line, = ax.plot(xs, ys, color=INFILL, lw=1.3)
            clip_to_part(ax, line, inset)


def draw_gyroid(ax, inset, step):
    xs = np.linspace(0, WIDTH, 400)
    for y in np.arange(-4, HEIGHT + 4, step):
        line, = ax.plot(xs, y + 1.6 * np.sin(xs * 2 * np.pi / (2 * step)), color=INFILL, lw=1.3)
        clip_to_part(ax, line, inset)


def draw_modifier(ax, inset):
    half = 11.0
    for y in np.arange(HOLE_Y - half, HOLE_Y + half, 0.9):
        line, = ax.plot([HOLE_X - half, HOLE_X + half], [y, y], color=SOLID, lw=1.6)
        clip_to_part(ax, line, inset)
    ax.add_patch(Rectangle((HOLE_X - half, HOLE_Y - half), 2 * half, 2 * half, fill=False, ec=BOX, lw=2, ls="--"))
    ax.annotate("modifier box:\n100 % only here", (HOLE_X + half, HOLE_Y + half), (WIDTH - 1, HEIGHT + 7),
                ha="right", fontsize=10, color=BOX, arrowprops=dict(arrowstyle="->", color=BOX))


def panel(ax, title, note, walls, infill):
    inset = walls * LINE
    if infill == "grid":
        draw_grid(ax, inset, 9)
    elif infill == "gyroid":
        draw_gyroid(ax, inset, 5.5)
    elif infill == "grid+modifier":
        draw_grid(ax, inset, 9)
        draw_modifier(ax, inset)
    draw_walls(ax, walls)
    ax.text(HOLE_X, HOLE_Y, "pin\nhole", ha="center", va="center", fontsize=9, color="#555")
    ax.set_title(title, fontsize=13, loc="left", pad=8)
    ax.text(0, -4, note, fontsize=10.5, va="top", color="#222")
    ax.set_xlim(-2, WIDTH + 2); ax.set_ylim(-18, HEIGHT + 12); ax.set_aspect("equal"); ax.axis("off")


fig, axes = plt.subplots(1, 3, figsize=(17, 6.2))
panel(axes[0], "1  As the rail is now", "2 walls, 10 % grid infill.\nThe hole has only 2 thin rings around it.\nThe pin presses on those 2 rings.", 2, "grid")
panel(axes[1], "2  Simple route: more walls", "4 walls, 15 % gyroid, set for the whole part.\nEvery hole and every edge gets 4 rings\nautomatically. Nothing to place by hand.", 4, "gyroid")
panel(axes[2], "3  Modifier route", "2 walls, 10 % grid as before, plus a box\nthat you place around the hole.\nInside the box the slicer prints solid.", 2, "grid+modifier")
fig.tight_layout()
fig.text(0.5, 0.03, "One slice through a part with a pin hole, seen from above.   Dark blue = walls,  light blue = infill,  orange = solid zone", ha="center", fontsize=12, color="#444")
fig.savefig(sys.argv[1], dpi=110, facecolor="white")
