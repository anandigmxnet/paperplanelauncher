#!/bin/bash
# Slices the given STL files on one plate for the X2D. Usage: run.sh <out-name> <process-preset> <stl>...
OUT=$1; PROCESS=$2; shift 2
export LD_LIBRARY_PATH=/bs/bin:/bs/usr/lib
cd /work
/bs/bin/bambu-studio --debug 1 --arrange 1 \
  --load-settings "/out/presets/machine.json;/out/presets/$PROCESS.json" \
  --load-filaments "/out/presets/filament.json" \
  --slice 0 --outputdir /out --export-3mf "$OUT.gcode.3mf" "$@" 2>&1 | grep -v "Wayland\|XDG_RUNTIME\|glfw"
cp /out/result.json "/out/$OUT.result.json"
