# Kids' Activity Books 🎨

Print-at-home activity books for a ~7-year-old, designed for a **black & white printer**
(pure black line-art on white — light on ink, big friendly shapes).

## Build them

```bash
bash package.sh
```

Everything is generated into **`output/`** (git-ignored): individual + combined PDFs in
`output/pdfs/`, plus QA preview images in `output/qa/`.

## The books (`output/pdfs/`)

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

Build a subset with e.g. `bash package.sh pouch swim`.

## Each book has 8 pages

1. **Cover** – with a "this book belongs to" line
2. **Coloring** – a big themed picture
3. **Math** – 6 themed story problems + a counting box (addition/subtraction within 20)
4. **Maze** – help the character reach the goal
5. **Word Search** – 8 themed words to find
6. **Color by Number** – color the squares to reveal a surprise picture
7. **Dot-to-Dot** – connect the numbers to reveal a themed shape
8. **Create & Draw** – an open design activity + fun facts

> No answer key is printed in the books. (The generator still exists — rebuild a book with
> `build_booklet(theme, answers=True)` if you ever want a grown-up answer sheet.)

### Grammar worksheet (`nouns`)

`theme_nouns.py` is a different kind of print — an 8-page **common & proper nouns** practice
worksheet (learn the rule → circle the proper noun → circle & underline in sentences → sort into
two columns → fix the capital letters → write your own & match → write & draw). It reuses the same
framed black-and-white look but has its own exercises instead of puzzles, so it defines a
`build_html()` function (which `build.py` / `package.sh` detect automatically) rather than a `theme`
dict. A grown-up answer sheet is available with `python3 qabuild.py nouns` (→ `output/nouns_ans.html`,
render with `bash render.sh nouns_ans`); it is **not** printed in the child's copy.

**Difficulty knobs** (per theme dict): set `ws_dirs = WS_HARD` (from `engine`) so word-search words
hide backwards and on all diagonals; a bigger `maze` (e.g. `15×15`); harder `math` (two-step,
"groups of", and missing-addend problems); more colors / a bigger `cbn` grid; and more `dots`. The
football, basketball, nail, barbie, janmashtami, bheem, machines and environment books use this
harder set; the first eight use the easy default.

## Printing tips

- Print **US Letter**, **100% / Actual Size** (not "fit to page"), single-sided.
- **Black & white / grayscale** is perfect. Crayons or colored pencils for the coloring,
  color-by-number, and design pages.
- Re-print page 2 (coloring) or page 6 (color-by-number) as many times as you like!

*Files are vector PDFs, so they stay crisp at any print size.*

## Project layout

```
engine.py          rendering toolkit + puzzle generators
build.py           build one book's HTML  ->  output/<name>.html
render.sh          HTML -> PDF (+ QA pngs) via headless Chrome
package.sh         build + render books (default all) + merge  ->  output/pdfs/
open-output.sh     open the output/ folder in the file manager (Ubuntu/Linux)
qabuild.py         build a book WITH answer key appended (QA only)
theme_*.py         one module per book (karate, cricket, hair, kpop, pouch, engineer,
                   comm, swim, football, basketball, nail, barbie, janmashtami,
                   bheem, machines, environment — puzzle books;
                   nouns — a grammar worksheet with its own build_html())
feedback/          your notes for the next iteration (tracked in git)
output/            generated PDFs + previews (git-ignored)
```

## Feedback

Put notes in [`feedback/`](feedback/) and I'll fold them into the next round.
