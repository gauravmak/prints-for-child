# -*- coding: utf-8 -*-
"""ગુજરાતી મજા — Gujarati workbook (સ્વર, વ્યંજન, બારાક્ષરી, શબ્દો, અંક)."""
from engine import rays, ribbon
from wb_engine import (document, page, p_cover, sec, instr, trace_boxes, trace_line,
                       match_cols, ruled_rows, blankline, FONT, FONT_GU)

T = "ગુજરાતી મજા"
S = "Gujarati Practice Workbook"
FOOT = "ગુજરાતી મજા  •  Page %d"
TK = dict(title_font=FONT_GU, title_size=54, title_sw=6)

# a kite (પતંગ) emblem — Gujarat's favourite!
EMBLEM = ("""
<g fill='none' stroke='#111' stroke-width='2.6' stroke-linejoin='round' stroke-linecap='round'>
  <circle cx='100' cy='100' r='86'/><circle cx='100' cy='100' r='77'/>
  %s
  <!-- kite -->
  <path d='M100,38 L138,92 L100,132 L62,92 Z' fill='#fff'/>
  <path d='M100,38 L100,132 M62,92 L138,92'/>
  <path d='M100,132 q-8,16 4,24 q-10,12 2,22' stroke-width='2'/>
  <path d='M92,146 l-10,6 M108,158 l10,6' stroke-width='2'/>
  <g font-family=%r font-weight='700' fill='#111' stroke='none' text-anchor='middle'>
    <text x='100' y='84' font-size='22'>ક ખ ગ</text>
  </g>
  %s
</g>
""" % (rays(100, 100, 58, 72, 24, 1.6), FONT_GU, ribbon(100, 168, 104, "GUJARATI")))

SWAR = ["અ", "આ", "ઇ", "ઈ", "ઉ", "ઊ", "એ", "ઐ", "ઓ", "ઔ", "અં", "અઃ"]
VYAN1 = ["ક", "ખ", "ગ", "ઘ", "ચ", "છ", "જ", "ઝ", "ટ", "ઠ", "ડ", "ઢ", "ણ", "ત", "થ", "દ"]
VYAN2 = ["ધ", "ન", "પ", "ફ", "બ", "ભ", "મ", "ય", "ર", "લ", "વ", "શ", "ષ", "સ", "હ", "ળ",
         "ક્ષ", "જ્ઞ"]
BARAK = ["ક", "કા", "કિ", "કી", "કુ", "કૂ", "કે", "કૈ", "કો", "કૌ", "કં", "કઃ"]
BARAG = ["ગ", "ગા", "ગિ", "ગી", "ગુ", "ગૂ", "ગે", "ગૈ", "ગો", "ગૌ", "ગં", "ગઃ"]


def p2_swar():
    body = (instr("Trace the Gujarati vowels — સ્વર.",
                  "Say each letter out loud as you trace it, then copy it in the empty boxes.")
            + trace_boxes(SWAR, per_row=6, cell=96, font=FONT_GU, rows_after=1)
            + sec("2", "Write again!", "pick your 4 favourite vowels and write them big")
            + trace_boxes(["", "", "", ""], per_row=4, cell=104, font=FONT_GU, ntrace=0))
    return page(T, "સ્વર · Vowels", body, FOOT % 2, **TK)


def p3_vyan1():
    body = (instr("Trace the consonants — વ્યંજન (ક ... દ).",
                  "Trace slowly. Start at the top of each letter.")
            + trace_boxes(VYAN1, per_row=6, cell=96, font=FONT_GU, rows_after=1)
            + sec("2", "Which letter does it start with?",
                  "circle the first letter:  કમળ · ગાય · ઘર")
            + "<div class='mcq guj' style='text-align:center;font-size:20pt'>"
              "<span class='opt'>ક</span><span class='opt'>ગ</span><span class='opt'>ઘ</span>"
              " &nbsp;→&nbsp; <b>ઘર</b></div>")
    return page(T, "વ્યંજન · Consonants 1", body, FOOT % 3, **TK)


def p4_vyan2():
    body = (instr("Trace the consonants — વ્યંજન (ધ ... જ્ઞ).",
                  "Trace slowly. Start at the top of each letter.")
            + trace_boxes(VYAN2, per_row=6, cell=96, font=FONT_GU, rows_after=1))
    return page(T, "વ્યંજન · Consonants 2", body, FOOT % 4, **TK)


def p5_barakshari():
    body = (instr("બારાક્ષરી — one letter, many sounds! Trace the ક family.",
                  "ક + ા = કા,  ક + િ = કિ … watch how the signs change the sound.")
            + trace_boxes(BARAK, per_row=6, cell=96, font=FONT_GU)
            + sec("2", "Your turn with ગ!", "the first two are done for you")
            + trace_boxes(BARAG, per_row=6, cell=96, font=FONT_GU, ntrace=2))
    return page(T, "બારાક્ષરી", body, FOOT % 5, **TK)


def p6_match():
    pairs = [("ક", "કમળ"), ("ગ", "ગાય"), ("ઘ", "ઘર"),
             ("મ", "મોર"), ("ન", "નળ"), ("પ", "પતંગ")]
    meanings = ("<div class='wordbox guj' style='font-size:12.5pt'>"
                "<span>કમળ = lotus</span><span>ગાય = cow</span><span>ઘર = house</span>"
                "<span>મોર = peacock</span><span>નળ = tap</span><span>પતંગ = kite</span></div>")
    body = (instr("Match each letter to a word that starts with it.",
                  "Draw a line from dot to dot.")
            + match_cols([("<span style='font-size:19pt'>%s</span>" % a,
                           "<span style='font-size:17pt'>%s</span>" % b) for a, b in pairs],
                         seed=21, left_cls="guj", right_cls="guj")
            + sec("2", "Word meanings", "read them with a grown-up")
            + meanings)
    return page(T, "અક્ષર અને શબ્દ", body, FOOT % 6, **TK)


def p7_words():
    words = ["ઘર", "નળ", "વન", "રથ", "ગાય", "મોર"]
    rows = ""
    for w in words:
        rows += trace_line("%s   %s   %s" % (w, w, w), font=FONT_GU, fs=42, h=74)
        rows += trace_line(" ", font=FONT_GU, fs=42, h=60)
    body = (instr("Trace each word three times, then write it once on the line.",
                  "ઘર · નળ · વન · રથ · ગાય · મોર")
            + rows)
    return page(T, "શબ્દો લખો · Write Words", body, FOOT % 7, **TK)


def p8_missing():
    items = [("ક %s ળ", "કમળ"), ("ઘ %s", "ઘર"), ("વ %s", "વન"),
             ("મો %s", "મોર"), ("ન %s", "નળ"), ("ગા %s", "ગાય")]
    g = "<div style='display:grid;grid-template-columns:1fr 1fr;gap:12px 30px'>"
    for pat, full in items:
        g += ("<div class='mcq guj' style='font-size:20pt;text-align:center'>"
              + (pat % "<span class='bigblank' style='width:46px;height:40px'></span>")
              + "</div>")
    g += "</div>"
    bank = ("<div class='wordbox guj' style='font-size:17pt'>"
            "<span>મ</span><span>ર</span><span>ન</span><span>ર</span>"
            "<span>ળ</span><span>ય</span></div>")
    copy = ""
    for w in ["કમળ", "પતંગ"]:
        copy += trace_line("%s   %s" % (w, w), font=FONT_GU, fs=42, h=72)
    body = (instr("Fill in the missing letter.", "Use the letter bank to help you.")
            + g + bank
            + sec("2", "Now write the whole word", "trace, then continue on the line")
            + copy)
    return page(T, "ખૂટતો અક્ષર", body, FOOT % 8, **TK)


def p9_numbers():
    anka = ["૧", "૨", "૩", "૪", "૫", "૬", "૭", "૮", "૯", "૧૦"]
    pairs = [("૨", "બે"), ("૪", "ચાર"), ("૫", "પાંચ"), ("૭", "સાત"), ("૯", "નવ")]
    words = ("<div class='wordbox guj' style='font-size:13.5pt'>"
             "<span>૧ એક</span><span>૨ બે</span><span>૩ ત્રણ</span><span>૪ ચાર</span>"
             "<span>૫ પાંચ</span><span>૬ છ</span><span>૭ સાત</span><span>૮ આઠ</span>"
             "<span>૯ નવ</span><span>૧૦ દસ</span></div>")
    body = (instr("Gujarati numbers! Trace ૧ to ૧૦.")
            + trace_boxes(anka, per_row=5, cell=88, font=FONT_GU, rows_after=1)
            + words
            + sec("2", "Match the number to its name")
            + match_cols([("<span style='font-size:19pt'>%s</span>" % a,
                           "<span style='font-size:16pt'>%s</span>" % b) for a, b in pairs],
                         seed=23, left_cls="guj", right_cls="guj"))
    return page(T, "અંક · Numbers", body, FOOT % 9, **TK)


def p10_sentences():
    sents = ["આ મારું ઘર છે.", "હું શાળાએ જાઉં છું.", "મને રમવું ગમે છે."]
    rows = ""
    for s in sents:
        rows += trace_line(s, font=FONT_GU, fs=40, h=70)
        rows += trace_line(" ", font=FONT_GU, fs=40, h=58)
    body = (instr("Read each sentence, trace it, then copy it on the empty line.",
                  "This is my house. · I go to school. · I love to play.")
            + rows)
    return page(T, "વાક્ય લખો · Sentences", body, FOOT % 10, **TK)


def build():
    pages = [
        p_cover(T, S, EMBLEM, tag="GUJARATI PRACTICE WORKBOOK",
                tag2="સ્વર · વ્યંજન · બારાક્ષરી · શબ્દો · અંક", **TK),
        p2_swar(), p3_vyan1(), p4_vyan2(), p5_barakshari(),
        p6_match(), p7_words(), p8_missing(), p9_numbers(), p10_sentences(),
    ]
    return document(pages)
