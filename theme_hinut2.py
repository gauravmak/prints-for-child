# -*- coding: utf-8 -*-
"""
Hindi Unit Test 2 — five practice papers for Grade 1.

Syllabus (school circular):  स्वर अ से अः  and  व्यंजन क से न.  No matras.
25 marks per paper, in the school's paper style:

  विभाग A (12): Q1 चित्र का वर्ण से मिलान 4 . Q2 पहेली से स्वर / व्यंजन अलग लिखिए 3 (6 x half) .
                Q3 सही वर्ण पर गोला 2 + अलग वर्ण पर गोला 1 . Q4 चित्र देखकर खाली स्थान 2
  विभाग B (13): Q5 स्वर लिखिए 3 (6 x half) . Q6 व्यंजन लिखिए 4 (8 x half) .
                Q7 चित्र देखकर पहला वर्ण 4 . Q8 अलग वर्ण वाले चित्र पर सही का निशान 2

Pictures are emoji (see ut_indic). The letters ङ, ञ, ण have no easy picture word, so they are
only tested in the letter-only questions. ऋ is printed in the vowel row but never left blank.

Build:   bash package.sh hinut2    Answer key:  python3 qabuild.py hinut2
"""
from engine import esc
from wb_engine import FONT_HI
from ut_indic import em, qh, match, options, boxes, word_blank, top, document

SWAR = ["अ", "आ", "इ", "ई", "उ", "ऊ", "ऋ", "ए", "ऐ", "ओ", "औ", "अं", "अः"]
VYANJAN = ["क", "ख", "ग", "घ", "ङ", "च", "छ", "ज", "झ", "ञ",
           "ट", "ठ", "ड", "ढ", "ण", "त", "थ", "द", "ध", "न"]

# picture -> the Hindi word the child is expected to say (used in the answer key)
NAMES = {
    "🕊️": "कबूतर", "🍌": "केला", "🐇": "खरगोश", "🐄": "गाय", "🥕": "गाजर", "🏠": "घर", "⏰": "घड़ी",
    "🥄": "चम्मच", "🌙": "चाँद", "☂️": "छाता", "🦎": "छिपकली", "🚢": "जहाज़", "🚩": "झंडा",
    "🍅": "टमाटर", "🥁": "ढोल", "🍉": "तरबूज", "🦋": "तितली", "🔒": "ताला", "⭐": "तारा",
    "🛍️": "थैला", "🚪": "दरवाज़ा", "🪔": "दीपक", "🦷": "दाँत", "🏹": "धनुष", "🚰": "नल", "👃": "नाक",
    "🍍": "अनानास", "🥭": "आम", "🔥": "आग", "🌈": "इंद्रधनुष", "🧱": "ईंट", "🦉": "उल्लू", "🐫": "ऊँट",
    "🧶": "ऊन", "🍇": "अंगूर", "🪷": "कमल", "💧": "जल", "🧂": "नमक", "✉️": "खत", "💰": "धन",
    "☕": "कप", "🛁": "टब",
}

# ----------------------------------------------------------------------------
#   match:  [(picture, letter)] x4, order = letters as printed on the right
#   pool:   6 mixed letters (3 स्वर + 3 व्यंजन)
#   circle: [(picture, [3 letters], answer)] x2          odd: ([5 letters], answer)
#   fill:   [(picture, word, index of the missing letter)] x2
#   sblank / vblank: letters left blank in the स्वर / व्यंजन grids
#   first:  [(picture, letter)] x4                        oddpic: [([3 pictures], index of odd one)] x2
# ----------------------------------------------------------------------------
PAPERS = [
  dict(match=[("🕊️", "क"), ("🏠", "घ"), ("🥭", "आ"), ("🚰", "न")], order=["न", "क", "आ", "घ"],
       pool=["उ", "ग", "ए", "च", "इ", "त"],
       circle=[("🍅", ["ठ", "ट", "ड"], "ट"), ("🦉", ["उ", "ऊ", "अ"], "उ")],
       odd=(["घ", "घ", "ध", "घ", "घ"], "ध"),
       fill=[("🚰", "नल", 0), ("🪷", "कमल", 0)],
       sblank=["आ", "ई", "ऊ", "ऐ", "औ", "अं"],
       vblank=["ख", "घ", "छ", "झ", "ठ", "ढ", "थ", "ध"],
       first=[("🐄", "ग"), ("☂️", "छ"), ("🍉", "त"), ("🪔", "द")],
       oddpic=[(["🕊️", "🍌", "🐄"], 2), (["🦋", "🔒", "🏠"], 2)]),
  dict(match=[("🐇", "ख"), ("🍉", "त"), ("🦉", "उ"), ("🚢", "ज")], order=["ज", "उ", "ख", "त"],
       pool=["आ", "द", "ओ", "ख", "ई", "न"],
       circle=[("🏹", ["घ", "ध", "छ"], "ध"), ("🥭", ["अ", "आ", "ओ"], "आ")],
       odd=(["ट", "ट", "ट", "ठ", "ट"], "ठ"),
       fill=[("🏠", "घर", 0), ("💧", "जल", 0)],
       sblank=["अ", "इ", "उ", "ए", "ओ", "अः"],
       vblank=["क", "ग", "च", "ज", "ट", "ड", "त", "द"],
       first=[("🍅", "ट"), ("🚩", "झ"), ("🚪", "द"), ("🍍", "अ")],
       oddpic=[(["🏠", "🥕", "⏰"], 1), (["🦋", "🚰", "👃"], 0)]),
  dict(match=[("🥕", "ग"), ("🥁", "ढ"), ("🧱", "ई"), ("🪔", "द")], order=["द", "ग", "ढ", "ई"],
       pool=["अ", "ज", "ऊ", "ट", "औ", "घ"],
       circle=[("🐇", ["ख", "क", "ग"], "ख"), ("🚩", ["ज", "झ", "छ"], "झ")],
       odd=(["ड", "ड", "ङ", "ड", "ड"], "ङ"),
       fill=[("🧂", "नमक", 2), ("🔥", "आग", 1)],
       sblank=["आ", "इ", "ऊ", "ए", "औ", "अं"],
       vblank=["ख", "ग", "छ", "ज", "ठ", "ड", "थ", "न"],
       first=[("🥄", "च"), ("🚰", "न"), ("🛍️", "थ"), ("🐫", "ऊ")],
       oddpic=[(["🍅", "🌙", "🥄"], 0), (["🥭", "🚢", "🔥"], 1)]),
  dict(match=[("☂️", "छ"), ("🍅", "ट"), ("🏹", "ध"), ("🍇", "अं")], order=["अं", "छ", "ध", "ट"],
       pool=["इ", "छ", "ऐ", "थ", "उ", "ध"],
       circle=[("🚢", ["ज", "च", "झ"], "ज"), ("🧶", ["उ", "ऊ", "ओ"], "ऊ")],
       odd=(["त", "त", "न", "त", "त"], "न"),
       fill=[("✉️", "खत", 1), ("💰", "धन", 0)],
       sblank=["अ", "ई", "उ", "ऐ", "ओ", "अः"],
       vblank=["क", "घ", "च", "झ", "ट", "ढ", "त", "ध"],
       first=[("🕊️", "क"), ("🐇", "ख"), ("🥁", "ढ"), ("🧱", "ई")],
       oddpic=[(["🍉", "🐄", "⭐"], 1), (["🚪", "🦷", "🕊️"], 2)]),
  dict(match=[("🥄", "च"), ("🛍️", "थ"), ("🌈", "इ"), ("🚩", "झ")], order=["झ", "च", "इ", "थ"],
       pool=["ए", "ढ", "अ", "क", "ओ", "ड"],
       circle=[("🪔", ["द", "ध", "थ"], "द"), ("🍍", ["आ", "अ", "अं"], "अ")],
       odd=(["च", "च", "च", "ज", "च"], "ज"),
       fill=[("☕", "कप", 0), ("🛁", "टब", 0)],
       sblank=["आ", "ई", "उ", "ए", "ओ", "अं"],
       vblank=["क", "ख", "ज", "झ", "ड", "ढ", "द", "न"],
       first=[("🏠", "घ"), ("🚢", "ज"), ("🥭", "आ"), ("🏹", "ध")],
       oddpic=[(["🥕", "🍌", "🐄"], 1), (["🚰", "☂️", "🦎"], 0)]),
]

SWAR_SET = set(SWAR)


def _page_a(n, p):
    h = top("हिंदी अभ्यास पत्र %d" % n, "Unit Test 2  |  अंक: 25",
            "स्वर अ से अः  •  व्यंजन क से न", "नाम", "दिनांक", "अंक")
    h += "<div class='sec'>विभाग A &nbsp;-&nbsp; वस्तुनिष्ठ &nbsp;(12 अंक)</div>"
    h += "<div class='q'>" + qh("प्र.1  चित्र का वर्ण से मिलान करिए।", "4 अंक")
    h += match(p["match"], p["order"]) + "</div>"
    h += "<div class='q'>" + qh("प्र.2  पहेली में से स्वर और व्यंजन पहचानकर अलग-अलग लिखिए।", "3 अंक")
    h += "<div class='pool'>%s</div>" % "".join("<span>%s</span>" % esc(c) for c in p["pool"])
    h += ("<div class='two'><div class='col'>स्वर: <i></i><i></i><i></i></div>"
          "<div class='col'>व्यंजन: <i></i><i></i><i></i></div></div></div>")
    h += "<div class='q'>" + qh("प्र.3  गोला लगाइए।", "3 अंक")
    h += "<div class='subh'>(क) चित्र देखकर सही वर्ण पर गोला लगाइए।</div>"
    h += options([(em(pic), ch) for pic, ch, _ in p["circle"]], 2)
    h += "<div class='subh'>(ख) अलग वर्ण पहचानकर गोला लगाइए।</div>"
    h += "<div class='pool' style='border-style:solid'>%s</div></div>" % "".join(
        "<span>%s</span>" % esc(c) for c in p["odd"][0])
    h += "<div class='q'>" + qh("प्र.4  चित्र देखकर खाली स्थान भरिए।", "2 अंक")
    h += "<div class='ogrid' style='grid-template-columns:repeat(2,1fr)'>"
    for i, (pic, w, idx) in enumerate(p["fill"], 1):
        h += "<div class='oitem'><span class='n'>%d.</span>%s%s</div>" % (i, em(pic), word_blank(w, idx))
    h += "</div></div>"
    h += "<div class='ft'>पत्र %d &nbsp;-&nbsp; पृष्ठ 1 / 2</div>" % n
    return "<div class='page'>" + h + "</div>"


def _page_b(n, p):
    h = "<div class='sec' style='margin-top:0'>विभाग B &nbsp;-&nbsp; विषयनिष्ठ &nbsp;(13 अंक)</div>"
    h += "<div class='q'>" + qh("प्र.5  स्वर लिखकर खाली स्थान भरिए।", "3 अंक")
    h += boxes(SWAR, p["sblank"], 13) + "</div>"
    h += "<div class='q'>" + qh("प्र.6  व्यंजन लिखकर खाली स्थान भरिए।", "4 अंक")
    h += boxes(VYANJAN, p["vblank"], 10) + "</div>"
    h += "<div class='q'>" + qh("प्र.7  चित्र देखकर पहला वर्ण लिखिए।", "4 अंक")
    h += "<div class='ogrid' style='grid-template-columns:repeat(4,1fr);margin-top:10px'>"
    for i, (pic, _) in enumerate(p["first"], 1):
        h += ("<div class='oitem'><span class='n'>%d.</span>%s"
              "<div class='bx' style='width:52px;height:50px'></div></div>" % (i, em(pic)))
    h += "</div></div>"
    h += "<div class='q'>" + qh("प्र.8  जिस चित्र का पहला वर्ण अलग है, उस पर (✓) लगाइए।", "2 अंक")
    for i, (pics, _) in enumerate(p["oddpic"], 1):
        h += ("<div class='oitem' style='margin-top:12px'><span class='n'>%d.</span><div class='trio'>%s</div></div>"
              % (i, "".join("<div>%s<span class='tick'></span></div>" % em(x) for x in pics)))
    h += "</div>"
    h += "<div class='ft'>पत्र %d &nbsp;-&nbsp; पृष्ठ 2 / 2 &nbsp;-&nbsp; शाबाश!</div>" % n
    return "<div class='page pb'>" + h + "</div>"


def _nm(pic):
    return "%s %s" % (em(pic), esc(NAMES[pic]))


def _key_block(n, p):
    sw = [c for c in p["pool"] if c in SWAR_SET]
    vy = [c for c in p["pool"] if c not in SWAR_SET]
    h = "<div><h3>Paper %d</h3><ol style='list-style:none;padding:0'>" % n
    h += "<li><b>Q1</b> " + "; ".join("%s &rarr; %s" % (_nm(a), esc(b)) for a, b in p["match"]) + "</li>"
    h += "<li><b>Q2</b> स्वर: %s &nbsp; व्यंजन: %s</li>" % (esc(" ".join(sw)), esc(" ".join(vy)))
    h += "<li><b>Q3</b> " + "; ".join("%s &rarr; %s" % (_nm(a), esc(c)) for a, _, c in p["circle"])
    h += "; odd letter: %s</li>" % esc(p["odd"][1])
    h += "<li><b>Q4</b> " + "; ".join("%s (missing %s)" % (_nm(a), esc(w[i])) for a, w, i in p["fill"]) + "</li>"
    h += "<li><b>Q5</b> %s</li>" % esc(" ".join(p["sblank"]))
    h += "<li><b>Q6</b> %s</li>" % esc(" ".join(p["vblank"]))
    h += "<li><b>Q7</b> " + "; ".join("%s &rarr; %s" % (_nm(a), esc(b)) for a, b in p["first"]) + "</li>"
    h += "<li><b>Q8</b> " + "; ".join(
        "%s &rarr; tick %s" % (", ".join(_nm(x) for x in pics), _nm(pics[i])) for pics, i in p["oddpic"]) + "</li>"
    return h + "</ol></div>"


def _key_pages():
    note = ("<p>Marking: Q1 one mark per match; Q2 half a mark per letter; Q3 one mark each; "
            "Q4 one mark each; Q5 and Q6 half a mark per letter; Q7 one mark each; Q8 one mark each. "
            "The word beside each picture is the name the paper expects. If your child calls a "
            "picture by another correct name, accept the first letter of that name.</p>")
    blocks = [_key_block(i, p) for i, p in enumerate(PAPERS, 1)]
    return ["<div class='page key'><h2>Answer key for grown-ups (Hindi Unit Test 2 practice)</h2>"
            + note + "".join(blocks[:3]) + "</div>",
            "<div class='page key'><h2>Answer key (continued)</h2>" + "".join(blocks[3:]) + "</div>"]


def build_html(answers=False):
    pages = []
    for i, p in enumerate(PAPERS, 1):
        pages += [_page_a(i, p), _page_b(i, p)]
    if answers:
        pages += _key_pages()
    return document(pages, FONT_HI)
