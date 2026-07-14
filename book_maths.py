# -*- coding: utf-8 -*-
"""Maths Mania — subject workbook (numbers, +, −, patterns, shapes, time, money)."""
from engine import star_path, rays, ribbon
from wb_engine import (document, page, p_cover, sec, instr, vsums, clock, coin, note,
                       match_cols, blankline, FONT)

T = "MATHS MANIA"
S = "Maths Practice Workbook"
FOOT = "Maths Mania  •  Page %d"

EMBLEM = ("""
<g fill='none' stroke='#111' stroke-width='2.6' stroke-linejoin='round' stroke-linecap='round'>
  <circle cx='100' cy='100' r='86'/><circle cx='100' cy='100' r='77'/>
  %s
  <g font-family=%r font-weight='800' fill='#111' stroke='none' text-anchor='middle'>
    <text x='68' y='84' font-size='34'>+</text>
    <text x='132' y='84' font-size='34'>−</text>
    <text x='68' y='128' font-size='30'>×</text>
    <text x='132' y='128' font-size='30'>÷</text>
    <text x='100' y='112' font-size='40'>123</text>
  </g>
  <rect x='56' y='58' width='88' height='84' rx='12' fill='none'/>
  <path d='%s' fill='#fff'/>
  %s
</g>
""" % (rays(100, 100, 58, 72, 24, 1.6), FONT, star_path(100, 42, 12, 5),
       ribbon(100, 162, 104, "I ❤ MATHS")))


def p2_numbers():
    # 1–100 grid with blanks
    missing = {3, 7, 14, 18, 22, 29, 33, 36, 45, 48, 51, 57, 64, 66, 73, 79, 82, 88, 91, 95}
    rows = []
    for r in range(10):
        tds = []
        for c in range(10):
            n = r*10 + c + 1
            tds.append("<td>%s</td>" % ("" if n in missing else n))
        rows.append("<tr>%s</tr>" % "".join(tds))
    grid = "<table class='numgrid'>%s</table>" % "".join(rows)
    after = (
      "<div style='display:flex;gap:26px;justify-content:center;font-size:14.5pt;"
      "font-weight:700;margin-top:10px'>"
      "<span>39, <span class='bigblank'></span>, 41</span>"
      "<span>59, 60, <span class='bigblank'></span></span>"
      "<span><span class='bigblank'></span>, 70, 71</span>"
      "</div>")
    body = (instr("Fill in the missing numbers from 1 to 100.",
                  "Say each number out loud as you write it!")
            + grid + sec("2", "Before, between, after", "write the missing number") + after)
    return page(T, "Numbers 1–100", body, FOOT % 2)


def p3_addition():
    probs = [(23, "+", 14), (35, "+", 42), (51, "+", 27), (64, "+", 15),
             (27, "+", 15), (38, "+", 26), (46, "+", 37), (19, "+", 19)]
    stories = (
      "<div class='mcq'>1. Riya has 12 marbles. She wins 7 more. "
      "How many marbles now? <span class='bigblank'></span></div>"
      "<div class='mcq'>2. A tree has 15 mangoes. 8 more grow. "
      "How many mangoes in all? <span class='bigblank'></span></div>")
    body = (instr("Add the numbers. Write the answer under the line.",
                  "Start from the ones. Carry over if you need to!")
            + vsums(probs)
            + sec("2", "Story sums", "read, think, then write the answer")
            + stories)
    return page(T, "Addition", body, FOOT % 3)


def p4_subtraction():
    probs = [(47, "−", 23), (68, "−", 35), (96, "−", 44), (75, "−", 31),
             (50, "−", 26), (63, "−", 27), (81, "−", 45), (34, "−", 18)]
    stories = (
      "<div class='mcq'>1. There are 20 birds on a wire. 6 fly away. "
      "How many are left? <span class='bigblank'></span></div>"
      "<div class='mcq'>2. Arjun had 14 stickers. He gave 5 to a friend. "
      "How many does he have now? <span class='bigblank'></span></div>")
    body = (instr("Subtract. Write the answer under the line.",
                  "Start from the ones. Borrow from the tens if you need to!")
            + vsums(probs)
            + sec("2", "Story sums", "read, think, then write the answer")
            + stories)
    return page(T, "Subtraction", body, FOOT % 4)


def p5_bonds():
    bonds = [(7, 3), (6, 4), (2, 8), (5, 5), (9, 1), (10, 0)]
    b_html = "<div style='display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px 22px'>"
    for i, (a, b) in enumerate(bonds):
        if i % 2 == 0:
            b_html += ("<div class='mcq' style='text-align:center'>%d + "
                       "<span class='bigblank'></span> = 10</div>" % a)
        else:
            b_html += ("<div class='mcq' style='text-align:center'>"
                       "<span class='bigblank'></span> + %d = 10</div>" % b)
    b_html += "</div>"

    def family(a, b, c):
        return ("<div style='border:2.2px solid #111;border-radius:14px;padding:8px 12px;"
                "text-align:center'>"
                "<div style='font-size:17pt;font-weight:800;margin-bottom:4px'>"
                "%d &nbsp;·&nbsp; %d &nbsp;·&nbsp; %d</div>"
                "<div class='mcq'>__ + __ = __ &nbsp;&nbsp;&nbsp; __ + __ = __</div>"
                "<div class='mcq'>__ − __ = __ &nbsp;&nbsp;&nbsp; __ − __ = __</div>"
                "</div>" % (a, b, c))
    fams = ("<div style='display:grid;grid-template-columns:1fr 1fr;gap:14px'>"
            + family(3, 4, 7) + family(6, 2, 8) + "</div>")
    doubles = (
      "<div style='display:flex;gap:24px;justify-content:center;font-size:15pt;"
      "font-weight:700;margin-top:8px'>"
      "<span>6 + 6 = <span class='bigblank'></span></span>"
      "<span>8 + 8 = <span class='bigblank'></span></span>"
      "<span>9 + 9 = <span class='bigblank'></span></span>"
      "</div>")
    body = (instr("Friends of 10! Fill in the missing number.",
                  "Two numbers that make 10 are best friends.")
            + b_html
            + sec("2", "Fact families", "use the 3 numbers to write 2 additions and 2 subtractions")
            + fams
            + sec("3", "Doubles", "double it!") + doubles)
    return page(T, "Number Bonds", body, FOOT % 5)


def p6_patterns():
    def strip(nums):
        cells = "".join(
            ("<td>%d</td>" % n) if n is not None else "<td></td>" for n in nums)
        return ("<table class='numgrid' style='margin:6px auto'><tr>%s</tr></table>" % cells)
    shapes = (
      "<div style='display:flex;gap:14px;justify-content:center;align-items:center;"
      "font-size:26pt;margin:6px 0'>"
      "<span>●</span><span>▲</span><span>●</span><span>▲</span><span>●</span>"
      "<span style='width:52px;height:44px;border:2.2px dashed #111;border-radius:9px;"
      "display:inline-block'></span>"
      "<span style='width:52px;height:44px;border:2.2px dashed #111;border-radius:9px;"
      "display:inline-block'></span></div>"
      "<div style='display:flex;gap:14px;justify-content:center;align-items:center;"
      "font-size:26pt;margin:6px 0'>"
      "<span>■</span><span>■</span><span>●</span><span>■</span><span>■</span>"
      "<span style='width:52px;height:44px;border:2.2px dashed #111;border-radius:9px;"
      "display:inline-block'></span>"
      "<span style='width:52px;height:44px;border:2.2px dashed #111;border-radius:9px;"
      "display:inline-block'></span></div>")
    body = (instr("Skip counting! Fill in the missing numbers.")
            + "<div class='minihd'>Count by 2s</div>" + strip([2, 4, None, 8, 10, None, 14, None, 18, 20])
            + "<div class='minihd'>Count by 5s</div>" + strip([5, None, 15, 20, None, 30, 35, None, 45, 50])
            + "<div class='minihd'>Count by 10s</div>" + strip([10, 20, None, 40, None, 60, None, 80, 90, None])
            + sec("2", "What comes next?", "draw the next two shapes in the pattern")
            + shapes)
    return page(T, "Skip Counting & Patterns", body, FOOT % 6)


def p7_compare():
    pairs = [(34, 43), (78, 78), (91, 19), (56, 65), (80, 79), (27, 27)]
    comp = "<div style='display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px 20px'>"
    for a, b in pairs:
        comp += ("<div class='mcq' style='text-align:center;font-size:17pt'>"
                 "%d <span class='bigblank' style='width:46px;height:34px'></span> %d</div>"
                 % (a, b))
    comp += "</div>"
    order = (
      "<div class='mcq'>1. Smallest to biggest: &nbsp; <b>36, 12, 58, 47</b> &nbsp;→&nbsp; "
      "<span class='bigblank'></span> <span class='bigblank'></span> "
      "<span class='bigblank'></span> <span class='bigblank'></span></div>"
      "<div class='mcq'>2. Biggest to smallest: &nbsp; <b>25, 71, 9, 60</b> &nbsp;→&nbsp; "
      "<span class='bigblank'></span> <span class='bigblank'></span> "
      "<span class='bigblank'></span> <span class='bigblank'></span></div>")
    circle = (
      "<div class='mcq'>1. Circle the <b>biggest</b>: "
      "<span class='opt'>48</span><span class='opt'>84</span><span class='opt'>68</span></div>"
      "<div class='mcq'>2. Circle the <b>smallest</b>: "
      "<span class='opt'>30</span><span class='opt'>13</span><span class='opt'>31</span></div>"
      "<div class='mcq'>3. Circle the numbers with <b>7 in the tens place</b>: "
      "<span class='opt'>17</span><span class='opt'>73</span><span class='opt'>77</span>"
      "<span class='opt'>37</span></div>")
    body = (instr("Write < , > or = in the box.",
                  "The crocodile mouth  <  always opens toward the bigger number!")
            + comp
            + sec("2", "Put them in order") + order
            + sec("3", "Circle it!") + circle)
    return page(T, "Compare Numbers", body, FOOT % 7)


def p8_shapes():
    def shp(svg):
        return ("<svg viewBox='0 0 60 60' width='44'>"
                "<g fill='none' stroke='#111' stroke-width='3' stroke-linejoin='round'>"
                + svg + "</g></svg>")
    tri = shp("<path d='M30,8 L54,50 L6,50 Z'/>")
    sq = shp("<rect x='10' y='10' width='40' height='40'/>")
    rect = shp("<rect x='6' y='16' width='48' height='28'/>")
    circ = shp("<circle cx='30' cy='30' r='22'/>")
    star = shp("<path d='%s'/>" % star_path(30, 32, 22))
    pairs = [(tri, "Triangle"), (circ, "Circle"), (sq, "Square"),
             (rect, "Rectangle"), (star, "Star")]
    table = (
      "<table class='numgrid' style='margin:6px auto'>"
      "<tr><td style='width:1.4in'><b>Shape</b></td><td style='width:1.1in'><b>Sides</b></td>"
      "<td style='width:1.1in'><b>Corners</b></td></tr>"
      "<tr><td>Triangle</td><td></td><td></td></tr>"
      "<tr><td>Square</td><td></td><td></td></tr>"
      "<tr><td>Rectangle</td><td></td><td></td></tr>"
      "<tr><td>Circle</td><td></td><td></td></tr>"
      "</table>")
    body = (instr("Match each shape to its name.", "Draw a line from dot to dot.")
            + match_cols(pairs, seed=11)
            + sec("2", "Count sides and corners", "write the number in each box")
            + table)
    return page(T, "Shapes", body, FOOT % 8)


def p9_time():
    reads = [(3, 0), (7, 30), (11, 0), (4, 30)]
    read_html = "<div style='display:flex;gap:22px;justify-content:center'>"
    for h, m in reads:
        read_html += ("<div style='text-align:center'>%s"
                      "<div style='margin-top:5px'><span class='bigblank' "
                      "style='width:92px'></span></div></div>" % clock(h, m, r=54))
    read_html += "</div>"
    draw_html = "<div style='display:flex;gap:30px;justify-content:center'>"
    for label in ("9 o'clock", "2:30"):
        draw_html += ("<div style='text-align:center'>%s"
                      "<div style='font-size:14pt;font-weight:800;margin-top:5px'>%s</div></div>"
                      % (clock(None, 0, r=54, hands=False), label))
    draw_html += "</div>"
    quick = (
      "<div class='mcq'>1. How many days in a week? <span class='bigblank'></span>"
      "&nbsp;&nbsp; 2. How many months in a year? <span class='bigblank'></span></div>"
      "<div class='mcq'>3. School starts in the "
      "<span class='opt'>morning</span><span class='opt'>night</span> — circle one!</div>")
    body = (instr("What time is it? Write the time under each clock.",
                  "The short hand shows hours, the long hand shows minutes.")
            + read_html
            + sec("2", "Draw the hands", "short hand = hour, long hand = minutes")
            + draw_html
            + sec("3", "Time quiz") + quick)
    return page(T, "Telling Time", body, FOOT % 9)


def p10_money():
    def money_row(items):
        return ("<div style='display:flex;gap:10px;align-items:center;justify-content:center;"
                "margin:4px 0'>" + "".join(items)
                + "<span style='font-size:17pt;font-weight:800'>&nbsp;=&nbsp;</span>"
                "<span class='bigblank' style='width:92px'></span></div>")
    rows = (money_row([coin(5), coin(2), coin(1)])                 # 8
            + money_row([note(10), coin(5), coin(5)])              # 20
            + money_row([note(20), note(10), coin(2), coin(2)]))   # 34
    stories = (
      "<div class='mcq'>1. A pencil costs ₹7. You pay with a ₹10 note. "
      "How much change do you get? <span class='bigblank'></span></div>"
      "<div class='mcq'>2. A toffee costs ₹2. How much do 4 toffees cost? "
      "<span class='bigblank'></span></div>")
    more = ("<div class='mcq' style='text-align:center'>Circle the amount that is <b>more</b>: "
            "<span class='opt'>₹48</span> <span class='opt'>₹84</span></div>")
    body = (instr("Count the money. Write the total in the box.",
                  "Add the coins and notes together.")
            + rows
            + sec("2", "Money sums") + stories
            + sec("3", "Which is more?") + more)
    return page(T, "Money", body, FOOT % 10)


def build():
    pages = [
        p_cover(T, S, EMBLEM, tag="MATHS PRACTICE WORKBOOK",
                tag2="Numbers · Add & Subtract · Shapes · Time · Money"),
        p2_numbers(), p3_addition(), p4_subtraction(), p5_bonds(),
        p6_patterns(), p7_compare(), p8_shapes(), p9_time(), p10_money(),
    ]
    return document(pages)
