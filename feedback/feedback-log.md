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

## (next round goes here)

**Feedback**
-

**Changes**
-
