# -*- coding: utf-8 -*-
"""Writing Gym — handwriting practice for a child building writing speed & stamina.
Warm-up patterns -> letters -> words -> sentences -> fun speed games."""
from engine import star_path, rays, ribbon
from wb_engine import (document, page, p_cover, sec, instr, ruled_rows, pattern_row,
                       trace_boxes, draw_box, FONT)

T = "WRITING GYM"
S = "Handwriting Practice Workbook"
FOOT = "Writing Gym  •  Page %d"

EMBLEM = ("""
<g fill='none' stroke='#111' stroke-width='2.6' stroke-linejoin='round' stroke-linecap='round'>
  <circle cx='100' cy='100' r='86'/><circle cx='100' cy='100' r='77'/>
  %s
  <!-- big friendly pencil, diagonal -->
  <g transform='rotate(45 100 100)'>
    <rect x='86' y='40' width='28' height='90' fill='#fff'/>
    <path d='M86,56 H114 M86,120 H114' stroke-width='2'/>
    <path d='M86,130 L100,158 L114,130 Z' fill='#fff'/>
    <path d='M95,141 L100,151 L105,141 Z' fill='#111'/>
    <rect x='86' y='40' width='28' height='12' fill='#fff'/>
  </g>
  <path d='M124,148 q14,10 30,4' stroke-width='2.2'/>
  <path d='%s' fill='#fff'/>
  %s
</g>
""" % (rays(100, 100, 58, 72, 24, 1.6), star_path(146, 60, 11, 4.6),
       ribbon(100, 172, 120, "STRONG HANDS")))

TIPS = ("<div class='facts'><h3>⭐ Super writer tips</h3><ul>"
        "<li>Sit up tall, feet on the floor, paper a little tilted.</li>"
        "<li>Hold the pencil gently — like holding a little bird!</li>"
        "<li>Practice a little every day. Small steps make fast hands.</li>"
        "<li>Slow and neat first — speed comes by itself!</li>"
        "</ul></div>")


def p2_patterns1():
    rows = ""
    for kind, name in [("stand", "Standing lines"), ("sleep", "Sleeping lines"),
                       ("slant", "Slanting lines"), ("cross", "Criss-cross"),
                       ("zigzag", "Zig-zag mountains"), ("wave", "Ocean waves")]:
        rows += ("<div class='cap' style='margin-top:6px'>%s</div>" % name
                 + pattern_row(kind, row_h=58))
    body = (instr("Pencil gym! Trace each gray pattern without lifting your pencil.",
                  "These moves make your hand strong and fast. Go slow and steady.")
            + rows
            + "<div class='cap' style='margin-top:6px'>Invent your own pattern here!</div>"
            + pattern_row("stand", row_h=58, ntrace=0))
    return page(T, "Warm-Up Patterns 1", body, FOOT % 2)


def p3_patterns2():
    rows = ""
    for kind, name in [("cup", "Cups"), ("bridge", "Bridges"),
                       ("circle", "Bubbles"), ("loop", "Lazy eights"),
                       ("spiral", "Snail shells")]:
        rows += ("<div class='cap' style='margin-top:6px'>%s</div>" % name
                 + pattern_row(kind, row_h=58))
    body = (instr("More pencil gym! Curves and circles make letters easy.",
                  "Trace each row, then try one row from memory below.")
            + rows
            + "<div class='cap' style='margin-top:6px'>Your favourite pattern — no tracing!</div>"
            + pattern_row("stand", row_h=58, ntrace=0))
    return page(T, "Warm-Up Patterns 2", body, FOOT % 3)


def p4_capitals():
    rows = ruled_rows(4, texts=["A  B  C  D  E  F  G", "H  I  J  K  L  M  N",
                                "O  P  Q  R  S  T  U", "V  W  X  Y  Z"],
                      row_h=66, gap=14, fs=54)
    body = (instr("Trace the CAPITAL letters.",
                  "Start each letter at the top. Say its name as you write!")
            + rows
            + sec("2", "Write your favourites", "fill this line with capital letters you like")
            + ruled_rows(1, [""], row_h=66)
            + TIPS)
    return page(T, "Capital Letters", body, FOOT % 4)


def p5_smalls():
    rows = ruled_rows(4, texts=["a  b  c  d  e  f  g", "h  i  j  k  l  m  n",
                                "o  p  q  r  s  t  u", "v  w  x  y  z"],
                      row_h=66, gap=14, fs=44)
    body = (instr("Trace the small letters.",
                  "Small letters live between the dashed line and the bottom line.")
            + rows
            + sec("2", "Tails go down!", "g, j, p, q and y have tails under the line — trace them")
            + ruled_rows(1, ["g  j  p  q  y  g  j  p  q  y"], row_h=66, fs=44))
    return page(T, "Small Letters", body, FOOT % 5)


def p6_numbers_tricky():
    body = (instr("Trace the numbers, then the tricky twins!",
                  "b and d, p and q love to confuse us — show them who's boss.")
            + ruled_rows(2, texts=["0  1  2  3  4  5  6  7  8  9",
                                   "10   11   12   13   14   15"],
                         row_h=64, gap=12, fs=50)
            + sec("2", "Tricky twins", "b has its belly AFTER the line, d has it BEFORE")
            + ruled_rows(2, texts=["b  d  b  d  b  d  bed", "p  q  p  q  p  q  queen"],
                         row_h=64, gap=12, fs=44)
            + sec("3", "One more time, big and proud")
            + ruled_rows(1, [""], row_h=64))
    return page(T, "Numbers & Tricky Letters", body, FOOT % 6)


def p7_words():
    words = ["cat   cat   cat", "ball   ball   ball", "jump   jump   jump",
             "play   play   play", "school   school", "friend   friend"]
    body = (instr("Trace each word, then write it again next to it.",
                  "Keep the letters sitting on the bottom line, close together like friends.")
            + ruled_rows(6, texts=words, row_h=60, gap=13, fs=40)
            + sec("2", "Write your own name — fancy!")
            + ruled_rows(1, [""], row_h=60))
    return page(T, "Word Workout", body, FOOT % 7)


def p8_sentences():
    body = (instr("Copy each sentence on the line below it.",
                  "A finger-space between words. Capital at the start, full stop at the end.")
            + ruled_rows(1, ["I can write neatly."], row_h=58, gap=8, fs=38)
            + ruled_rows(1, [""], row_h=58, gap=14)
            + ruled_rows(1, ["My hands are strong."], row_h=58, gap=8, fs=38)
            + ruled_rows(1, [""], row_h=58, gap=14)
            + ruled_rows(1, ["The quick brown fox jumps"], row_h=58, gap=8, fs=38)
            + ruled_rows(1, ["over the lazy dog."], row_h=58, gap=8, fs=38)
            + ruled_rows(2, ["", ""], row_h=58, gap=14)
            + "<div style='text-align:center;font-size:11.5pt;font-weight:700;margin-top:4px'>"
              "Fun fact: that fox sentence uses EVERY letter of the alphabet!</div>")
    return page(T, "Sentence Builder", body, FOOT % 8)


def p9_race():
    def stars():
        return ("<span style='font-size:16pt;letter-spacing:6px'>☆ ☆ ☆</span>")
    ch = (
      "<div class='tickline'><span class='cb'></span><span><b>Race 1:</b> Write your name "
      "3 times — neat AND quick! &nbsp;" + stars() + "</span></div>"
      + ruled_rows(1, [""], row_h=56, gap=10)
      + "<div class='tickline'><span class='cb'></span><span><b>Race 2:</b> Write "
        "<b>a b c d e f g</b> before a grown-up counts to 20. &nbsp;" + stars() + "</span></div>"
      + ruled_rows(1, [""], row_h=56, gap=10)
      + "<div class='tickline'><span class='cb'></span><span><b>Race 3:</b> Copy: "
        "<b>I am fast!</b> three times. &nbsp;" + stars() + "</span></div>"
      + ruled_rows(2, ["", ""], row_h=56, gap=10))
    body = (instr("Race the clock! Colour a star for every race you finish.",
                  "Neat counts more than fast — a wobbly win is no win!")
            + ch
            + "<div class='facts'><h3>⭐ How did it feel?</h3><ul>"
              "<li>Circle one:  EASY  ·  OKAY  ·  TOUGH</li>"
              "<li>Which race was the most fun? Tell someone!</li></ul></div>")
    return page(T, "Race the Clock", body, FOOT % 9)


def p10_journal():
    bank = ("<div class='wordbox'><span>today</span><span>happy</span><span>friend</span>"
            "<span>school</span><span>play</span><span>because</span></div>")
    body = (instr("My journal — draw your best moment, then write about it.",
                  "Two or three sentences. Take your time, superstar.")
            + draw_box(h="2.9in", label="My best moment")
            + bank
            + ruled_rows(3, ["", "", ""], row_h=58, gap=14))
    return page(T, "My Journal", body, FOOT % 10)


def build():
    pages = [
        p_cover(T, S, EMBLEM, tag="HANDWRITING PRACTICE WORKBOOK",
                tag2="Patterns · Letters · Words · Sentences · Speed Games"),
        p2_patterns1(), p3_patterns2(), p4_capitals(), p5_smalls(),
        p6_numbers_tricky(), p7_words(), p8_sentences(), p9_race(), p10_journal(),
    ]
    return document(pages)
