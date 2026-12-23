#!/bin/bash
# Makes one print file in which some parts are solid and the others are not.
# Works like slice.sh of the print-files skill, with one more step between the two slicer runs.
# Usage: bash slice_mixed_plate.sh <plan.json> <print file name> <solid part name>...
set -e
TOOLS=$(dirname "$(readlink -f "$0")")
SKILL=/home/ahanika/personel/solidcraft/.claude/skills/print-files
SCRIPTS=$SKILL/scripts
export PYTHONDONTWRITEBYTECODE=1
PLAN=$(readlink -f "$1"); PLATE=$2; SOLID_PARTS=("${@:3}")
PRINT_FILES=$(dirname "$PLAN")/$(jq -r '.print_files' "$PLAN")
WORK=$(dirname "$PLAN")/slicer_work
PLACED=$WORK/$PLATE
PRESET=$(jq -r --arg plate "$PLATE" '.plates[$plate].preset' "$PLAN")
mkdir -p "$PRINT_FILES" "$PLACED"
bash "$SKILL/slicer/setup.sh"

echo "$PLATE: packing"
(cd "$SCRIPTS" && uv run -q --with numpy --with scipy --with rectpack python pack_plate.py "$PLAN" "$PLATE" "$PLACED")

slicer_step() {
  docker run --rm -v ~/.local/share/bambustudio/squashfs-root:/bs -v "$PLACED":/work:ro -v "$WORK":/out \
    -v "$SKILL/slicer":/slicer:ro -v "$TOOLS":/tools:ro bambu-slicer bash /tools/slicer_step.sh "$PRESET" "$@"
}
(cd "$PLACED" && slicer_step "$PLATE.placed.3mf" *.stl)
python3 "$TOOLS/make_parts_solid.py" "$WORK/$PLATE.placed.3mf" "$WORK/$PLATE.mixed.3mf" "${SOLID_PARTS[@]}"
slicer_step "$PLATE.gcode.3mf" "/out/$PLATE.mixed.3mf"
jq -e '.return_code == 0' "$WORK/$PLATE.gcode.result.json" > /dev/null || { echo "$PLATE: the slicer failed"; exit 1; }

(cd "$SCRIPTS" && uv run -q --with numpy --with scipy --with rectpack python check_print_set.py "$PLAN" \
  --plate "$PLATE" --file "$WORK/$PLATE.gcode.3mf" --skip-model)
cp "$WORK/$PLATE.gcode.3mf" "$PRINT_FILES/$PLATE.gcode.3mf"
(cd "$SCRIPTS" && uv run -q --with pillow python complete_print_file.py "$PRINT_FILES/$PLATE.gcode.3mf")
