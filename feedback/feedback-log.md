# Feedback Log

Newest entries at the top. Each round: **Feedback** (what you asked) → **Changes** (what I did).

---

## 2026-06-07 — v1 baseline + first tweaks

**Feedback**
- Good start. Move generated output to a separate, git-ignored directory.
- Keep a dedicated place to store all feedback.
- Remove the answers (answer key) from each printed book.

**Changes**
- Moved all generated artifacts (`*.html`, `*.pdf`, `pdfs/`, `qa/`) into `output/`, which is now
  git-ignored. Updated `build.py`, `render.sh`, `package.sh` to read/write there.
- Added this `feedback/` folder (tracked in git).
- Removed the answer-key page from every book → each book is now **8 pages**. The answer-key
  generator (`p_answers`) is kept in `engine.py` but no longer included in the prints
  (rebuild with answers via `build_booklet(theme, answers=True)` if ever wanted).
- Initialized git and committed the baseline.

---

## 2026-06-10 — four new books

**Feedback**
- Make PDFs for: (1) Mini Pouch Craft, (2) Mechanical Engineer, (3) EVS in communication skills, (4) Swimming.

**Changes**
- Added four new theme modules + books (8 pages each, same format, no answer key):
  `theme_pouch.py` (drawstring pouch / sewing), `theme_engineer.py` (robot + gears),
  `theme_comm.py` (Communication — interpreted as a kid-level EVS book on talking/listening +
  letters/phones, with words like HELLO/PLEASE/LISTEN), `theme_swim.py` (swimmer, pool, fish).
- Added reusable `rays()` and `ribbon()` helpers to `engine.py`; added `qabuild.py` (renders a book
  with the answer key appended for QA only).
- Made `package.sh` data-driven: `bash package.sh [theme ...]` (default all 8) → friendly-named PDFs +
  `All-Activity-Books.pdf`.
- Visually QA'd every cover/coloring page and verified each puzzle solves (dot-to-dot reveals: pouch,
  gear, speech bubble, goggles; color-by-number reveals: pouch, robot, envelope, fish) and all math
  answers are correct.

> Open question for #3 (Communication): I read "EVS in communication skills" as a general kid-level
> communication book. If you meant something narrower (e.g. only *means of communication*, or only
> *manners/soft skills*), drop a note here and I'll refocus it.

---

## 2026-07-13 — subject workbooks (next level)

**Feedback**
- Take it to the next level: activities related to school subjects — Maths, English,
  EVS, Gujarati and Hindi.
- Anything else applicable at this age to learn with fun.
- Something for writing practice — he is slow with writing.
- Make all of these PDFs.

**Changes**
- Added a second kind of book: **subject workbooks** (10 pages each, US Letter, B&W):
  - `Maths-Mania-Workbook` — numbers to 100, vertical +/− with story sums, number bonds,
    fact families, doubles, skip counting, patterns, <,>,=, ordering, shapes,
    telling time (read + draw hands), ₹ money.
  - `English-Fun-Workbook` — beginning/ending sounds, sight-word tracing, naming words,
    opposites, plurals & a/an, sentence unscramble, fix-the-capitals, a reading story with
    questions, rhymes, look-and-write picture composition.
  - `EVS-Explorer-Workbook` — me & my family, parts of a plant (labeling), animal homes &
    babies, five senses, everyday vs sometimes food, water & saving water, seasons,
    traffic lights & safety (incl. memorising a grown-up's phone number), community helpers.
  - `Gujarati-Majaa-Workbook` — સ્વર/વ્યંજન tracing boxes, બારાક્ષરી (ક family + ગ to try),
    letter→word matching with meanings, word/sentence trace-and-copy, અંક ૧–૧૦.
  - `Hindi-Mazaa-Workbook` — same structure for Hindi (स्वर/व्यंजन, बाराखड़ी, गिनती १–१०).
  - `Writing-Gym-Workbook` — **the slow-writing helper**: pencil-gym pattern rows
    (lines/zigzags/waves/cups/loops/spirals), A–Z and a–z tracing on 4-line ruling,
    numbers, tricky twins (b/d, p/q), word workout, sentence copywork (incl. the
    every-letter fox sentence), race-the-clock speed games with star ratings, journal page.
    Tracing = light-gray letters to write over; designed for a-page-a-day.
  - `Brain-Games-Workbook` — 4×4 sudoku (verified unique solutions), odd one out,
    A=1…Z=26 secret code, riddles, copy-the-grid dot drawing, tic-tac-toe +
    dots-and-boxes, days & months, count & tally, and a completion certificate.
- New `wb_engine.py` (worksheet toolkit: ruled 4-line tracing, trace boxes, matching
  columns, vertical sums, analog clocks, ₹ coins/notes, sudoku generator+checker,
  pencil-pattern rows) + `book_*.py` modules + `buildwb.py`.
- `package.sh` now builds both kinds (15 books) and merges `All-Subject-Workbooks.pdf`
  alongside `All-Activity-Books.pdf`. `render.sh` falls back to any installed
  Chromium if `google-chrome` is missing.
- Gujarati/Hindi rendered with Noto Sans Gujarati/Devanagari (needs `fonts-noto-core`);
  visually QA'd every page of all 7 workbooks (matras, conjuncts ક્ષ/જ્ઞ/क्ष verified).

---

## (next round goes here)

**Feedback**
-

**Changes**
-
