"""Marks parts of a placed Bambu project as solid: 100 % infill, 3 walls.

The mechanism parts must be solid, the big parts not. This lets both print on one plate.
Usage: python3 make_parts_solid.py <placed.3mf> <out.3mf> <part name>...
"""
import re
import sys
import zipfile

SETTINGS_FILE = "Metadata/model_settings.config"
SOLID_SETTINGS = {"sparse_infill_density": "100%", "sparse_infill_pattern": "zig-zag", "wall_loops": "3"}


def with_solid_parts(settings_xml, solid_parts):
    """Adds the solid settings to the object of every named part; fails if a part is not in the file."""
    found = set()

    def add_settings(match):
        name = match.group(2).removesuffix(".stl")
        if name not in solid_parts:
            return match.group(0)
        found.add(name)
        lines = "".join(f'\n    <metadata key="{key}" value="{value}"/>' for key, value in SOLID_SETTINGS.items())
        return match.group(0) + lines

    changed = re.sub(r'(<object id="\d+">\s*<metadata key="name" value="([^"]+)"/>)', add_settings, settings_xml)
    missing = set(solid_parts) - found
    if missing:
        sys.exit(f"not in the project file: {', '.join(sorted(missing))}")
    return changed


def main(placed_path, out_path, solid_parts):
    with zipfile.ZipFile(placed_path) as source, zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as target:
        for item in source.infolist():
            data = source.read(item.filename)
            if item.filename == SETTINGS_FILE:
                data = with_solid_parts(data.decode(), solid_parts).encode()
            # The old G-code belongs to the settings before the change.
            if not item.filename.startswith("Metadata/plate_1.gcode"):
                target.writestr(item, data)
    print(f"  solid: {', '.join(solid_parts)}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
