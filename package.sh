#!/usr/bin/env bash
# package.sh [key ...]  -> build + render the given books (default: all) to vector
# PDFs in output/pdfs/ with friendly names, then merge into combined packs.
# Two kinds of books:
#   themes    (theme_*.py, build.py)   -> fun activity books
#   workbooks (book_*.py,  buildwb.py) -> subject practice workbooks
# Test-practice papers (evsut2, engut2, hinut2, gujut2, mathut2) are not in the default set
# or the combined packs; build them by name:  bash package.sh evsut2 engut2 hinut2 gujut2 mathut2
set -e
cd "$(dirname "$0")"
out="output"
themes=(karate cricket hair kpop pouch engineer comm swim
        football basketball nail barbie nouns
        janmashtami bheem machines environment)
workbooks=(maths english evs gujarati hindi writing brain)
pretty() { case "$1" in
  karate)   echo "Karate-Activity-Book";;
  cricket)  echo "Cricket-Activity-Book";;
  hair)     echo "Hair-Salon-Activity-Book";;
  kpop)     echo "KPop-Golden-Activity-Book";;
  pouch)    echo "Mini-Pouch-Craft-Activity-Book";;
  engineer) echo "Mechanical-Engineer-Activity-Book";;
  comm)     echo "Communication-EVS-Activity-Book";;
  swim)     echo "Swimming-Activity-Book";;
  football)    echo "Football-Activity-Book";;
  basketball)  echo "Basketball-Activity-Book";;
  nail)        echo "Nail-Art-Activity-Book";;
  barbie)      echo "Barbie-Hair-Color-Activity-Book";;
  nouns)       echo "Common-and-Proper-Nouns-Worksheet";;
  janmashtami) echo "Janmashtami-Activity-Book";;
  bheem)       echo "Chhota-Bheem-Activity-Book";;
  machines)    echo "Simple-Machines-Activity-Book";;
  environment) echo "Environment-EVS-Activity-Book";;
  evsut2)      echo "EVS-Unit-Test-2-Practice-Papers";;
  engut2)      echo "English-Unit-Test-2-Practice-Papers";;
  hinut2)      echo "Hindi-Unit-Test-2-Practice-Papers";;
  gujut2)      echo "Gujarati-Unit-Test-2-Practice-Papers";;
  mathut2)     echo "Maths-Unit-Test-2-Practice-Papers";;
  maths)    echo "Maths-Mania-Workbook";;
  english)  echo "English-Fun-Workbook";;
  evs)      echo "EVS-Explorer-Workbook";;
  gujarati) echo "Gujarati-Majaa-Workbook";;
  hindi)    echo "Hindi-Mazaa-Workbook";;
  writing)  echo "Writing-Gym-Workbook";;
  brain)    echo "Brain-Games-Workbook";;
  *)        echo "$1-Book";; esac; }
is_workbook() { case " ${workbooks[*]} " in *" $1 "*) return 0;; *) return 1;; esac; }
order=("$@")
[ ${#order[@]} -eq 0 ] && order=("${themes[@]}" "${workbooks[@]}")
mkdir -p "$out/pdfs"
merge_themes=(); merge_wb=()
for k in "${order[@]}"; do
  if is_workbook "$k"; then python3 buildwb.py "$k" >/dev/null
  else python3 build.py "$k" >/dev/null; fi
  bash render.sh "$k" 90 >/dev/null
  p="$(pretty "$k")"
  cp "$out/$k.pdf" "$out/pdfs/$p.pdf"
  if is_workbook "$k"; then merge_wb+=("$out/pdfs/$p.pdf"); else merge_themes+=("$out/pdfs/$p.pdf"); fi
  echo "  built $out/pdfs/$p.pdf"
done
if [ ${#merge_themes[@]} -gt 1 ]; then
  pdfunite "${merge_themes[@]}" "$out/pdfs/All-Activity-Books.pdf"
  echo "  merged -> $out/pdfs/All-Activity-Books.pdf  (${#merge_themes[@]} books)"
fi
if [ ${#merge_wb[@]} -gt 1 ]; then
  pdfunite "${merge_wb[@]}" "$out/pdfs/All-Subject-Workbooks.pdf"
  echo "  merged -> $out/pdfs/All-Subject-Workbooks.pdf  (${#merge_wb[@]} workbooks)"
fi
ls -lh "$out"/pdfs/*.pdf
