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

## (next round goes here)

**Feedback**
-

**Changes**
-
