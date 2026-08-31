#!/usr/bin/env bash
# package.sh [theme ...]  -> build + render the given themes (default: all) to vector
# PDFs in output/pdfs/ with friendly names, then merge into one combined pack.
set -e
cd "$(dirname "$0")"
out="output"
pretty() { case "$1" in
  karate)   echo "Karate-Activity-Book";;
  cricket)  echo "Cricket-Activity-Book";;
  hair)     echo "Hair-Salon-Activity-Book";;
  kpop)     echo "KPop-Golden-Activity-Book";;
  pouch)      echo "Mini-Pouch-Craft-Activity-Book";;
  engineer)   echo "Mechanical-Engineer-Activity-Book";;
  comm)       echo "Communication-EVS-Activity-Book";;
  swim)       echo "Swimming-Activity-Book";;
  football)   echo "Football-Activity-Book";;
  basketball) echo "Basketball-Activity-Book";;
  nail)       echo "Nail-Art-Activity-Book";;
  barbie)     echo "Barbie-Hair-Color-Activity-Book";;
  nouns)      echo "Common-and-Proper-Nouns-Worksheet";;
  janmashtami) echo "Janmashtami-Activity-Book";;
  bheem)       echo "Chhota-Bheem-Activity-Book";;
  machines)    echo "Simple-Machines-Activity-Book";;
  environment) echo "Environment-EVS-Activity-Book";;
  *)          echo "$1-Activity-Book";; esac; }
order=("$@")
[ ${#order[@]} -eq 0 ] && order=(karate cricket hair kpop pouch engineer comm swim \
                                 football basketball nail barbie nouns \
                                 janmashtami bheem machines environment)
mkdir -p "$out/pdfs"
merge=()
for k in "${order[@]}"; do
  python3 build.py "$k" >/dev/null
  bash render.sh "$k" 90 >/dev/null
  p="$(pretty "$k")"
  cp "$out/$k.pdf" "$out/pdfs/$p.pdf"
  merge+=("$out/pdfs/$p.pdf")
  echo "  built $out/pdfs/$p.pdf"
done
pdfunite "${merge[@]}" "$out/pdfs/All-Activity-Books.pdf"
echo "  merged -> $out/pdfs/All-Activity-Books.pdf  (${#merge[@]} books)"
ls -lh "$out"/pdfs/*.pdf
