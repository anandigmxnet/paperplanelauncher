#!/bin/bash
# Slices STL files from print_ready/ on one plate for the X2D.
# Usage: slice.sh <out-name> <process-preset> <stl>...
HERE=$(dirname "$(readlink -f "$0")")
docker run --rm -v ~/.local/share/bambustudio/squashfs-root:/bs -v "$HERE/print_ready":/work:ro -v "$HERE/slicer":/out bambu-slicer /out/run.sh "$@"
