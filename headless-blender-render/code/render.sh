#!/usr/bin/env bash
# usage: render.sh [--blend file.blend] --out DIR [--frames 1|1-24] [--res WxH] [--engine CYCLES|EEVEE] [--samples N] [--device CPU|GPU]
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
BLEND=""
ARGS=()
while [ $# -gt 0 ]; do
  case "$1" in
    --blend) BLEND="$2"; shift 2;;
    *) ARGS+=("$1"); shift;;
  esac
done
BLENDER="${BLENDER:-blender}"
if [ -n "$BLEND" ]; then
  exec "$BLENDER" -b "$BLEND" --factory-startup -noaudio --python "$HERE/render_scene.py" -- --use-file "${ARGS[@]}"
else
  exec "$BLENDER" -b --factory-startup -noaudio --python "$HERE/render_scene.py" -- "${ARGS[@]}"
fi
