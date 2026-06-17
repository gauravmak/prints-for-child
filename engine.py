# -*- coding: utf-8 -*-
"""
Activity-book engine: turns a theme dict into printable, B&W-friendly Letter HTML.
Pure black line-art on white -> ideal for a home black & white printer.
Render with headless Chrome (see render.sh).
"""
import random, string, html
from collections import deque

INK = "#111111"
GRAY = "#9aa0a6"           # solution / answer overlays
FONT = "'Nimbus Sans','Liberation Sans','DejaVu Sans',sans-serif"

def esc(s):
    return html.escape(str(s))

import math
def star_path(cx, cy, R, inner=None, n=5, rot=-90):
    """SVG path 'd' for an n-point star centred at (cx,cy)."""
    if inner is None: inner = R*0.42
    pts = []
    for i in range(n*2):
        ang = math.radians(rot + i*180.0/n)
        rr = R if i % 2 == 0 else inner
        pts.append((cx + rr*math.cos(ang), cy + rr*math.sin(ang)))
    d = "M%.2f,%.2f " % pts[0] + " ".join("L%.2f,%.2f" % p for p in pts[1:]) + " Z"
    return d

def rays(cx, cy, r0, r1, n=12, sw=1.8):
    """A burst of straight rays (returns a stroked <g>)."""
    out = []
    for i in range(n):
        a = math.radians(i*360.0/n)
        out.append("<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f'/>"
                   % (cx+r0*math.cos(a), cy+r0*math.sin(a), cx+r1*math.cos(a), cy+r1*math.sin(a)))
    return "<g stroke-width='%g'>%s</g>" % (sw, "".join(out))

def ribbon(cx, cy, w, text, h=28, fs=15):
    """A simple pointed-end banner with centred text, for cover badges."""
    x0, x1, y0, y1, n = cx-w/2, cx+w/2, cy-h/2, cy+h/2, 11
    band = ("<path d='M%g,%g H%g L%g,%g L%g,%g H%g L%g,%g Z' fill='#fff' stroke='#111' "
            "stroke-width='2.4' stroke-linejoin='round'/>"
            % (x0,y0, x1, x1+n,cy, x1,y1, x0, x0-n,cy))
    txt = ("<text x='%g' y='%g' text-anchor='middle' font-family=%r font-size='%g' "
           "font-weight='800' letter-spacing='2' fill='#111' stroke='none'>%s</text>"
           % (cx, cy+fs*0.35, FONT, fs, esc(text)))
    return band + txt

# ----------------------------------------------------------------------------
# document scaffold
# ----------------------------------------------------------------------------
CSS = """
@page { size: Letter; margin: 0; }
* { box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
html, body { margin:0; padding:0; background:#fff; }
body { font-family: __FONT__; color:#111; }
.page { position:relative; width:8.5in; height:11in; overflow:hidden; background:#fff;
        page-break-after:always; }
.page:last-child { page-break-after:auto; }
.frame  { position:absolute; inset:0.26in; border:3px solid #111; border-radius:22px; }
.frame2 { position:absolute; inset:0.34in; border:1.4px solid #111; border-radius:16px; }
.content{ position:absolute; inset:0.58in; display:flex; flex-direction:column; }
.hd { text-align:center; flex:0 0 auto; }
.hd .sub { font-size:13.5pt; font-weight:700; letter-spacing:.14em; text-transform:uppercase;
           margin-top:2px; color:#111; }
.body { flex:1 1 auto; display:flex; flex-direction:column; justify-content:flex-start;
        min-height:0; margin-top:8px; }
.ft { flex:0 0 auto; text-align:center; font-size:10pt; letter-spacing:.04em; color:#111;
      padding-top:6px; }
.ft b { letter-spacing:.12em; }
svg { display:block; }
.fill { width:100%; height:100%; }
.instr { font-size:13.5pt; font-weight:600; text-align:center; margin:0 0 8px; }
.instr small { display:block; font-weight:600; font-size:11pt; color:#333; margin-top:2px; }
ol.math { list-style:none; padding:0; margin:0; display:grid; grid-template-columns:1fr 1fr;
          gap:14px 30px; }
ol.math li { font-size:16pt; font-weight:600; display:flex; align-items:center; gap:10px; }
ol.math li .n { font-weight:800; }
ol.math .ansbox { margin-left:auto; width:54px; height:40px; border:2.2px solid #111;
                  border-radius:8px; }
.wordbank { display:flex; flex-wrap:wrap; gap:8px 18px; justify-content:center;
            font-size:14pt; font-weight:700; letter-spacing:.06em; margin-top:10px; }
.wordbank span { white-space:nowrap; }
.wordbank span::before { content:"\\2610  "; }
.legend { display:flex; flex-wrap:wrap; gap:8px 16px; justify-content:center; margin-top:12px;
          font-size:12.5pt; font-weight:700; }
.legend .sw { display:inline-flex; align-items:center; gap:7px; }
.legend .box { width:22px; height:22px; border:2px solid #111; border-radius:5px;
               display:inline-flex; align-items:center; justify-content:center;
               font-size:12pt; font-weight:800; }
.facts { border:2.4px dashed #111; border-radius:14px; padding:12px 16px; margin-top:10px; }
.facts h3 { margin:0 0 6px; font-size:13pt; letter-spacing:.06em; text-transform:uppercase; }
.facts ul { margin:0; padding-left:20px; font-size:12.5pt; line-height:1.5; }
.draw { flex:1 1 auto; border:2.6px solid #111; border-radius:16px; min-height:0; }
.prompt { font-size:13pt; line-height:1.5; margin:0 0 8px; }
.prompt b { font-weight:800; }
.namelines .line { display:flex; align-items:flex-end; gap:10px; font-size:15pt; font-weight:700;
                   margin-top:14px; }
.namelines .rule { flex:1; border-bottom:2.4px solid #111; height:1px; }
.center { display:flex; align-items:center; justify-content:center; }
.cap { font-size:11.5pt; font-weight:700; letter-spacing:.05em; }
.two { display:grid; grid-template-columns:1fr 1fr; gap:10px; }
.akbox { border:2px solid #111; border-radius:12px; padding:7px 10px; }
.akbox h4 { margin:0 0 5px; font-size:11pt; letter-spacing:.05em; text-transform:uppercase;
            text-align:center; }
.ak-list { font-size:11.5pt; columns:3; margin:0; padding-left:18px; line-height:1.55;
           font-weight:600; }
"""

def document(pages):
    css = CSS.replace("__FONT__", FONT)
    return ("<!doctype html><html><head><meta charset='utf-8'><style>" + css +
            "</style></head><body>" + "".join(pages) + "</body></html>")

# ----------------------------------------------------------------------------
# bubble (coloring) title
# ----------------------------------------------------------------------------
def bubble_title(text, w=760, h=92, size=58, sw=8):
    t = esc(text)
    # paint-order:stroke draws the thick outline behind a white fill => bubble letters
    return (
      "<svg viewBox='0 0 %d %d' width='100%%' height='%dpt' preserveAspectRatio='xMidYMid meet'>"
      "<text x='%d' y='%d' text-anchor='middle' "
      "font-family=%r font-size='%d' font-weight='800' "
      "fill='#fff' stroke='#111' stroke-width='%d' stroke-linejoin='round' "
      "style='paint-order:stroke fill' "
      "textLength='%d' lengthAdjust='spacingAndGlyphs'>%s</text></svg>"
      % (w, h, int(h*0.78), w//2, int(h*0.74), FONT, size, sw, int(w*0.94), t)
    )

def page(title, subtitle, body_html, footer, corner=""):
    corners = ""
    if corner:
        for x,y,r in (("4.5%","5%",0),("95.5%","5%",90),("4.5%","95%",270),("95.5%","95%",180)):
            corners += ("<div style='position:absolute;left:%s;top:%s;width:34px;height:34px;"
                        "transform:translate(-50%%,-50%%) rotate(%ddeg)'>%s</div>"
                        % (x,y,r,corner))
    return (
      "<div class='page'><div class='frame'></div><div class='frame2'></div>" + corners +
      "<div class='content'>"
      "<div class='hd'>" + bubble_title(title) +
      ("<div class='sub'>"+esc(subtitle)+"</div>" if subtitle else "") + "</div>"
      "<div class='body'>" + body_html + "</div>"
      "<div class='ft'>" + footer + "</div>"
      "</div></div>"
    )

# ----------------------------------------------------------------------------
# MAZE
# ----------------------------------------------------------------------------
def gen_maze(cols, rows, seed):
    rnd = random.Random(seed)
    visited = [[False]*cols for _ in range(rows)]
    links = set()
    stack = [(0,0)]; visited[0][0] = True
    while stack:
        c,r = stack[-1]
        nb = [(c+dc,r+dr) for dc,dr in ((1,0),(-1,0),(0,1),(0,-1))
              if 0<=c+dc<cols and 0<=r+dr<rows and not visited[r+dr][c+dc]]
        if nb:
            nc,nr = rnd.choice(nb)
            visited[nr][nc] = True
            links.add(frozenset({(c,r),(nc,nr)}))
            stack.append((nc,nr))
        else:
            stack.pop()
    adj = {}
    for l in links:
        a,b = tuple(l)
        adj.setdefault(a,[]).append(b); adj.setdefault(b,[]).append(a)
    start,end = (0,0),(cols-1,rows-1)
    prev = {start:None}; q = deque([start])
    while q:
        u = q.popleft()
        if u == end: break
        for v in adj.get(u,[]):
            if v not in prev:
                prev[v]=u; q.append(v)
    path=[]; u=end
    while u is not None:
        path.append(u); u=prev[u]
    path.reverse()
    return links, path

def render_maze(cols, rows, links, path, show=False, start_icon="", end_icon="", mh="7.4in"):
    s = 30; pad = 6
    W = cols*s; H = rows*s
    linked = lambda a,b: frozenset({a,b}) in links
    seg = []
    for r in range(rows):
        for c in range(cols):
            x,y = c*s, r*s
            if r==0: seg.append((x,y,x+s,y))
            if c==0 and (c,r)!=(0,0): seg.append((x,y,x,y+s))
            if c==cols-1:
                if (c,r)!=(cols-1,rows-1): seg.append((x+s,y,x+s,y+s))
            elif not linked((c,r),(c+1,r)): seg.append((x+s,y,x+s,y+s))
            if r==rows-1: seg.append((x,y+s,x+s,y+s))
            elif not linked((c,r),(c,r+1)): seg.append((x,y+s,x+s,y+s))
    walls = "".join("<line x1='%g' y1='%g' x2='%g' y2='%g'/>"%(a,b,cc,d) for a,b,cc,d in seg)
    sol = ""
    if show and path:
        pts = ["%g,%g"%(-s*0.5, s*0.5)]
        pts += ["%g,%g"%(c*s+s/2, r*s+s/2) for c,r in path]
        pts += ["%g,%g"%(W+s*0.5, H-s*0.5)]
        sol = ("<polyline points='%s' fill='none' stroke='%s' stroke-width='9' "
               "stroke-linecap='round' stroke-linejoin='round'/>" % (" ".join(pts), GRAY))
    # entrance / exit arrows + icons
    deco = (
      "<text x='%g' y='%g' font-size='13' font-weight='800' text-anchor='middle' "
      "font-family=%r>START</text>" % (-s*0.5, -8, FONT) +
      "<text x='%g' y='%g' font-size='13' font-weight='800' text-anchor='middle' "
      "font-family=%r>END</text>" % (W+s*0.5, H+18, FONT)
    )
    si = ("<g transform='translate(%g,%g) scale(%g)'>%s</g>"%(-s*0.5-14, s*0.5-14, 28/100.0, start_icon)) if start_icon else ""
    ei = ("<g transform='translate(%g,%g) scale(%g)'>%s</g>"%(W+s*0.5-14, H-s*0.5-14, 28/100.0, end_icon)) if end_icon else ""
    return ("<svg viewBox='%g %g %g %g' width='100%%' style='max-height:%s;margin:0 auto'>"
            "%s<g fill='none' stroke='#111' stroke-width='2.4' stroke-linecap='round'>%s</g>%s%s</svg>"
            % (-s-22, -s-22, W+2*s+44, H+2*s+44, mh, sol+si+ei, walls, deco, ""))

# ----------------------------------------------------------------------------
# WORD SEARCH
# ----------------------------------------------------------------------------
WS_EASY = [(1,0),(0,1),(1,1)]                                  # right, down, diag down-right
WS_HARD = [(1,0),(0,1),(1,1),(-1,0),(0,-1),(-1,-1),(1,-1),(-1,1)]  # + backwards & all diagonals

def _start_range(size, d, L):
    """valid start indices (lo, hi-exclusive) so the whole word stays in bounds."""
    if d > 0: return (0, size-(L-1))
    if d < 0: return (L-1, size)
    return (0, size)

def gen_wordsearch(words, seed, size=None, dirs=None):
    words = [w.upper().replace(" ","") for w in words]
    dirs = dirs or WS_EASY
    longest = max(len(w) for w in words)
    if size is None:
        size = max(longest+1, 11)
    for attempt in range(80):
        rnd = random.Random(seed+attempt)
        grid = [['' for _ in range(size)] for _ in range(size)]
        placements = []; ok_all = True
        for w in sorted(words, key=len, reverse=True):
            placed = False
            for _ in range(800):
                dc,dr = rnd.choice(dirs)
                clo,chi = _start_range(size, dc, len(w))
                rlo,rhi = _start_range(size, dr, len(w))
                if chi<=clo or rhi<=rlo: continue
                c = rnd.randrange(clo, chi)
                r = rnd.randrange(rlo, rhi)
                if all(grid[r+dr*i][c+dc*i] in ('', ch) for i,ch in enumerate(w)):
                    for i,ch in enumerate(w):
                        grid[r+dr*i][c+dc*i] = ch
                    placements.append((w,c,r,dc,dr)); placed=True; break
            if not placed: ok_all=False; break
        if ok_all:
            rf = random.Random(seed*7+attempt)
            for r in range(size):
                for c in range(size):
                    if grid[r][c]=='':
                        grid[r][c] = rf.choice(string.ascii_uppercase)
            return grid, placements, size
        size += 1
    raise RuntimeError("word search placement failed")

def render_wordsearch(grid, placements, show=False, cell=34, mh="6.3in"):
    size = len(grid)
    W = size*cell
    overlay = ""
    if show:
        caps = []
        for w,c,r,dc,dr in placements:
            x1,y1 = c*cell+cell/2, r*cell+cell/2
            x2,y2 = (c+dc*(len(w)-1))*cell+cell/2, (r+dr*(len(w)-1))*cell+cell/2
            caps.append("<line x1='%g' y1='%g' x2='%g' y2='%g'/>"%(x1,y1,x2,y2))
        overlay = ("<g stroke='%s' stroke-width='%g' stroke-linecap='round' fill='none' "
                   "opacity='0.65'>%s</g>" % (GRAY, cell*0.72, "".join(caps)))
    letters = []
    for r in range(size):
        for c in range(size):
            letters.append("<text x='%g' y='%g' text-anchor='middle' font-family=%r "
                           "font-size='%g' font-weight='600'>%s</text>"
                           % (c*cell+cell/2, r*cell+cell*0.70, FONT, cell*0.56, grid[r][c]))
    box = "<rect x='0' y='0' width='%g' height='%g' fill='none' stroke='#111' stroke-width='2.6' rx='10'/>"%(W,W)
    return ("<svg viewBox='-4 -4 %g %g' width='100%%' style='max-height:%s;margin:0 auto'>"
            "%s%s%s</svg>" % (W+8, W+8, mh, overlay, "".join(letters), box))

# ----------------------------------------------------------------------------
# COLOR BY NUMBER (pixel reveal). grid: list of equal-length strings.
# '.' = leave white.  other chars map via legend {char: (number, colorname)}
# ----------------------------------------------------------------------------
GRAYRAMP = ["#ffffff","#dadada","#9a9a9a","#5c5c5c","#303030","#c0c0c0","#7a7a7a","#1a1a1a"]

def render_cbn(grid, legend, show=False, cell=26, mh="6.2in"):
    rows = len(grid); cols = max(len(r) for r in grid)
    W,H = cols*cell, rows*cell
    cells = []
    for r,row in enumerate(grid):
        for c,ch in enumerate(row):
            if ch=='.' or ch==' ': continue
            num = legend[ch][0]
            x,y = c*cell, r*cell
            if show:
                fillc = GRAYRAMP[min(num, len(GRAYRAMP)-1)]
                cells.append("<rect x='%g' y='%g' width='%g' height='%g' fill='%s' "
                             "stroke='#111' stroke-width='0.6'/>"%(x,y,cell,cell,fillc))
            else:
                cells.append("<rect x='%g' y='%g' width='%g' height='%g' fill='none' "
                             "stroke='#111' stroke-width='1'/>"%(x,y,cell,cell))
                cells.append("<text x='%g' y='%g' text-anchor='middle' font-family=%r "
                             "font-size='%g' font-weight='700' fill='#444'>%d</text>"
                             %(x+cell/2, y+cell*0.68, FONT, cell*0.5, num))
    return ("<svg viewBox='-2 -2 %g %g' width='100%%' style='max-height:%s;margin:0 auto'>"
            "%s</svg>" % (W+4, H+4, mh, "".join(cells)))

def legend_html(legend):
    items = sorted(set(legend.values()))
    out = []
    for num,name in items:
        out.append("<span class='sw'><span class='box'>%d</span> %s</span>"%(num,esc(name)))
    return "<div class='legend'>"+"".join(out)+"</div>"

# ----------------------------------------------------------------------------
# DOT TO DOT.  dots: list of (x,y) in a 0..100 box, in connect order.
# ----------------------------------------------------------------------------
def render_dots(dots, closed=True, show=False, vb=100, mh="6.4in"):
    n = len(dots)
    parts = []
    if show:
        pts = " ".join("%g,%g"%(x,y) for x,y in dots)
        if closed and n>2:
            pts += " %g,%g"%(dots[0][0],dots[0][1])
        parts.append("<polyline points='%s' fill='none' stroke='#111' stroke-width='1.4' "
                     "stroke-linejoin='round' stroke-linecap='round'/>"%pts)
    for i,(x,y) in enumerate(dots, start=1):
        r = 1.7 if i!=1 else 2.4
        parts.append("<circle cx='%g' cy='%g' r='%g' fill='%s' stroke='#111' stroke-width='0.6'/>"
                     %(x,y,r, "#111" if i==1 else "#fff"))
        # label offset to upper-right
        parts.append("<text x='%g' y='%g' font-family=%r font-size='3.6' font-weight='700' "
                     "fill='#111'>%d</text>"%(x+2.2, y-1.8, FONT, i))
    return ("<svg viewBox='-6 -6 %g %g' width='100%%' style='max-height:%s;margin:0 auto'>"
            "%s</svg>" % (vb+12, vb+12, mh, "".join(parts)))

# ----------------------------------------------------------------------------
# PAGE BUILDERS
# ----------------------------------------------------------------------------
def p_cover(t):
    art = t["cover_svg"]
    body = (
      "<div class='center' style='flex:1;flex-direction:column'>"
      "<svg viewBox='0 0 200 200' width='62%' style='max-height:4.7in'>"+art+"</svg>"
      "<div style='font-size:14pt;font-weight:700;letter-spacing:.1em;margin-top:6px'>"
      "FUN &amp; LEARNING ACTIVITY BOOK</div>"
      "<div style='font-size:12pt;font-weight:700;margin-top:2px'>Coloring · Math · Mazes · Games · Puzzles</div>"
      "</div>"
      "<div class='namelines'>"
      "<div class='line'>This book belongs to: <span class='rule'></span></div>"
      "<div class='line' style='font-weight:600;font-size:13pt'>Ages 5–8 "
      "&nbsp;&nbsp; My age: <span class='rule' style='max-width:90px'></span>"
      "&nbsp;&nbsp; Date: <span class='rule' style='max-width:150px'></span></div>"
      "</div>"
    )
    return page(t["title"], t["subtitle"], body, "Made with love ❤  •  Print me!", t.get("corner_svg",""))

def p_coloring(t):
    body = ("<p class='instr'>Color the picture! "
            "<small>Use your favorite crayons or pencils.</small></p>"
            "<div class='center' style='flex:1'>"
            "<svg viewBox='0 0 200 200' width='92%' style='max-height:7.7in'>"+t["coloring_svg"]+"</svg></div>")
    return page(t["title"], "Coloring Fun", body, "Coloring Page", t.get("corner_svg",""))

def p_math(t):
    items = ""
    for i,(q,a) in enumerate(t["math"], start=1):
        items += ("<li><span class='n'>%d.</span> %s <span class='ansbox'></span></li>"
                  % (i, esc(q)))
    counter = ""
    if t.get("count"):
        cq = t["count"]
        icons = ("<g>"+cq["icon"]+"</g>")*cq["n"]
        row = ("<div style='display:flex;flex-wrap:wrap;gap:6px;justify-content:center;margin:6px 0 4px'>"
               + "".join("<svg viewBox='0 0 100 100' width='42'>"+cq["icon"]+"</svg>" for _ in range(cq["n"]))
               + "</div>")
        counter = ("<div style='border:2.4px dashed #111;border-radius:14px;padding:8px 12px;margin-bottom:12px'>"
                   "<div style='font-size:13.5pt;font-weight:700;text-align:center'>%s</div>%s"
                   "<div style='text-align:center;font-size:14pt;font-weight:700;margin-top:4px'>"
                   "Count them and write the number: <span style='display:inline-block;width:54px;"
                   "height:34px;border:2.2px solid #111;border-radius:8px;vertical-align:middle'></span></div></div>"
                   % (esc(cq["q"]), row))
    body = ("<p class='instr'>Solve the problems. Write your answer in the box. "
            "<small>Take your time – you can count on your fingers!</small></p>"
            + counter + "<ol class='math'>"+items+"</ol>")
    return page(t["title"], "Math Time", body, "Math Activity", t.get("corner_svg",""))

def p_maze(t, maze):
    cols,rows,links,path = maze
    body = ("<p class='instr'>%s <small>%s</small></p>"
            "<div class='center' style='flex:1'>%s</div>"
            % (esc(t["maze"]["instr"]), esc(t["maze"]["sub"]),
               render_maze(cols,rows,links,path,show=False,
                           start_icon=t.get("icon_start",""), end_icon=t.get("icon_end",""))))
    return page(t["title"], "Maze Challenge", body, "Maze", t.get("corner_svg",""))

def p_wordsearch(t, ws):
    grid,placements,size = ws
    bank = "".join("<span>%s</span>"%esc(w) for w in t["words"])
    backwards = any(dc<0 or dr<0 for (_,_,_,dc,dr) in placements)
    hint = ("Words go across, down, diagonally — and some are hidden BACKWARDS!"
            if backwards else "Look across → and down ↓ (and some go diagonally ↘).")
    body = ("<p class='instr'>Find the hidden words! "
            "<small>%s</small></p>"
            "<div class='center'>%s</div>"
            "<div class='wordbank'>%s</div>"
            % (hint, render_wordsearch(grid,placements,show=False), bank))
    return page(t["title"], "Word Search", body, "Word Search", t.get("corner_svg",""))

def p_cbn(t):
    cbn = t["cbn"]
    body = ("<p class='instr'>Color by number to reveal a surprise! "
            "<small>Each number is a color – see the key below.</small></p>"
            "<div class='center' style='flex:1'>%s</div>%s"
            % (render_cbn(cbn["grid"], cbn["legend"], show=False), legend_html(cbn["legend"])))
    return page(t["title"], "Color by Number", body, "Color by Number", t.get("corner_svg",""))

def p_dots(t):
    d = t["dots"]
    body = ("<p class='instr'>Connect the dots from 1 to %d. "
            "<small>What will it be? %s</small></p>"
            "<div class='center' style='flex:1'>%s</div>"
            % (len(d["points"]), esc(d.get("hint","")),
               render_dots(d["points"], d.get("closed",True), show=False)))
    return page(t["title"], "Dot to Dot", body, "Connect the Dots", t.get("corner_svg",""))

def p_design(t):
    d = t["design"]
    bullets = "".join("<li>%s</li>"%esc(b) for b in d["prompts"])
    facts = "".join("<li>%s</li>"%esc(f) for f in t["facts"])
    body = ("<p class='instr'>%s</p>"
            "<ul class='prompt' style='margin:0 0 6px;padding-left:20px'>%s</ul>"
            "<div class='draw'></div>"
            "<div class='facts'><h3>⭐ Did you know?</h3><ul>%s</ul></div>"
            % (esc(d["title"]), bullets, facts))
    return page(t["title"], "Create & Draw", body, "Design Activity", t.get("corner_svg",""))

def p_answers(t, maze, ws):
    cols,rows,links,path = maze
    grid,placements,size = ws
    math_ans = "".join("<li>%s</li>"%esc(a) for q,a in t["math"])
    mini_maze = render_maze(cols,rows,links,path,show=True,mh="2.05in")
    mini_ws   = render_wordsearch(grid,placements,show=True,mh="2.05in")
    mini_dots = render_dots(t["dots"]["points"], t["dots"].get("closed",True), show=True, mh="2.05in")
    mini_cbn  = render_cbn(t["cbn"]["grid"], t["cbn"]["legend"], show=True, mh="2.05in")
    body = (
      "<p class='instr' style='margin-bottom:6px'>For grown-ups – no peeking! \U0001f60a</p>"
      "<div class='two'>"
      "<div class='akbox'><h4>Maze Solution</h4><div class='center'>%s</div></div>"
      "<div class='akbox'><h4>Word Search</h4><div class='center'>%s</div></div>"
      "<div class='akbox'><h4>Dot to Dot: %s</h4><div class='center'>%s</div></div>"
      "<div class='akbox'><h4>Color by Number</h4><div class='center'>%s</div></div>"
      "</div>"
      "<div class='akbox' style='margin-top:10px'><h4>Math Answers</h4>"
      "<ol class='ak-list'>%s</ol></div>"
      % (mini_maze, mini_ws, esc(t["dots"].get("reveal","")), mini_dots, mini_cbn, math_ans)
    )
    return page(t["title"], "Answer Key", body, "Answers", t.get("corner_svg",""))

# ----------------------------------------------------------------------------
ORDER = [p_cover, p_coloring, p_math, p_maze, p_wordsearch, p_cbn, p_dots, p_design, p_answers]

def build_booklet(t, answers=False):
    maze = (t["maze"]["cols"], t["maze"]["rows"]) + gen_maze(t["maze"]["cols"], t["maze"]["rows"], t["seed"])
    ws = gen_wordsearch(t["words"], t["seed"], dirs=t.get("ws_dirs"))
    pages = [
        p_cover(t), p_coloring(t), p_math(t), p_maze(t,maze), p_wordsearch(t,ws),
        p_cbn(t), p_dots(t), p_design(t),
    ]
    # Answer key is intentionally excluded from the printed books (p_answers stays
    # available for a separate grown-up sheet if ever needed). Pass answers=True to include it.
    if answers:
        pages.append(p_answers(t, maze, ws))
    return document(pages)
