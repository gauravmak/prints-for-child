# -*- coding: utf-8 -*-
"""Brain Games — logic & fun: sudoku, codes, riddles, drawing on grids, 2-player
games, calendar smarts, and a completion certificate."""
from engine import star_path, rays, ribbon
from wb_engine import (document, page, p_cover, sec, instr, sudoku4, render_sudoku,
                       code_boxes, blankline, ruled_rows, match_cols, FONT)

T = "BRAIN GAMES"
S = "Puzzles & Logic Workbook"
FOOT = "Brain Games  •  Page %d"

EMBLEM = ("""
<g fill='none' stroke='#111' stroke-width='2.6' stroke-linejoin='round' stroke-linecap='round'>
  <circle cx='100' cy='100' r='86'/><circle cx='100' cy='100' r='77'/>
  %s
  <!-- lightbulb -->
  <circle cx='100' cy='92' r='34' fill='#fff'/>
  <path d='M88,120 q-2,10 0,14 h24 q2,-4 0,-14' fill='#fff'/>
  <path d='M90,134 h20 M92,141 h16' stroke-width='2.2'/>
  <path d='M94,146 h12 l-6,7 Z' fill='#111'/>
  <path d='M92,86 q8,-10 16,0 q-8,10 -8,22' stroke-width='2'/>
  <g stroke-width='2'>%s</g>
  <path d='%s' fill='#fff'/>
  %s
</g>
""" % (rays(100, 100, 58, 72, 24, 1.6), rays(100, 92, 40, 48, 8, 2),
       star_path(146, 58, 10, 4.2), ribbon(100, 168, 110, "THINK BIG!")))


def p2_sudoku():
    s1, _ = sudoku4(seed=41, blanks=8)
    s2, _ = sudoku4(seed=77, blanks=9, symbols=("★", "●", "■", "▲"))
    body = (instr("Sudoku! Fill the grid.",
                  "Every row, every column and every small 2×2 box must have all four — "
                  "no repeats!")
            + "<div class='minihd'>Numbers 1 · 2 · 3 · 4</div>" + render_sudoku(s1)
            + "<div class='minihd' style='margin-top:14px'>Shapes ★ ● ■ ▲</div>"
            + render_sudoku(s2)
            + "<div style='text-align:center;font-size:11.5pt;font-weight:700;margin-top:8px'>"
              "Tip: find a row or box that already has three — the missing one is easy!</div>")
    return page(T, "Sudoku 4×4", body, FOOT % 2)


def p3_oddoneout():
    rows = [
        ["apple", "banana", "carrot", "mango"],
        ["dog", "cat", "rose", "cow"],
        ["car", "bus", "train", "chapati"],
        ["red", "blue", "seven", "green"],
        ["pen", "pencil", "spoon", "eraser"],
        ["sun", "moon", "star", "fish"],
    ]
    html = ""
    for i, r in enumerate(rows):
        html += ("<div class='mcq' style='text-align:center'>%d. &nbsp;" % (i+1)
                 + "".join("<span class='opt'>%s</span>" % w for w in r) + "</div>")
    why = ("<div class='mcq'>My reason for number 1: %s</div>" % blankline(300))
    body = (instr("Odd one out! Circle the word that does not belong.",
                  "Think: which three go together? Why is one different?")
            + html
            + sec("2", "Tell me why!", "write why you circled it") + why)
    return page(T, "Odd One Out", body, FOOT % 3)


def p4_code():
    # A=1 ... Z=26
    keytable = "<table class='numgrid' style='margin:4px auto'>"
    for half in (0, 13):
        keytable += ("<tr>" + "".join("<td style='width:.5in;height:.32in;font-size:11pt'>%s"
                                      "</td>" % chr(65+i) for i in range(half, half+13)) + "</tr>")
        keytable += ("<tr>" + "".join("<td style='width:.5in;height:.3in;font-size:10.5pt'>%d"
                                      "</td>" % (i+1) for i in range(half, half+13)) + "</tr>")
    keytable += "</table>"
    keymap = {chr(65+i): str(i+1) for i in range(26)}
    secret = code_boxes("YOU ARE A STAR", keymap)
    own = ("<div class='mcq'>Write your name in secret code: %s</div>" % blankline(300))
    body = (instr("Crack the secret code!", "Each number stands for a letter — A=1, B=2 … Z=26.")
            + keytable
            + sec("2", "Decode the secret message", "write one letter in each box")
            + secret
            + sec("3", "Make your own code") + own
            + "<div class='mcq'>A secret message for your family: %s</div>" % blankline(300))
    return page(T, "Secret Code", body, FOOT % 4)


def p5_riddles():
    riddles = [
        "I have a long trunk and big ears. I am the biggest animal on land.",
        "I open when it rains and keep you dry.",
        "I shine at night and slowly change my shape.",
        "I have two hands but I cannot clap. I tell you the time.",
        "I appear after the rain with seven beautiful colours.",
    ]
    html = ""
    for i, r in enumerate(riddles):
        html += ("<div class='mcq'>%d. %s<br>I am %s</div>"
                 % (i+1, r, blankline(200)))
    bank = ("<div class='wordbox'><span>clock</span><span>rainbow</span><span>moon</span>"
            "<span>elephant</span><span>umbrella</span></div>")
    body = (instr("Who am I? Read each riddle and write the answer.",
                  "All the answers are hiding in the word bank.")
            + bank + html
            + sec("2", "Your turn!", "make up a riddle and test your family")
            + ruled_rows(2, ["", ""], row_h=52, gap=10))
    return page(T, "Riddle Time", body, FOOT % 5)


def _dotgrid(n=6, cell=34, art=""):
    dots = "".join("<circle cx='%g' cy='%g' r='2.2' fill='#111'/>" % (c*cell, r*cell)
                   for r in range(n) for c in range(n))
    W = (n-1)*cell
    return ("<svg viewBox='-8 -8 %g %g' width='46%%'>%s%s</svg>"
            % (W+16, W+16, art, dots))


def p6_copygrid():
    cell = 34
    # a little house drawn on grid points
    def pl(pts, closed=False):
        return ("<pol%s points='%s' fill='none' stroke='#111' stroke-width='2.6' "
                "stroke-linejoin='round'/>"
                % ("ygon" if closed else "yline",
                   " ".join("%g,%g" % (c*cell, r*cell) for c, r in pts)))
    art = (pl([(0, 5), (0, 2), (2.5, 0), (5, 2), (5, 5)], closed=True)
           + pl([(1, 5), (1, 3.5), (2, 3.5), (2, 5)])
           + pl([(3, 3), (3, 2), (4, 2), (4, 3), (3, 3)])
           + pl([(0, 2), (5, 2)]))
    body = (instr("Copy the picture, dot by dot!",
                  "Look where each line starts and ends. Draw the same on the empty grid.")
            + "<div style='display:flex;justify-content:space-around;align-items:center'>"
            + _dotgrid(6, cell, art) + _dotgrid(6, cell) + "</div>"
            + sec("2", "Design your own", "draw something on the left grid, "
                  "then let a friend copy it on the right")
            + "<div style='display:flex;justify-content:space-around;align-items:center'>"
            + _dotgrid(6, cell) + _dotgrid(6, cell) + "</div>")
    return page(T, "Copy the Grid", body, FOOT % 6)


def p7_games():
    ttt = ("<svg viewBox='0 0 100 100' width='1.35in'>"
           "<g stroke='#111' stroke-width='3' stroke-linecap='round'>"
           "<line x1='36' y1='6' x2='36' y2='94'/><line x1='64' y1='6' x2='64' y2='94'/>"
           "<line x1='6' y1='36' x2='94' y2='36'/><line x1='6' y1='64' x2='94' y2='64'/>"
           "</g></svg>")
    boards = ("<div style='display:flex;flex-wrap:wrap;gap:18px;justify-content:center'>"
              + ttt*6 + "</div>")
    dnb_dots = "".join("<circle cx='%g' cy='%g' r='2.4' fill='#111'/>" % (c*30, r*30)
                       for r in range(6) for c in range(9))
    dnb = ("<div class='center'><svg viewBox='-10 -10 %g %g' width='58%%'>%s</svg></div>"
           % (8*30+20, 5*30+20, dnb_dots))
    body = (instr("Games for two! Grab a friend or a grown-up.",
                  "Tic-tac-toe: take turns drawing X and O — three in a row wins.")
            + boards
            + sec("2", "Dots and boxes",
                  "take turns joining two dots side-by-side; finish a box, write your "
                  "initial in it and go again — most boxes wins!")
            + dnb)
    return page(T, "Two-Player Games", body, FOOT % 7)


def p8_calendar():
    days = ("<div class='mcq'>Sunday → %s → Tuesday → %s → Thursday → %s → Saturday</div>"
            % (blankline(150), blankline(150), blankline(150)))
    months = ("<div class='mcq'>January, %s , March, April, %s , June,<br>"
              "July, August, %s , October, November, %s</div>"
              % (blankline(150), blankline(150), blankline(150), blankline(150)))
    quiz = (
      "<div class='mcq'>1. What day comes after Friday? %s</div>"
      "<div class='mcq'>2. Which month is your birthday in? %s</div>"
      "<div class='mcq'>3. How many days are in a week? %s "
      "&nbsp; 4. Months in a year? %s</div>"
      % (blankline(160), blankline(160), blankline(70), blankline(70)))
    today = ("<div class='mcq'>Today is %s , the %s of %s .</div>"
             % (blankline(150), blankline(70), blankline(150)))
    body = (instr("Calendar smarts! Fill in the missing days and months.")
            + sec("1", "Days of the week") + days
            + sec("2", "Months of the year") + months
            + sec("3", "Quick quiz") + quiz
            + sec("4", "What about today?") + today)
    return page(T, "Days & Months", body, FOOT % 8)


def p9_tally():
    import random as _r
    rnd = _r.Random(99)
    shapes = []
    def heart(x, y, s=1.0):
        return ("<path transform='translate(%g,%g) scale(%g)' d='M0,4 C-6,-4 -14,2 0,12 "
                "C14,2 6,-4 0,4 Z' fill='none' stroke='#111' stroke-width='2'/>" % (x, y, s))
    def tri(x, y, s=1.0):
        return ("<path transform='translate(%g,%g) scale(%g)' d='M0,-7 L7,6 L-7,6 Z' "
                "fill='none' stroke='#111' stroke-width='2'/>" % (x, y, s))
    def star(x, y):
        return ("<path transform='translate(%g,%g)' d='%s' fill='none' stroke='#111' "
                "stroke-width='2'/>" % (x, y, star_path(0, 0, 8, 3.4)))
    def circ(x, y):
        return "<circle cx='%g' cy='%g' r='7' fill='none' stroke='#111' stroke-width='2'/>" % (x, y)
    makers = [heart]*5 + [tri]*7 + [star]*4 + [circ]*6      # 5 hearts, 7 triangles, 4 stars, 6 circles
    rnd.shuffle(makers)
    cols, i = 8, 0
    for mk in makers:
        r, c = divmod(i, cols)
        x = 34 + c*62 + rnd.randint(-10, 10)
        y = 26 + r*52 + rnd.randint(-8, 8)
        shapes.append(mk(x, y))
        i += 1
    scene = ("<div class='center'><svg viewBox='0 0 520 %g' width='84%%' "
             "style='border:2.4px solid #111;border-radius:14px'>%s</svg></div>"
             % (26 + ((len(makers)-1)//cols)*52 + 40, "".join(shapes)))
    table = (
      "<table class='numgrid' style='margin:8px auto'>"
      "<tr><td style='width:1.5in;height:.42in'><b>Shape</b></td>"
      "<td style='width:2.6in'><b>Tally marks</b></td><td style='width:1.2in'><b>Number</b></td></tr>"
      + "".join("<tr><td style='height:.48in'>%s</td><td></td><td></td></tr>" % nm
                for nm in ("Hearts", "Triangles", "Stars", "Circles"))
      + "</table>")
    q = ("<div class='mcq'>Which shape appears the <b>most</b>? %s</div>" % blankline(160))
    body = (instr("Count and tally! How many of each shape can you find?",
                  "Make a tally mark for each one you spot: ǀǀǀǀ = 4, cross the fifth one.")
            + scene + table + q)
    return page(T, "Count & Tally", body, FOOT % 9)


def p10_certificate():
    body = (
      "<div class='center' style='flex:1;flex-direction:column;text-align:center'>"
      "<svg viewBox='0 0 200 60' width='40%'>"
      "<path d='" + star_path(100, 30, 26, 11) + "' fill='#fff' stroke='#111' stroke-width='3'/>"
      "<path d='" + star_path(52, 34, 14, 6) + "' fill='#fff' stroke='#111' stroke-width='2'/>"
      "<path d='" + star_path(148, 34, 14, 6) + "' fill='#fff' stroke='#111' stroke-width='2'/>"
      "</svg>"
      "<div style='font-size:22pt;font-weight:800;letter-spacing:.12em;margin-top:10px'>"
      "CERTIFICATE</div>"
      "<div style='font-size:13pt;font-weight:700;letter-spacing:.2em'>OF AWESOME LEARNING</div>"
      "<div style='font-size:13pt;font-weight:600;margin-top:26px'>This certificate is "
      "proudly given to</div>"
      "<div style='border-bottom:2.6px solid #111;width:70%;height:44px;margin:6px auto'></div>"
      "<div style='font-size:12.5pt;font-weight:600;margin-top:18px;line-height:1.7'>"
      "for finishing the workbook with a big smile,<br>"
      "a strong pencil and a super brain!</div>"
      "<div style='display:flex;justify-content:space-around;width:88%;margin-top:44px'>"
      "<div style='flex:1;margin:0 18px'><div style='border-bottom:2.2px solid #111;"
      "height:34px'></div><div class='cap' style='margin-top:4px'>DATE</div></div>"
      "<div style='flex:1;margin:0 18px'><div style='border-bottom:2.2px solid #111;"
      "height:34px'></div><div class='cap' style='margin-top:4px'>GROWN-UP'S SIGNATURE</div></div>"
      "</div></div>")
    return page(T, "Well Done!", body, FOOT % 10)


def build():
    pages = [
        p_cover(T, S, EMBLEM, tag="PUZZLES & LOGIC WORKBOOK",
                tag2="Sudoku · Codes · Riddles · Games · Tally"),
        p2_sudoku(), p3_oddoneout(), p4_code(), p5_riddles(),
        p6_copygrid(), p7_games(), p8_calendar(), p9_tally(), p10_certificate(),
    ]
    return document(pages)
