#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
inkscape assets/miniatures/kaiser-hall.png --export-width=360 --export-filename=assets/miniatures/kaiser-print.png
python3 scripts/build.py
python3 scripts/prepress.py
work=$(mktemp -d)
ln -s "$PWD/assets" "$PWD/source" "$work/"
mkdir -p "$work"/{layouts,print,preview}
scripts="$PWD/scripts"
(cd "$work"; python3 "$scripts/build.py" --poster; python3 "$scripts/prepress.py")
cmp preview/back.png "$work/preview/back.png"
mkdir -p version-B/{layouts,preview,print}
cp "$work"/layouts/front.svg version-B/layouts/
cp "$work"/preview/{front.png,proof.pdf,check-A4.pdf} version-B/preview/
cp "$work"/print/* version-B/print/
