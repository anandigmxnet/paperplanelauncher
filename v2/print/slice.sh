#!/bin/bash
# Makes one print file of the plan. The shared print-files skill does the work:
# it packs the parts on the bed, slices, checks the result and completes the file.
# Usage: slice.sh <print file name from v2/print/plates.json>
HERE=$(dirname "$(readlink -f "$0")")
exec bash "$HERE/../../../.claude/skills/print-files/scripts/slice.sh" "$HERE/plates.json" "$1"
