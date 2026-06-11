#!/usr/bin/env bash
# Open this project's generated output/ folder in the file manager.
#   ./open-output.sh          open output/
#   ./open-output.sh pdfs     open output/pdfs/ (the finished PDFs)
set -e
base="$(cd "$(dirname "$0")" && pwd)/output"
dir="$base${1:+/$1}"
mkdir -p "$dir"
for opener in xdg-open gio nautilus nemo thunar dolphin pcmanfm; do
  if command -v "$opener" >/dev/null 2>&1; then
    if [ "$opener" = gio ]; then ( gio open "$dir" >/dev/null 2>&1 & )
    else ( "$opener" "$dir" >/dev/null 2>&1 & ); fi
    echo "Opening $dir …"
    exit 0
  fi
done
echo "No file-manager opener found (tried xdg-open, gio, nautilus, …)." >&2
exit 1
