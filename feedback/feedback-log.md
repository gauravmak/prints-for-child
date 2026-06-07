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

## (next round goes here)

**Feedback**
-

**Changes**
-
