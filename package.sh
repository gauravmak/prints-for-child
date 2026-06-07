#!/usr/bin/env bash
# Build + render all four booklets to crisp vector PDFs, give them friendly
# names, and merge into one combined pack. All artifacts land in output/ (gitignored).
set -e
cd "$(dirname "$0")"
out="output"
order=(karate cricket hair kpop)
pretty_karate="Karate-Activity-Book"
pretty_cricket="Cricket-Activity-Book"
pretty_hair="Hair-Salon-Activity-Book"
pretty_kpop="KPop-Golden-Activity-Book"
mkdir -p "$out/pdfs"
for k in "${order[@]}"; do
  python3 build.py "$k" >/dev/null
  bash render.sh "$k" 90 >/dev/null
  pv="pretty_${k}"; cp "$out/$k.pdf" "$out/pdfs/${!pv}.pdf"
  echo "  built $out/pdfs/${!pv}.pdf"
done
pdfunite "$out/pdfs/${pretty_karate}.pdf" "$out/pdfs/${pretty_cricket}.pdf" \
         "$out/pdfs/${pretty_hair}.pdf"   "$out/pdfs/${pretty_kpop}.pdf" \
         "$out/pdfs/All-Four-Activity-Books.pdf"
echo "  merged -> $out/pdfs/All-Four-Activity-Books.pdf"
ls -lh "$out"/pdfs/*.pdf
