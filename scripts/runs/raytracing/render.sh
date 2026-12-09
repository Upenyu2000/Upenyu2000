#!/usr/bin/env bash
# Render the RayTracing project headlessly with its own Sphere and Vector classes, then build the GIF.
# Usage: PROJECTS_DIR=/path/to/clones scripts/runs/raytracing/render.sh
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
PROJECTS="${PROJECTS_DIR:-$(cd "$HERE/../../../.." && pwd)}"
REPO="$(find "$PROJECTS" -maxdepth 1 -type d -iname raytracing | head -1)"
[ -n "$REPO" ] || { echo "Clone RayTracing into $PROJECTS first (or set PROJECTS_DIR)." >&2; exit 1; }
SRC="$REPO/src/main/java/com/example/raytracing"
WORK="$(mktemp -d)"
PKG="$WORK/src/com/example/cs255_1"   # the package the project's classes declare
mkdir -p "$PKG" "$WORK/build" "$WORK/frames"
cp "$SRC/Vector.java" "$SRC/Sphere.java" "$HERE/HeadlessRender.java" "$PKG/"
javac -d "$WORK/build" "$PKG"/*.java
java -cp "$WORK/build" com.example.cs255_1.HeadlessRender "$WORK/frames" 48
python3 "$HERE/make_gif.py" "$WORK/frames" "$HERE/raytracing-live.gif"
rm -rf "$WORK"
