# -*- coding: utf-8 -*-
"""हिंदी मज़ा — Hindi workbook (स्वर, व्यंजन, बाराखड़ी, शब्द, गिनती)."""
from engine import rays, ribbon
from wb_engine import (document, page, p_cover, sec, instr, trace_boxes, trace_line,
                       match_cols, blankline, FONT, FONT_HI)

T = "हिंदी मज़ा"
S = "Hindi Practice Workbook"
FOOT = "हिंदी मज़ा  •  Page %d"
TK = dict(title_font=FONT_HI, title_size=54, title_sw=6)

# a lotus (कमल) emblem
EMBLEM = ("""
<g fill='none' stroke='#111' stroke-width='2.6' stroke-linejoin='round' stroke-linecap='round'>
  <circle cx='100' cy='100' r='86'/><circle cx='100' cy='100' r='77'/>
  %s
  <!-- lotus -->
  <g fill='#fff'>
    <path d='M100,58 q-14,26 0,52 q14,-26 0,-52 Z'/>
    <path d='M74,68 q-4,30 26,42 q2,-30 -26,-42 Z'/>
    <path d='M126,68 q4,30 -26,42 q-2,-30 26,-42 Z'/>
    <path d='M52,88 q6,26 48,22 q-10,-26 -48,-22 Z'/>
    <path d='M148,88 q-6,26 -48,22 q10,-26 48,-22 Z'/>
    <path d='M60,118 q40,26 80,0 q-40,-16 -80,0 Z'/>
  </g>
  <g font-family=%r font-weight='700' fill='#111' stroke='none' text-anchor='middle'>
    <text x='100' y='148' font-size='22'>क ख ग</text>
  </g>
  %s
</g>
""" % (rays(100, 100, 58, 72, 24, 1.6), FONT_HI, ribbon(100, 168, 88, "HINDI")))

SWAR = ["अ", "आ", "इ", "ई", "उ", "ऊ", "ए", "ऐ", "ओ", "औ", "अं", "अः"]
VYAN1 = ["क", "ख", "ग", "घ", "ङ", "च", "छ", "ज", "झ", "ञ", "ट", "ठ", "ड", "ढ", "ण", "त"]
VYAN2 = ["थ", "द", "ध", "न", "प", "फ", "ब", "भ", "म", "य", "र", "ल", "व", "श", "ष", "स",
         "ह", "क्ष"]
BARAK = ["क", "का", "कि", "की", "कु", "कू", "के", "कै", "को", "कौ", "कं", "कः"]
BARAM = ["म", "मा", "मि", "मी", "मु", "मू", "मे", "मै", "मो", "मौ", "मं", "मः"]


def p2_swar():
    body = (instr("Trace the Hindi vowels — स्वर.",
                  "Say each letter out loud as you trace it, then copy it in the empty boxes.")
            + trace_boxes(SWAR, per_row=6, cell=96, font=FONT_HI, rows_after=1)
            + sec("2", "Write again!", "pick your 4 favourite vowels and write them big")
            + trace_boxes(["", "", "", ""], per_row=4, cell=104, font=FONT_HI, ntrace=0))
    return page(T, "स्वर · Vowels", body, FOOT % 2, **TK)


def p3_vyan1():
    body = (instr("Trace the consonants — व्यंजन (क ... त).",
                  "Trace slowly. Draw the top line (शिरोरेखा) last!")
            + trace_boxes(VYAN1, per_row=6, cell=96, font=FONT_HI, rows_after=1)
            + sec("2", "Which letter does it start with?",
                  "circle the first letter of the word घर")
            + "<div class='mcq hin' style='text-align:center;font-size:20pt'>"
              "<span class='opt'>क</span><span class='opt'>ग</span><span class='opt'>घ</span>"
              " &nbsp;→&nbsp; <b>घर</b></div>")
    return page(T, "व्यंजन · Consonants 1", body, FOOT % 3, **TK)


def p4_vyan2():
    body = (instr("Trace the consonants — व्यंजन (थ ... क्ष).",
                  "Trace slowly. Draw the top line (शिरोरेखा) last!")
            + trace_boxes(VYAN2, per_row=6, cell=96, font=FONT_HI, rows_after=1))
    return page(T, "व्यंजन · Consonants 2", body, FOOT % 4, **TK)


def p5_barakhadi():
    body = (instr("बाराखड़ी — one letter, many sounds! Trace the क family.",
                  "क + ा = का,  क + ि = कि … watch how the matras change the sound.")
            + trace_boxes(BARAK, per_row=6, cell=96, font=FONT_HI)
            + sec("2", "Your turn with म!", "the first two are done for you")
            + trace_boxes(BARAM, per_row=6, cell=96, font=FONT_HI, ntrace=2))
    return page(T, "बाराखड़ी", body, FOOT % 5, **TK)


def p6_match():
    pairs = [("क", "कमल"), ("ग", "गाय"), ("घ", "घर"),
             ("म", "मोर"), ("न", "नल"), ("फ", "फल")]
    meanings = ("<div class='wordbox hin' style='font-size:12.5pt'>"
                "<span>कमल = lotus</span><span>गाय = cow</span><span>घर = house</span>"
                "<span>मोर = peacock</span><span>नल = tap</span><span>फल = fruit</span></div>")
    body = (instr("Match each letter to a word that starts with it.",
                  "Draw a line from dot to dot.")
            + match_cols([("<span style='font-size:19pt'>%s</span>" % a,
                           "<span style='font-size:17pt'>%s</span>" % b) for a, b in pairs],
                         seed=25, left_cls="hin", right_cls="hin")
            + sec("2", "Word meanings", "read them with a grown-up")
            + meanings)
    return page(T, "अक्षर और शब्द", body, FOOT % 6, **TK)


def p7_words():
    words = ["घर", "नल", "वन", "जल", "फल", "गाय"]
    rows = ""
    for w in words:
        rows += trace_line("%s   %s   %s" % (w, w, w), font=FONT_HI, fs=42, h=74)
        rows += trace_line(" ", font=FONT_HI, fs=42, h=60)
    body = (instr("Trace each word three times, then write it once on the line.",
                  "घर · नल · वन · जल · फल · गाय")
            + rows)
    return page(T, "शब्द लिखो · Write Words", body, FOOT % 7, **TK)


def p8_missing():
    items = [("क %s ल", "कमल"), ("घ %s", "घर"), ("ज %s", "जल"),
             ("मो %s", "मोर"), ("न %s", "नल"), ("गा %s", "गाय")]
    g = "<div style='display:grid;grid-template-columns:1fr 1fr;gap:12px 30px'>"
    for pat, full in items:
        g += ("<div class='mcq hin' style='font-size:20pt;text-align:center'>"
              + (pat % "<span class='bigblank' style='width:46px;height:40px'></span>")
              + "</div>")
    g += "</div>"
    bank = ("<div class='wordbox hin' style='font-size:17pt'>"
            "<span>म</span><span>र</span><span>ल</span><span>र</span>"
            "<span>ल</span><span>य</span></div>")
    copy = ""
    for w in ["कमल", "पतंग"]:
        copy += trace_line("%s   %s" % (w, w), font=FONT_HI, fs=42, h=72)
    body = (instr("Fill in the missing letter.", "Use the letter bank to help you.")
            + g + bank
            + sec("2", "Now write the whole word", "trace, then continue on the line")
            + copy)
    return page(T, "छूटा अक्षर", body, FOOT % 8, **TK)


def p9_numbers():
    anka = ["१", "२", "३", "४", "५", "६", "७", "८", "९", "१०"]
    pairs = [("२", "दो"), ("४", "चार"), ("५", "पाँच"), ("७", "सात"), ("९", "नौ")]
    words = ("<div class='wordbox hin' style='font-size:13.5pt'>"
             "<span>१ एक</span><span>२ दो</span><span>३ तीन</span><span>४ चार</span>"
             "<span>५ पाँच</span><span>६ छह</span><span>७ सात</span><span>८ आठ</span>"
             "<span>९ नौ</span><span>१० दस</span></div>")
    body = (instr("Hindi numbers! Trace १ to १०.")
            + trace_boxes(anka, per_row=5, cell=88, font=FONT_HI, rows_after=1)
            + words
            + sec("2", "Match the number to its name")
            + match_cols([("<span style='font-size:19pt'>%s</span>" % a,
                           "<span style='font-size:16pt'>%s</span>" % b) for a, b in pairs],
                         seed=27, left_cls="hin", right_cls="hin"))
    return page(T, "गिनती · Numbers", body, FOOT % 9, **TK)


def p10_sentences():
    sents = ["यह मेरा घर है।", "मैं स्कूल जाता हूँ।", "मुझे खेलना अच्छा लगता है।"]
    rows = ""
    for s in sents:
        rows += trace_line(s, font=FONT_HI, fs=40, h=70)
        rows += trace_line(" ", font=FONT_HI, fs=40, h=58)
    body = (instr("Read each sentence, trace it, then copy it on the empty line.",
                  "This is my house. · I go to school. · I love to play.")
            + rows)
    return page(T, "वाक्य लिखो · Sentences", body, FOOT % 10, **TK)


def build():
    pages = [
        p_cover(T, S, EMBLEM, tag="HINDI PRACTICE WORKBOOK",
                tag2="स्वर · व्यंजन · बाराखड़ी · शब्द · गिनती", **TK),
        p2_swar(), p3_vyan1(), p4_vyan2(), p5_barakhadi(),
        p6_match(), p7_words(), p8_missing(), p9_numbers(), p10_sentences(),
    ]
    return document(pages)
