# -*- coding: utf-8 -*-
"""
Subject-workbook engine: reusable worksheet building blocks on top of engine.py's
page scaffold. Everything stays pure black/gray line-art on white for a B&W printer.

Fonts: English/Latin uses the engine FONT stack; Gujarati and Hindi pages use the
Noto Sans Gujarati / Noto Sans Devanagari fonts (install fonts-noto-core).
"""
import random
from engine import esc, FONT, CSS as BASE_CSS

FONT_GU = "'Noto Sans Gujarati','Noto Serif Gujarati',sans-serif"
FONT_HI = "'Noto Sans Devanagari','Noto Serif Devanagari',sans-serif"
TRACE_FILL = "#c9c9c9"     # gray glyphs the child writes over
RULE_INK = "#111111"
RULE_SOFT = "#8a8a8a"

WB_CSS = """
.guj { font-family:'Noto Sans Gujarati','Noto Serif Gujarati',sans-serif; }
.hin { font-family:'Noto Sans Devanagari','Noto Serif Devanagari',sans-serif; }
.sec { display:flex; align-items:center; gap:10px; margin:10px 0 6px; }
.sec .b { width:26px; height:26px; border:2.4px solid #111; border-radius:8px;
          display:flex; align-items:center; justify-content:center;
          font-weight:800; font-size:13pt; flex:0 0 auto; }
.sec h2 { margin:0; font-size:13.5pt; letter-spacing:.02em; }
.sec h2 small { font-weight:600; color:#333; font-size:11pt; margin-left:8px; }
.blank { display:inline-block; min-width:70px; border-bottom:2.2px solid #111; height:1.1em;
         vertical-align:bottom; }
.bigblank { display:inline-block; width:64px; height:38px; border:2.2px solid #111;
            border-radius:8px; vertical-align:middle; }
.vsums { display:grid; grid-template-columns:repeat(4,1fr); gap:12px 18px; margin:6px 0; }
.vsum { border:2.2px solid #111; border-radius:12px; padding:8px 14px 10px;
        font-size:19pt; font-weight:700; font-variant-numeric:tabular-nums; }
.vsum .r { display:flex; justify-content:flex-end; gap:2px; letter-spacing:.15em; }
.vsum .op { margin-right:auto; }
.vsum .bar { border-top:2.6px solid #111; margin-top:4px; }
.vsum .ans { height:40px; }
.match { display:flex; justify-content:space-between; gap:20px; margin:4px 10px; }
.match .col { display:flex; flex-direction:column; gap:0; flex:1; }
.match .it { display:flex; align-items:center; gap:10px; font-size:14.5pt; font-weight:700;
             padding:7px 10px; border:2px solid #111; border-radius:10px; margin:5px 0;
             min-height:44px; }
.match .colL .it { justify-content:flex-end; text-align:right; }
.match .dot { width:12px; height:12px; border-radius:50%; background:#111; flex:0 0 auto; }
.mcq { font-size:14pt; font-weight:600; margin:7px 0; line-height:1.65; }
.mcq .opt { border:2px solid #111; border-radius:999px; padding:2px 12px; margin:0 4px;
            white-space:nowrap; display:inline-block; }
.numgrid { border-collapse:collapse; margin:6px auto; }
.numgrid td { border:1.6px solid #111; width:0.62in; height:0.42in; text-align:center;
              font-size:13.5pt; font-weight:700; font-variant-numeric:tabular-nums; }
.numgrid td.miss { background:#fff; }
.wordbox { display:flex; flex-wrap:wrap; gap:8px 14px; justify-content:center;
           border:2.4px dashed #111; border-radius:12px; padding:8px 12px;
           font-size:13.5pt; font-weight:700; margin:6px 0; }
.copyrow { margin:8px 0; }
.tickline { font-size:14pt; font-weight:600; margin:8px 0; display:flex; gap:10px;
            align-items:center; }
.tickline .cb { width:26px; height:26px; border:2.4px solid #111; border-radius:7px;
                flex:0 0 auto; }
.story { border:2.4px solid #111; border-radius:14px; padding:10px 16px; font-size:14pt;
         line-height:1.7; font-weight:600; margin:4px 0 8px; }
.sudoku { border-collapse:collapse; margin:4px auto; }
.sudoku td { border:1.6px solid #555; width:0.55in; height:0.55in; text-align:center;
             font-size:17pt; font-weight:800; }
.sudoku td.tl { border-left:3px solid #111; } .sudoku td.tt { border-top:3px solid #111; }
.sudoku tr td:last-child { border-right:3px solid #111; }
.sudoku tr:last-child td { border-bottom:3px solid #111; }
.codebox { display:flex; flex-wrap:wrap; gap:6px; justify-content:center; margin:6px 0; }
.codebox .c { display:flex; flex-direction:column; align-items:center; gap:3px; }
.codebox .c .sq { width:0.42in; height:0.46in; border:2.2px solid #111; border-radius:7px; }
.codebox .c .k { font-size:11.5pt; font-weight:800; }
.codebox .sp { width:0.25in; }
.minihd { text-align:center; font-size:12.5pt; font-weight:800; letter-spacing:.06em;
          text-transform:uppercase; margin:2px 0 4px; }
"""

def document(pages):
    css = (BASE_CSS + WB_CSS).replace("__FONT__", FONT)
    return ("<!doctype html><html><head><meta charset='utf-8'><style>" + css +
            "</style></head><body>" + "".join(pages) + "</body></html>")

def bubble(text, font=FONT, w=760, h=92, size=58, sw=8):
    t = esc(text)
    return (
      "<svg viewBox='0 0 %d %d' width='100%%' height='%dpt' preserveAspectRatio='xMidYMid meet'>"
      "<text x='%d' y='%d' text-anchor='middle' "
      "font-family=%r font-size='%d' font-weight='800' "
      "fill='#fff' stroke='#111' stroke-width='%d' stroke-linejoin='round' "
      "style='paint-order:stroke fill'>%s</text></svg>"
      % (w, h, int(h*0.78), w//2, int(h*0.74), font, size, sw, t)
    )

def page(title, subtitle, body_html, footer, title_font=FONT, title_size=58, title_sw=8,
         body_cls=""):
    return (
      "<div class='page'><div class='frame'></div><div class='frame2'></div>"
      "<div class='content'>"
      "<div class='hd'>" + bubble(title, font=title_font, size=title_size, sw=title_sw) +
      ("<div class='sub'>"+esc(subtitle)+"</div>" if subtitle else "") + "</div>"
      "<div class='body" + ((" "+body_cls) if body_cls else "") + "'>" + body_html + "</div>"
      "<div class='ft'>" + footer + "</div>"
      "</div></div>"
    )

def sec(num, title, hint=""):
    return ("<div class='sec'><span class='b'>%s</span><h2>%s%s</h2></div>"
            % (esc(num), esc(title),
               ("<small>"+esc(hint)+"</small>") if hint else ""))

def instr(text, small=""):
    return ("<p class='instr'>%s%s</p>"
            % (esc(text), ("<small>"+esc(small)+"</small>") if small else ""))

# ----------------------------------------------------------------------------
# handwriting: 4-line English ruling with optional gray trace text
# ----------------------------------------------------------------------------
def ruled_rows(rows, texts=None, row_h=66, font=FONT, fs=None, x0=14, letterspace=6,
               width=980, gap=16, start_x=None):
    """rows of 4-line handwriting ruling.  texts[i] (optional) = gray trace text."""
    texts = texts or []
    u = row_h/3.0
    fs = fs or u*1.95
    out = []
    total_h = rows*(row_h+gap) - gap + 8
    for i in range(rows):
        ty = i*(row_h+gap) + 4
        y0, y1, y2, y3 = ty, ty+u, ty+2*u, ty+3*u
        out.append("<line x1='0' y1='%g' x2='%d' y2='%g' stroke='%s' stroke-width='2'/>"
                   % (y0, width, y0, RULE_INK))
        out.append("<line x1='0' y1='%g' x2='%d' y2='%g' stroke='%s' stroke-width='1.4' "
                   "stroke-dasharray='7 6'/>" % (y1, width, y1, RULE_SOFT))
        out.append("<line x1='0' y1='%g' x2='%d' y2='%g' stroke='%s' stroke-width='2.2'/>"
                   % (y2, width, y2, RULE_INK))
        out.append("<line x1='0' y1='%g' x2='%d' y2='%g' stroke='%s' stroke-width='1.2'/>"
                   % (y3, width, y3, RULE_SOFT))
        if i < len(texts) and texts[i]:
            out.append("<text x='%g' y='%g' font-family=%s font-size='%g' font-weight='600' "
                       "fill='%s' letter-spacing='%g'>%s</text>"
                       % (x0 if start_x is None else start_x, y2-2, repr(font), fs,
                          TRACE_FILL, letterspace, esc(texts[i])))
    return ("<svg viewBox='0 -4 %d %g' width='100%%'>%s</svg>"
            % (width, total_h+4, "".join(out)))

# ----------------------------------------------------------------------------
# trace boxes: a row of square cells; the first `ntrace` contain gray glyphs
# ----------------------------------------------------------------------------
def trace_boxes(chars, per_row=None, cell=74, font=FONT, fs=None, ntrace=None, pad=8,
                width=980, rows_after=0):
    """chars: list of strings (one glyph/word per cell). ntrace=None -> all traced."""
    per_row = per_row or max(1, width // (cell+pad))
    fs = fs or cell*0.62
    n = len(chars)
    if ntrace is None: ntrace = n
    rows = (n + per_row - 1)//per_row + rows_after
    out = []
    H = rows*(cell+pad)
    idx = 0
    for r in range(rows):
        for c in range(per_row):
            x, y = c*(cell+pad), r*(cell+pad)
            out.append("<rect x='%g' y='%g' width='%g' height='%g' rx='10' fill='none' "
                       "stroke='#111' stroke-width='1.8' stroke-dasharray='6 5'/>"
                       % (x, y, cell, cell))
            if idx < n:
                ch = chars[idx]
                col = TRACE_FILL if idx < ntrace else "#fff"
                if idx < ntrace or True:
                    if idx < ntrace:
                        out.append("<text x='%g' y='%g' text-anchor='middle' font-family=%s "
                                   "font-size='%g' font-weight='600' fill='%s'>%s</text>"
                                   % (x+cell/2, y+cell*0.72, repr(font), fs, col, esc(ch)))
                idx += 1
        if idx >= n and r >= (n + per_row - 1)//per_row - 1 + rows_after:
            break
    return ("<svg viewBox='-2 -2 %d %g' width='100%%'>%s</svg>"
            % (per_row*(cell+pad)+2, H+2, "".join(out)))

def trace_line(text, font=FONT, fs=44, width=980, h=None, repeat=1, gap=28, x0=6,
               show_rule=True):
    """One free-form trace line: gray text repeated, with a baseline rule."""
    h = h or fs*1.5
    out = []
    y = fs*1.12
    x = x0
    for i in range(repeat):
        out.append("<text x='%g' y='%g' font-family=%s font-size='%g' font-weight='600' "
                   "fill='%s'>%s</text>" % (x, y, repr(font), fs, TRACE_FILL, esc(text)))
        x += fs*0.62*len(text) + gap
    if show_rule:
        out.append("<line x1='0' y1='%g' x2='%d' y2='%g' stroke='#111' stroke-width='1.8'/>"
                   % (h-4, width, h-4))
    return ("<svg viewBox='0 0 %d %g' width='100%%'>%s</svg>" % (width, h, "".join(out)))

# ----------------------------------------------------------------------------
# matching columns (draw a line from left dot to right dot)
# ----------------------------------------------------------------------------
def match_cols(pairs, seed=1, left_cls="", right_cls="", right_order=None):
    rights = [b for a, b in pairs]
    if right_order is None:
        rnd = random.Random(seed)
        while True:
            shuffled = rights[:]
            rnd.shuffle(shuffled)
            if all(shuffled[i] != rights[i] for i in range(len(rights))) or len(rights) < 2:
                break
        rights = shuffled
    else:
        rights = [rights[i] for i in right_order]
    L = "".join("<div class='it'><span class='%s'>%s</span><span class='dot'></span></div>"
                % (left_cls, a) for a, b in pairs)
    R = "".join("<div class='it'><span class='dot'></span><span class='%s'>%s</span></div>"
                % (right_cls, b) for b in rights)
    return ("<div class='match'><div class='col colL'>%s</div>"
            "<div class='col colR'>%s</div></div>" % (L, R))

# ----------------------------------------------------------------------------
# vertical sums grid
# ----------------------------------------------------------------------------
def vsums(problems, cols=4):
    cells = []
    for a, op, b in problems:
        cells.append(
          "<div class='vsum'>"
          "<div class='r'>%s</div>"
          "<div class='r'><span class='op'>%s</span>%s</div>"
          "<div class='bar'></div><div class='ans'></div></div>" % (a, op, b))
    return ("<div class='vsums' style='grid-template-columns:repeat(%d,1fr)'>%s</div>"
            % (cols, "".join(cells)))

# ----------------------------------------------------------------------------
# analog clock
# ----------------------------------------------------------------------------
import math as _m
def clock(h=None, m=0, r=52, hands=True):
    cx = cy = r+6
    out = ["<circle cx='%g' cy='%g' r='%g' fill='#fff' stroke='#111' stroke-width='3'/>"
           % (cx, cy, r)]
    for i in range(1, 13):
        a = _m.radians(i*30-90)
        out.append("<text x='%g' y='%g' text-anchor='middle' font-family=%s font-size='%g' "
                   "font-weight='800'>%d</text>"
                   % (cx+(r-13)*_m.cos(a), cy+(r-13)*_m.sin(a)+4.5, repr(FONT), r*0.24, i))
    for i in range(60):
        a = _m.radians(i*6-90)
        rr = 3.5 if i % 5 == 0 else 1.6
        out.append("<line x1='%g' y1='%g' x2='%g' y2='%g' stroke='#111' stroke-width='1.4'/>"
                   % (cx+(r-rr)*_m.cos(a), cy+(r-rr)*_m.sin(a),
                      cx+r*_m.cos(a), cy+r*_m.sin(a)))
    if hands and h is not None:
        ah = _m.radians((h % 12)*30 + m*0.5 - 90)
        am = _m.radians(m*6 - 90)
        out.append("<line x1='%g' y1='%g' x2='%g' y2='%g' stroke='#111' stroke-width='5' "
                   "stroke-linecap='round'/>" % (cx, cy, cx+r*0.5*_m.cos(ah), cy+r*0.5*_m.sin(ah)))
        out.append("<line x1='%g' y1='%g' x2='%g' y2='%g' stroke='#111' stroke-width='3' "
                   "stroke-linecap='round'/>" % (cx, cy, cx+r*0.74*_m.cos(am), cy+r*0.74*_m.sin(am)))
    out.append("<circle cx='%g' cy='%g' r='3.4' fill='#111'/>" % (cx, cy))
    return ("<svg viewBox='0 0 %g %g' width='%g'>%s</svg>"
            % (2*(r+6), 2*(r+6), 2*(r+6), "".join(out)))

# ----------------------------------------------------------------------------
# rupee coins / notes
# ----------------------------------------------------------------------------
def coin(v, r=30):
    return ("<svg viewBox='0 0 %g %g' width='%g'>"
            "<circle cx='%g' cy='%g' r='%g' fill='#fff' stroke='#111' stroke-width='3'/>"
            "<circle cx='%g' cy='%g' r='%g' fill='none' stroke='#111' stroke-width='1.2' "
            "stroke-dasharray='3 3'/>"
            "<text x='%g' y='%g' text-anchor='middle' font-family=%s font-size='%g' "
            "font-weight='800'>₹%s</text></svg>"
            % (2*(r+3), 2*(r+3), 2*(r+3), r+3, r+3, r, r+3, r+3, r-5,
               r+3, r+3+r*0.28, repr(FONT), r*0.72, v))

def note(v, w=92, h=44):
    return ("<svg viewBox='0 0 %g %g' width='%g'>"
            "<rect x='2' y='2' width='%g' height='%g' rx='7' fill='#fff' stroke='#111' "
            "stroke-width='2.6'/>"
            "<rect x='7' y='7' width='%g' height='%g' rx='5' fill='none' stroke='#111' "
            "stroke-width='1' stroke-dasharray='4 3'/>"
            "<text x='%g' y='%g' text-anchor='middle' font-family=%s font-size='%g' "
            "font-weight='800'>₹%s</text></svg>"
            % (w+4, h+4, w+4, w, h, w-10, h-10, (w+4)/2, (h+4)/2+7, repr(FONT), h*0.5, v))

# ----------------------------------------------------------------------------
# 4x4 sudoku
# ----------------------------------------------------------------------------
def sudoku4(seed, blanks=8, symbols=("1","2","3","4")):
    base = [[1,2,3,4],[3,4,1,2],[2,1,4,3],[4,3,2,1]]
    rnd = random.Random(seed)
    p = list(rnd.sample([1,2,3,4], 4))                       # relabel
    grid = [[p[v-1] for v in row] for row in base]
    for band in (0, 1):                                       # swap rows in bands
        if rnd.random() < .5:
            r = band*2
            grid[r], grid[r+1] = grid[r+1], grid[r]
    if rnd.random() < .5:                                     # swap column stacks
        grid = [[row[2], row[3], row[0], row[1]] for row in grid]
    cells = rnd.sample(range(16), blanks)
    shown = [[("" if r*4+c in cells else symbols[grid[r][c]-1]) for c in range(4)]
             for r in range(4)]
    return shown, [[symbols[v-1] for v in row] for row in grid]

def render_sudoku(shown):
    rows = []
    for r, row in enumerate(shown):
        tds = []
        for c, v in enumerate(row):
            cls = []
            if c % 2 == 0: cls.append("tl")
            if r % 2 == 0: cls.append("tt")
            tds.append("<td class='%s'>%s</td>" % (" ".join(cls), esc(v)))
        rows.append("<tr>%s</tr>" % "".join(tds))
    return "<table class='sudoku'>%s</table>" % "".join(rows)

# ----------------------------------------------------------------------------
# misc small helpers
# ----------------------------------------------------------------------------
def blankline(w=70):
    return "<span class='blank' style='min-width:%dpx'></span>" % w

def draw_box(h="1.6in", label=""):
    lab = ("<div style='text-align:center;font-size:11pt;font-weight:700;margin-top:2px'>%s</div>"
           % esc(label)) if label else ""
    return ("<div style='border:2.4px solid #111;border-radius:14px;height:%s'></div>%s"
            % (h, lab))

def check_items(items):
    return "".join("<div class='tickline'><span class='cb'></span><span>%s</span></div>"
                   % it for it in items)

def p_cover(title, subtitle, emblem_svg, tag="SUBJECT PRACTICE WORKBOOK",
            tag2="Learn · Practice · Have Fun", footer="Made with love ❤  •  Print me!",
            title_font=FONT, title_size=58, title_sw=8, name_label="This book belongs to:",
            age_line="Ages 6–8"):
    body = (
      "<div class='center' style='flex:1;flex-direction:column'>"
      "<svg viewBox='0 0 200 200' width='62%' style='max-height:4.7in'>"+emblem_svg+"</svg>"
      "<div style='font-size:14pt;font-weight:700;letter-spacing:.1em;margin-top:6px'>"
      + esc(tag) + "</div>"
      "<div style='font-size:12pt;font-weight:700;margin-top:2px'>" + esc(tag2) + "</div>"
      "</div>"
      "<div class='namelines'>"
      "<div class='line'>" + esc(name_label) + " <span class='rule'></span></div>"
      "<div class='line' style='font-weight:600;font-size:13pt'>" + esc(age_line) +
      " &nbsp;&nbsp; My age: <span class='rule' style='max-width:90px'></span>"
      "&nbsp;&nbsp; Date: <span class='rule' style='max-width:150px'></span></div>"
      "</div>"
    )
    return page(title, subtitle, body, footer, title_font=title_font,
                title_size=title_size, title_sw=title_sw)

# ----------------------------------------------------------------------------
# pencil-control pattern rows (for handwriting warm-ups)
# ----------------------------------------------------------------------------
def pattern_row(kind, row_h=64, width=980, ntrace=None):
    """A two-rule row filled with a repeating gray pattern to trace.
    kinds: stand, sleep, slant, slant2, cross, zigzag, wave, cup, bridge, circle,
           loop, spiral"""
    y0, y1 = 6, row_h-6
    h = y1-y0
    out = ["<line x1='0' y1='%g' x2='%d' y2='%g' stroke='%s' stroke-width='2'/>" % (y0, width, y0, RULE_INK),
           "<line x1='0' y1='%g' x2='%d' y2='%g' stroke='%s' stroke-width='2'/>" % (y1, width, y1, RULE_INK)]
    g = []
    step_map = {"stand":34,"sleep":72,"slant":38,"slant2":38,"cross":56,"zigzag":None,
                "wave":None,"cup":60,"bridge":60,"circle":58,"loop":54,"spiral":86}
    if kind == "stand":
        n = int(width//34)
        for i in range(n): g.append("<line x1='%g' y1='%g' x2='%g' y2='%g'/>" % (20+i*34, y0+6, 20+i*34, y1-6))
    elif kind == "sleep":
        n = int(width//72)
        for i in range(n): g.append("<line x1='%g' y1='%g' x2='%g' y2='%g'/>" % (14+i*72, row_h/2, 14+i*72+46, row_h/2))
    elif kind == "slant":
        n = int(width//38)
        for i in range(n): g.append("<line x1='%g' y1='%g' x2='%g' y2='%g'/>" % (34+i*38, y0+6, 14+i*38, y1-6))
    elif kind == "slant2":
        n = int(width//38)
        for i in range(n): g.append("<line x1='%g' y1='%g' x2='%g' y2='%g'/>" % (14+i*38, y0+6, 34+i*38, y1-6))
    elif kind == "cross":
        n = int(width//56)
        for i in range(n):
            x = 20+i*56
            g.append("<line x1='%g' y1='%g' x2='%g' y2='%g'/>" % (x, y0+8, x+22, y1-8))
            g.append("<line x1='%g' y1='%g' x2='%g' y2='%g'/>" % (x+22, y0+8, x, y1-8))
    elif kind == "zigzag":
        pts, x, up = [], 8, True
        while x < width-8:
            pts.append("%g,%g" % (x, y1-8 if up else y0+8)); up = not up; x += 30
        g.append("<polyline points='%s' fill='none'/>" % " ".join(pts))
    elif kind == "wave":
        d, x = "M8,%g " % (row_h/2), 8
        while x < width-40:
            d += "q15,-%g 30,0 q15,%g 30,0 " % (h*0.42, h*0.42); x += 60
        g.append("<path d='%s' fill='none'/>" % d)
    elif kind == "cup":
        n = int((width-16)//60)
        d = "M14,%g " % (y0+10)
        for i in range(n): d += "a23,%g 0 0 0 46,0 m14,0 " % (h*0.62)
        g.append("<path d='%s' fill='none'/>" % d)
    elif kind == "bridge":
        n = int((width-16)//60)
        d = "M14,%g " % (y1-10)
        for i in range(n): d += "a23,%g 0 0 1 46,0 m14,0 " % (h*0.62)
        g.append("<path d='%s' fill='none'/>" % d)
    elif kind == "circle":
        n = int(width//58)
        for i in range(n):
            g.append("<circle cx='%g' cy='%g' r='%g' fill='none'/>" % (30+i*58, row_h/2, h/2-8))
    elif kind == "loop":
        # lying-eight (infinity) chains — great pre-cursive flow practice
        n = int((width-20)//64)
        ry = h*0.34
        for i in range(n):
            x = 22+i*64
            g.append("<path d='M%g,%g c0,-%g 24,-%g 24,0 c0,%g 24,%g 24,0 "
                     "c0,-%g -24,-%g -24,0 c0,%g -24,%g -24,0 Z' fill='none'/>"
                     % (x, row_h/2, ry, ry, ry, ry, ry, ry, ry, ry))
    elif kind == "spiral":
        n = int(width//86)
        for i in range(n):
            cx, cy = 40+i*86, row_h/2
            d = "M%g,%g " % (cx+h*0.38, cy)
            for k, rr in enumerate((0.38, 0.27, 0.16)):
                r2 = rr*h; nr = (0.27, 0.16, 0.07)[k]*h
                d += "a%g,%g 0 1 1 -%g,0 a%g,%g 0 1 1 %g,0 " % (r2, r2, 2*r2, nr, nr, r2+nr)
            g.append("<path d='%s' fill='none'/>" % d)
    if ntrace is not None and ntrace < len(g):
        g = g[:ntrace]
    return ("<svg viewBox='0 0 %d %g' width='100%%' style='margin:4px 0'>%s"
            "<g stroke='%s' stroke-width='3.4' stroke-linecap='round' fill='none'>%s</g></svg>"
            % (width, row_h, "".join(out), TRACE_FILL, "".join(g)))

def code_boxes(word, keymap, sq=None):
    """word: answer; keymap: char->clue shown under each box.  ' ' becomes a gap."""
    out = []
    for ch in word:
        if ch == " ":
            out.append("<span class='sp'></span>")
        else:
            out.append("<div class='c'><div class='sq'></div><div class='k'>%s</div></div>"
                       % esc(keymap[ch]))
    return "<div class='codebox'>%s</div>" % "".join(out)
