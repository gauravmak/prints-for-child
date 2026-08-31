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

## 2026-06-17 — four harder books

**Feedback**
- Make PDFs for Football, Basketball, Nail art, Barbie Hair color — "a bit more difficult this time".

**Changes**
- Added a difficulty layer to `engine.py`: word search now takes `ws_dirs` (new `WS_EASY` /
  `WS_HARD` constants; `WS_HARD` adds backwards + all diagonals) and the instruction line warns when
  words are hidden backwards. The first eight books keep the easy default (unchanged).
- Added four new theme modules at the harder level: `theme_football.py` (soccer), `theme_basketball.py`,
  `theme_nail.py`, `theme_barbie.py` (generic glam doll, not a trademarked likeness). Each uses
  `ws_dirs=WS_HARD`, 10 words, a 15×15 maze, harder math (a two-step, a "groups of", and a
  missing-addend problem, numbers up to ~30), a 4–5 colour color-by-number, and a 28–40 point dot-to-dot.
- `package.sh` now knows all 12 books; `All-Activity-Books.pdf` is 96 pages.
- Built the four in parallel (one subagent each, self-verifying), then I QA'd every cover, coloring page,
  and answer key, and confirmed all puzzles solve and all math answers are correct.

> Note on "Football": I made it **association football / soccer** (round ball + net). If you meant
> **American football**, say so and I'll redo it.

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

## 2026-07-23 — grammar worksheet: common & proper nouns

**Feedback**
- Make an exercise to practise common nouns and proper nouns — he needs practice.

**Changes**
- Added `theme_nouns.py`, an 8-page **Common & Proper Nouns** practice worksheet (a grammar
  worksheet, not a puzzle book). Pages: cover (a "HELLO, my name is…" badge) → Learn the Rule
  (common vs proper cards + a common→proper chart) → Circle the Proper Noun (warm-up pairs) →
  Circle & Underline (10 sentences, one common + one proper each) → Sort It Out (16-word bank into
  two columns) → Capital Letters (rewrite lowercase proper nouns + fix 4 sentences) → Your Turn
  (write your own proper nouns + a matching column) → Write & Draw. Convention throughout:
  **O circle = proper noun, ___ underline = common noun.** India-friendly examples
  (Rohan, Delhi, Ganga, Monday…); days/months treated as proper nouns.
- It reuses the engine's framed B&W look (`page`, `bubble_title`, base CSS) but is a worksheet, so
  it exposes `build_html(answers=False)` instead of a `theme` dict. Made `build.py` and `qabuild.py`
  detect `build_html()`, and added `nouns` to `package.sh` (pretty name
  `Common-and-Proper-Nouns-Worksheet`). Combined pack is now 13 books / 104 pages.
- No answer key in the child's copy (kept the preference); a grown-up answer sheet is available via
  `python3 qabuild.py nouns`. Visually QA'd all 8 pages + the answer sheet; fixed a name-badge
  overlap, made the proper-noun icon a clear crowned "A", and fixed two subtitles that were
  double-escaping `&` (engine `esc()`s subtitles, so they need a literal `&`).

> Note: examples lean Indian (Rohan, Delhi, Ganga…). Say the word and I can swap in different
> names/places, add more sentences, or make a harder follow-up (proper nouns for titles like
> "Uncle Ravi", or common/proper in longer paragraphs).

---

## 2026-08-31 — four new books: Janmashtami, Chhota Bheem, Machines, Environment

**Feedback**
- Make PDFs for: Janmashtami, Chhota Bheem, Machines, Environment.

**Changes**
- Added four new theme modules, all at the **harder level** (same knobs as the football/basketball
  set: `ws_dirs=WS_HARD`, 10 words, 15x15 maze, two-step / "groups of" / missing-addend math up to
  ~30, 4-5 colour color-by-number, 29-32 point dot-to-dot):
  - `theme_janmashtami.py` — matki (dahi handi), bansuri, peacock feather, cows, laddoos.
    Coloring page: a decorated matki hanging from a flower garland with little Krishna playing the
    flute and a cow. Dot-to-dot reveals a matki; color-by-number reveals a peacock feather.
  - `theme_bheem.py` — a **generic little village hero** (strong kid, laddoos, huts, mangoes),
    titled "LITTLE HERO / Brave Village Adventures". Same approach as the Barbie book: the file
    keeps the requested name (`Chhota-Bheem-Activity-Book.pdf`) but the art is not a drawing of the
    trademarked cartoon character. Dot-to-dot reveals a flexed strong arm (the cover art and the
    puzzle share one point list); color-by-number reveals a laddoo on a plate.
  - `theme_machines.py` — the six simple machines (gears, pulley + bucket, see-saw/lever, ramp).
    Kept clearly distinct from the existing mechanical-engineer (robot) book. Dot-to-dot reveals a
    spanner; color-by-number reveals a cog.
  - `theme_environment.py` — trees, clean water, the three R's, recycling. Dot-to-dot reveals a
    watering can; color-by-number reveals a fruit tree.
- `package.sh` now knows all 17 activity books; `All-Activity-Books.pdf` is 136 pages.
  Merged with the subject-workbook branch, so `bash package.sh` builds 24 books in all
  (17 activity books + 7 subject workbooks) and both combined packs. README updated.
- QA'd every page of all four books plus each grown-up answer sheet: mazes solve, all 10 words place
  in each word search, all math answers check out, and every dot-to-dot / color-by-number reveal was
  redrawn until it actually reads as the thing it claims to be (the pot, the arm, the spanner and the
  watering can each needed a reshape, and the recycling mark was rebuilt as three chasing arrows).

> Note on **Chhota Bheem**: as with Barbie, I made a generic brave-little-hero book rather than a
> likeness of the TV character. If you'd rather have something closer (e.g. the hero named in the
> text, or a Dholakpur-style village scene), say so and I'll adjust.
>
> Note on **Machines**: I read this as *simple machines* (EVS). If you meant machines at home
> (fan, mixer, washing machine, tractor...) or big vehicles, I can redo it that way.

---

## (next round goes here)

**Feedback**
-

**Changes**
-
