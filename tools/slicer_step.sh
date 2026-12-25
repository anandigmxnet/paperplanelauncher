#!/bin/bash
# Runs inside the slicer image. One slicer call, so the caller can change the project file between two calls.
# Usage: slicer_step.sh <process-preset> <out file name> <inputs...>
PROCESS=$1; OUT=$2
export LD_LIBRARY_PATH=/bs/bin:/bs/usr/lib
cd /work
# Arranging is off: pack_plate.py has placed the parts already.
/bs/bin/bambu-studio --debug 1 --arrange 0 \
  --load-settings "/slicer/presets/machine.json;/slicer/presets/$PROCESS.json" \
  --load-filaments "/slicer/presets/filament.json" \
  --slice 0 --outputdir /out --export-3mf "$OUT" "${@:3}" 2>&1 | grep -v "Wayland\|XDG_RUNTIME\|glfw\|ZFiller\|Invalid T command"
cp /out/result.json "/out/${OUT%.3mf}.result.json"
chmod -R a+rwX /out
