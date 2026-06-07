#!/usr/bin/env bash
# render.sh <name> [dpi]  -> output/<name>.pdf from output/<name>.html, QA pngs in output/qa/
# PDFs are vector (printer-sharp); dpi only affects the QA preview pngs.
set -e
name="$1"
out="output"
mkdir -p "$out/qa"
prof="$(mktemp -d)"
google-chrome --headless=new --no-sandbox --disable-gpu --no-pdf-header-footer \
  --user-data-dir="$prof" --print-to-pdf="$out/${name}.pdf" "$out/${name}.html" \
  >/tmp/chrome_${name}.log 2>&1
rm -rf "$prof"
rm -f "$out/qa/${name}-"*.png
pdftoppm -png -r "${2:-72}" "$out/${name}.pdf" "$out/qa/${name}" >/dev/null 2>&1
n=$(ls "$out/qa/${name}-"*.png 2>/dev/null | wc -l)
echo "${out}/${name}.pdf rendered: ${n} pages -> ${out}/qa/${name}-*.png"
