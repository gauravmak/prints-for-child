# -*- coding: utf-8 -*-
"""
Shared pieces for the Hindi / Gujarati unit-test practice papers (theme_hinut2, theme_gujut2).

These papers are picture-based (match a picture to its letter, write the first letter, tick the
odd picture, count and pick the number). Pictures are emoji from the Noto Color Emoji font, which
print in grey on a black-and-white printer. Page frame and question-heading styles come from
theme_evsut2.
"""
from engine import esc, FONT
from theme_evsut2 import CSS as BASE_CSS

CSS = BASE_CSS + """
.em { font-family:'Noto Color Emoji'; font-size:27pt; line-height:1.1; }
.top h1 { font-size:18pt; }
.top .syl { font-size:11pt; }
.qh { font-size:14pt; }
.q { margin-top:10px; }
.n { font-weight:700; font-size:13pt; min-width:24px; }
.lt { font-size:21pt; font-weight:700; white-space:nowrap; }
/* match the following */
.match { width:4.3in; margin:4px auto 0; }
.mrow { display:flex; align-items:center; height:0.5in; }
.mrow .dot { width:9px; height:9px; border-radius:50%; background:#111; margin:0 12px; }
.mrow .sp { flex:1; }
.mrow .lt { width:46px; text-align:center; }
/* picture + options */
.ogrid { display:grid; gap:6px 14px; margin-top:6px; }
.oitem { display:flex; align-items:center; gap:10px; }
.opts2 { display:flex; gap:9px; }
.opts2 span { border:1.8px solid #111; border-radius:9px; min-width:44px; height:42px; padding:0 8px;
              display:flex; align-items:center; justify-content:center; font-size:19pt; font-weight:700; }
.opts2.words span { font-size:17pt; min-width:74px; }
.opts2.tight { gap:6px; }
.opts2.tight span { min-width:38px; padding:0 3px; }
.oitem.tight { gap:6px; }
.oitem.tight .n { min-width:18px; }
.tick { display:inline-block; width:22px; height:22px; border:1.8px solid #111; border-radius:5px; }
/* rows of letter boxes */
.boxes { display:grid; gap:5px; margin-top:6px; }
.bx { border:1.8px solid #111; border-radius:8px; height:43px; display:flex; align-items:center;
      justify-content:center; font-size:20pt; font-weight:700; }
.pool { border:2px dashed #111; border-radius:12px; padding:5px 10px; margin-top:6px; display:flex;
        justify-content:space-around; font-size:22pt; font-weight:700; }
.two { display:grid; grid-template-columns:1fr 1fr; gap:12px; margin-top:8px; }
.two .col { font-size:13.5pt; font-weight:700; display:flex; align-items:flex-end; gap:8px; padding:8px 12px; }
.two .col i { flex:1; border-bottom:1.8px solid #111; height:30px; }
.word { font-size:22pt; font-weight:700; letter-spacing:.04em; display:flex; align-items:flex-end; gap:3px; }
.word u { display:inline-block; width:38px; height:38px; border:1.8px solid #111; border-radius:7px;
          text-decoration:none; }
.wline { flex:1; border-bottom:1.8px solid #111; height:34px; min-width:1.3in; }
.count { border:1.8px solid #111; border-radius:10px; padding:4px 8px; display:grid;
         grid-template-columns:repeat(10,1fr); gap:1px 2px; width:3.9in; }
.count .em { font-size:15pt; text-align:center; }
.trio { display:flex; gap:26px; align-items:center; }
.trio div { display:flex; align-items:center; gap:7px; }
.subh { font-size:13pt; font-weight:700; margin-top:7px; }
.eg { font-size:13pt; margin-top:5px; }
.pb .q { margin-top:24px; }
.pb .bx { height:52px; font-size:23pt; }
.pb .em { font-size:34pt; }
.pb .lt { font-size:24pt; }
.pb .oitem { gap:12px; }
.key p, .key li { font-size:11pt; line-height:1.45; }
.key .em { font-size:11pt; }
"""


def em(e):
    return "<span class='em'>%s</span>" % e


def qh(label, marks):
    return "<div class='qh'><div>%s</div><span>[%s]</span></div>" % (esc(label), esc(marks))


def match(pairs, order):
    """pairs = [(emoji, letter)] ; order = the letters as printed down the right-hand side."""
    rows = "".join(
        "<div class='mrow'>%s<span class='dot'></span><span class='sp'></span>"
        "<span class='dot'></span><span class='lt'>%s</span></div>" % (em(p[0]), esc(r))
        for p, r in zip(pairs, order))
    return "<div class='match'>%s</div>" % rows


def options(items, cols, words=False, nums=None, tight=False):
    """items = [(emoji_or_html, [choices])] -> numbered picture + boxed choices."""
    out = "<div class='ogrid' style='grid-template-columns:repeat(%d,1fr)'>" % cols
    for i, (pic, ch) in enumerate(items, 1):
        out += ("<div class='oitem%s'><span class='n'>%s.</span>%s<div class='opts2%s%s'>%s</div></div>"
                % (" tight" if tight else "", nums[i - 1] if nums else i, pic,
                   " words" if words else "", " tight" if tight else "",
                   "".join("<span>%s</span>" % esc(c) for c in ch)))
    return out + "</div>"


def boxes(seq, blanks, cols):
    """A grid of letter boxes; letters listed in `blanks` are left empty for the child to write."""
    cells = "".join("<div class='bx'>%s</div>" % ("" if s in blanks else esc(s)) for s in seq)
    return "<div class='boxes' style='grid-template-columns:repeat(%d,1fr)'>%s</div>" % (cols, cells)


def count_box(e, n):
    return "<div class='count'>%s</div>" % "".join(em(e) for _ in range(n))


def word_blank(word, idx):
    """A word with the letter at `idx` replaced by an empty box."""
    return "<span class='word'>%s</span>" % "".join(
        "<u></u>" if i == idx else esc(c) for i, c in enumerate(word))


def top(title, right, syl, name, date, marks):
    return (
        "<div class='top'><h1>%s <span>%s</span></h1><div class='syl'>%s</div>"
        "<div class='who'><div>%s: <i style='width:2.7in'></i></div>"
        "<div>%s: <i style='width:1.1in'></i></div>"
        "<div style='white-space:nowrap'>%s: <i style='width:0.5in'></i>&nbsp;/&nbsp;25</div></div></div>"
        % (esc(title), esc(right), esc(syl), esc(name), esc(date), esc(marks)))


def document(pages, script_font):
    css = CSS.replace("__FONT__", script_font + "," + FONT)
    return ("<!doctype html><html><head><meta charset='utf-8'><style>" + css
            + "</style></head><body>" + "".join(pages) + "</body></html>")
