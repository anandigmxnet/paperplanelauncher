"""Writes per-part strength, solid zones and parts without support into a placed Bambu project.

A solid zone is a modifier: a box that prints nothing itself, but makes the plastic inside it solid.
The zones are given in model coordinates, so they stay valid however a part is laid on the bed.
Usage: python strengthen_parts.py <plan.json> <plate> <placed stl dir> <placed.3mf> <out.3mf>
"""
import json
import re
import sys
import zipfile
from pathlib import Path

import numpy as np

SETTINGS_FILE = "Metadata/model_settings.config"
MODEL_FILE = "3D/3dmodel.model"
FIRST_ZONE_ID = 1000
LARGEST_PLACING_ERROR_MM = 0.02
STRENGTHS = {
    "solid": {"sparse_infill_density": "100%", "sparse_infill_pattern": "zig-zag", "wall_loops": "3"},
    "strong": {"sparse_infill_density": "15%", "sparse_infill_pattern": "gyroid", "wall_loops": "4"},
}
# Only the infill: with another wall count than the part, the slicer closes the walls at the zone's edge
# and cuts the part in two there.
SOLID_ZONE = {"sparse_infill_density": "100%", "sparse_infill_pattern": "zig-zag"}
# For parts with a deep narrow channel: support inside it could never be taken out again.
NO_SUPPORT = {"enable_support": "0"}
BOX_FACES = [(0, 2, 1), (0, 3, 2), (4, 5, 6), (4, 6, 7), (0, 1, 5), (0, 5, 4),
             (1, 2, 6), (1, 6, 5), (2, 3, 7), (2, 7, 6), (3, 0, 4), (3, 4, 7)]


def read_corners(path):
    data = np.fromfile(path, dtype=np.uint8)
    count = int(data[80:84].view("<u4")[0])
    return data[84:84 + count * 50].reshape(count, 50)[:, 12:48].copy().view("<f4").reshape(-1, 3).astype(float)


def placing_of(model_stl, placed_stl):
    """The rotation and shift that took the part from the model to its place on the bed."""
    model, placed = read_corners(model_stl), read_corners(placed_stl)
    if len(model) != len(placed):
        sys.exit(f"{placed_stl.name} was made from another export than {model_stl}")
    model_centre, placed_centre = model.mean(axis=0), placed.mean(axis=0)
    u, _, vt = np.linalg.svd((model - model_centre).T @ (placed - placed_centre))
    mirror_guard = np.diag([1, 1, np.sign(np.linalg.det(vt.T @ u.T))])
    rotation = vt.T @ mirror_guard @ u.T
    shift = placed_centre - rotation @ model_centre
    error = np.abs(model @ rotation.T + shift - placed).max()
    if error > LARGEST_PLACING_ERROR_MM:
        sys.exit(f"{placed_stl.name}: zones would sit {error:.2f} mm off")
    return rotation, shift


def box_corners(low, high):
    (x0, y0, z0), (x1, y1, z1) = low, high
    return np.array([(x, y, z) for z in (z0, z1) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))])


def zone_mesh(zone_id, corners):
    vertices = "".join(f'<vertex x="{x:.4f}" y="{y:.4f}" z="{z:.4f}"/>' for x, y, z in corners)
    faces = "".join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in BOX_FACES)
    return (f'  <object id="{zone_id}" type="model"><mesh><vertices>{vertices}</vertices>'
            f"<triangles>{faces}</triangles></mesh></object>\n")


def metadata(settings):
    return "".join(f'\n    <metadata key="{key}" value="{value}"/>' for key, value in settings.items())


def zone_part(zone_id):
    return (f'    <part id="{zone_id}" subtype="modifier_part">\n      <metadata key="name" value="solid_zone_{zone_id}"/>'
            f'\n      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>{metadata(SOLID_ZONE)}\n'
            f'      <mesh_stat face_count="{len(BOX_FACES)}" edges_fixed="0" degenerate_facets="0" facets_removed="0" '
            f'facets_reversed="0" backwards_edges="0"/>\n    </part>\n')


class Project:
    """The text files inside a .3mf, changed one part at a time."""

    def __init__(self, path):
        with zipfile.ZipFile(path) as source:
            self.files = {name: source.read(name) for name in source.namelist() if not name.startswith("Metadata/plate_1.gcode")}
        self.next_zone_id = FIRST_ZONE_ID

    def edit(self, name, pattern, addition, after=True):
        text = self.files[name].decode()
        changed, count = re.subn(pattern, lambda m: m[0] + addition if after else addition + m[0], text, count=1, flags=re.S)
        if count != 1:
            sys.exit(f"nothing to change in {name}")
        self.files[name] = changed.encode()

    def object_id(self, part):
        match = re.search(rf'<object id="(\d+)">\s*<metadata key="name" value="{re.escape(part)}\.stl"/>', self.files[SETTINGS_FILE].decode())
        return match[1] if match else sys.exit(f"{part} is not in the project file")

    def set_settings(self, part, settings):
        opening = rf'<object id="{self.object_id(part)}">\s*<metadata key="name" value="[^"]+"/>'
        self.edit(SETTINGS_FILE, opening, metadata(settings))

    def add_zone(self, part, corners):
        zone_id, object_id = self.next_zone_id, self.object_id(part)
        self.next_zone_id += 1
        whole_object = rf'<object id="{object_id}"[^>]*>.*?'
        mesh_file = re.search(whole_object + r'p:path="/([^"]+)"', self.files[MODEL_FILE].decode(), flags=re.S)[1]
        self.edit(mesh_file, r"</resources>", zone_mesh(zone_id, corners), after=False)
        component = (f'\n    <component p:path="/{mesh_file}" objectid="{zone_id}" transform="1 0 0 0 1 0 0 0 1 0 0 0"/>')
        self.edit(MODEL_FILE, whole_object + r"<component [^>]*/>", component)
        self.edit(SETTINGS_FILE, whole_object + r"</part>\n", zone_part(zone_id))

    def save(self, path):
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as target:
            for name, data in self.files.items():
                target.writestr(name, data)


def main(plan_path, plate, placed_dir, project_path, out_path):
    plan = json.loads(Path(plan_path).read_text())
    model_dir = Path(plan_path).parent / plan["model_stl"]
    project = Project(project_path)
    for part, strength in plan["part_strength"].get(plate, {}).items():
        project.set_settings(part, STRENGTHS[strength])
        print(f"  {strength}: {part}")
    for part in plan["plates"][plate].get("without_support", []):
        project.set_settings(part, NO_SUPPORT)
        print(f"  without support: {part}")
    for part, zones in plan["solid_zones"].items():
        placed_stl = Path(placed_dir) / f"{part}.stl"
        if not placed_stl.exists():
            continue
        rotation, shift = placing_of(model_dir / f"{part}.stl", placed_stl)
        for zone in zones:
            project.add_zone(part, box_corners(zone["from"], zone["to"]) @ rotation.T + shift)
            print(f"  solid zone in {part}: {zone['why']}")
    project.save(out_path)


if __name__ == "__main__":
    main(*sys.argv[1:6])
