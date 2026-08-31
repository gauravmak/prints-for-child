# Kids' Activity Books 🎨

Print-at-home books for a ~7-year-old, designed for a **black & white printer**
(pure black line-art on white — light on ink, big friendly shapes).

Two kinds of books:

- **Fun activity books** — themed coloring/puzzle books (karate, cricket, …)
- **Subject workbooks** — school-subject practice (Maths, English, EVS, Gujarati,
  Hindi) plus handwriting and brain games

## Build them

```bash
bash package.sh              # everything (24 books)
bash package.sh maths hindi  # just a subset
```

Everything is generated into **`output/`** (git-ignored): individual + combined PDFs in
`output/pdfs/`, plus QA preview images in `output/qa/`.

> Requirements: Chrome/Chromium headless, `poppler-utils` (pdftoppm/pdfunite), and
> `fonts-noto-core` for the Gujarati/Hindi books.

## Fun activity books (`output/pdfs/`) — 8 pages each

| File | Theme |
|------|-------|
| `Karate-Activity-Book.pdf` | Karate |
| `Cricket-Activity-Book.pdf` | Cricket |
| `Hair-Salon-Activity-Book.pdf` | Girl hair styling |
| `KPop-Golden-Activity-Book.pdf` | K-Pop superstar (inspired by *KPop Demon Hunters* & the song *Golden*) |
| `Mini-Pouch-Craft-Activity-Book.pdf` | Mini pouch craft / sewing |
| `Mechanical-Engineer-Activity-Book.pdf` | Mechanical engineer (robots & gears) |
| `Communication-EVS-Activity-Book.pdf` | Communication (EVS: talking, listening, letters, phones) |
| `Swimming-Activity-Book.pdf` | Swimming |
| `Football-Activity-Book.pdf` | Football / soccer *(harder set)* |
| `Basketball-Activity-Book.pdf` | Basketball *(harder set)* |
| `Nail-Art-Activity-Book.pdf` | Nail art *(harder set)* |
| `Barbie-Hair-Color-Activity-Book.pdf` | Barbie hair color / doll salon *(harder set)* |
| `Common-and-Proper-Nouns-Worksheet.pdf` | Grammar practice: common & proper nouns *(worksheet, not a puzzle book)* |
| `Janmashtami-Activity-Book.pdf` | Janmashtami — matki, flute, peacock feather, cows *(harder set)* |
| `Chhota-Bheem-Activity-Book.pdf` | A brave little village hero — laddoos, huts, mangoes *(harder set)* |
| `Simple-Machines-Activity-Book.pdf` | Simple machines: gears, pulleys, levers, ramps *(harder set, EVS)* |
| `Environment-EVS-Activity-Book.pdf` | Environment: trees, water, the three R's *(harder set, EVS)* |
| `All-Activity-Books.pdf` | All seventeen, combined (136 pages) |

Each has: cover, coloring, math story sums, maze, word search, color-by-number,
dot-to-dot, and a create & draw page. No answer key is printed (rebuild with
`build_booklet(theme, answers=True)` for a grown-up sheet).

**Difficulty knobs** (per theme dict): set `ws_dirs = WS_HARD` (from `engine`) so word-search words
hide backwards and on all diagonals; a bigger `maze` (e.g. `15×15`); harder `math` (two-step,
"groups of", and missing-addend problems); more colors / a bigger `cbn` grid; and more `dots`. The
football, basketball, nail, barbie, janmashtami, bheem, machines and environment books use this
harder set; the first eight use the easy default.

### Grammar worksheet (`nouns`)

`theme_nouns.py` is a different kind of print — an 8-page **common & proper nouns** practice
worksheet (learn the rule → circle the proper noun → circle & underline in sentences → sort into
two columns → fix the capital letters → write your own & match → write & draw). It reuses the same
framed black-and-white look but has its own exercises instead of puzzles, so it defines a
`build_html()` function (which `build.py` / `package.sh` detect automatically) rather than a `theme`
dict. A grown-up answer sheet is available with `python3 qabuild.py nouns` (→ `output/nouns_ans.html`,
render with `bash render.sh nouns_ans`); it is **not** printed in the child's copy.

## Subject workbooks (`output/pdfs/`) — 10 pages each

| File | What's inside |
|------|---------------|
| `Maths-Mania-Workbook.pdf` | Numbers to 100, addition & subtraction (with story sums), number bonds & fact families, skip counting, comparing numbers, shapes, telling time, ₹ money |
| `English-Fun-Workbook.pdf` | Letter sounds, sight words, naming words, opposites, plurals & a/an, sentence unscramble, reading comprehension, rhymes, picture writing |
| `EVS-Explorer-Workbook.pdf` | Me & my family, parts of a plant, animal homes & babies, five senses, food sorting, water, seasons, safety rules, community helpers |
| `Gujarati-Majaa-Workbook.pdf` | સ્વર + વ્યંજન tracing, બારાક્ષરી, letter→word matching, word & sentence copywork, Gujarati numerals ૧–૧૦ |
| `Hindi-Mazaa-Workbook.pdf` | स्वर + व्यंजन tracing, बाराखड़ी, letter→word matching, word & sentence copywork, Hindi numerals १–१० |
| `Writing-Gym-Workbook.pdf` | **Handwriting builder for a slow writer**: pencil-gym patterns, capital & small letter tracing on 4-line ruling, tricky twins (b/d, p/q), word & sentence copywork, race-the-clock speed games, journal page |
| `Brain-Games-Workbook.pdf` | 4×4 sudoku, odd one out, secret codes, riddles, copy-the-grid drawing, two-player games, days & months, count & tally, completion certificate |
| `All-Subject-Workbooks.pdf` | All seven, combined (70 pages) |

Tracing pages use light-gray letters to write over and dashed practice boxes.
The Writing Gym is built for "little and often" — one page a day.

## Printing tips

- Print **US Letter**, **100% / Actual Size** (not "fit to page"), single-sided.
- **Black & white / grayscale** is perfect. Crayons or colored pencils for the coloring,
  color-by-number, and design pages.
- Re-print any tracing/practice page as many times as you like — that's the point!

*Files are vector PDFs, so they stay crisp at any print size.*

## Project layout

```
engine.py          rendering toolkit + puzzle generators (activity books)
wb_engine.py       worksheet toolkit: ruled tracing lines, trace boxes, matching
                   columns, vertical sums, clocks, ₹ money, sudoku, pattern rows
build.py           build one activity book's HTML  ->  output/<name>.html
buildwb.py         build one subject workbook's HTML  ->  output/<name>.html
render.sh          HTML -> PDF (+ QA pngs) via headless Chrome/Chromium
package.sh         build + render books (default all) + merge  ->  output/pdfs/
open-output.sh     open the output/ folder in the file manager (Ubuntu/Linux)
qabuild.py         build an activity book WITH answer key appended (QA only)
theme_*.py         one module per activity book (karate, cricket, hair, kpop, pouch,
                   engineer, comm, swim, football, basketball, nail, barbie,
                   janmashtami, bheem, machines, environment — puzzle books;
                   nouns — a grammar worksheet with its own build_html())
book_*.py          one module per subject workbook (maths, english, evs,
                   gujarati, hindi, writing, brain)
feedback/          your notes for the next iteration (tracked in git)
output/            generated PDFs + previews (git-ignored)
```

## Feedback

Put notes in [`feedback/`](feedback/) and I'll fold them into the next round.
