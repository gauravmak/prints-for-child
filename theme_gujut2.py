# -*- coding: utf-8 -*-
"""
Gujarati Unit Test 2 — five practice papers for Grade 1.

Syllabus (school circular, વર્ણપરિચય ભાગ ૧):  વ્યંજન દ ધ ન પ ફ બ ભ મ ય ર plus the earlier
consonants (ક onwards, in varnamala order), સ્વર અ and આ, and સંખ્યા ૧૧-૨૦ in Gujarati digits.
No matras: every word the child has to read or write uses plain letters only (ઘર, બતક, આગ...).
25 marks per paper, in the school's paper style:

  વિભાગ A (12): Q1 ચિત્ર જોઈને વર્ણ 3 . Q2 જોડકાં જોડો 4 . Q3 ચિત્ર ગણીને સંખ્યા 2 . Q4 સાચો શબ્દ 3
  વિભાગ B (13): Q5 વર્ણની ખાલી જગ્યા 3 (6 x half) . Q6 ખૂટતા અંક 2 (4 x half) .
                Q7 વ્યંજનથી શબ્દ બનાવો 3 . Q8 અક્ષરો ગોઠવો 3 . Q9 ચિત્ર ઓળખી શબ્દ લખો 2

Pictures are emoji (see ut_indic). ય has no easy picture word, so it is only tested in the
letter-only questions. Both vowels અ and આ appear in every paper.

Build:   bash package.sh gujut2    Answer key:  python3 qabuild.py gujut2
"""
from engine import esc
from wb_engine import FONT_GU
from ut_indic import em, qh, match, options, boxes, count_box, top, document

SWAR = ["અ", "આ"]
VYANJAN = ["ક", "ખ", "ગ", "ઘ", "ચ", "છ", "જ", "ઝ", "ટ", "ઠ", "ડ", "ઢ", "ણ",
           "ત", "થ", "દ", "ધ", "ન", "પ", "ફ", "બ", "ભ", "મ", "ય", "ર"]
NUMS = ["૧૧", "૧૨", "૧૩", "૧૪", "૧૫", "૧૬", "૧૭", "૧૮", "૧૯", "૨૦"]
_GD = str.maketrans("0123456789", "૦૧૨૩૪૫૬૭૮૯")


def gd(n):
    return str(n).translate(_GD)


# picture -> the Gujarati word the child is expected to say (answer key; first-letter questions)
NAMES = {
    "⚽": "દડો", "🚰": "નળ", "🔥": "આગ", "🪁": "પતંગ", "🌸": "ફૂલ", "🦆": "બતક", "🦚": "મોર",
    "🚩": "ધજા", "🐃": "ભેંસ", "🍍": "અનાનસ", "🚌": "બસ", "🤴": "રાજા", "🦷": "દાંત", "👃": "નાક",
    "🦜": "પોપટ", "🐟": "માછલી", "🪔": "દીવો", "🐻": "રીંછ", "🏹": "ધનુષ", "🎈": "ફુગ્ગો",
    "🧊": "બરફ", "👁️": "આંખ", "🐊": "મગર", "🐕": "કૂતરો", "🏠": "ઘર", "🦶": "પગ", "☕": "કપ",
    "💰": "ધન", "🛁": "ટબ", "💅": "નખ", "🐍": "અજગર", "🏙️": "નગર", "🪨": "ખડક",
}

# ----------------------------------------------------------------------------
#   circle: [(picture, [3 letters], answer)] x3
#   match:  [(picture, letter)] x4, order = letters as printed on the right
#   count:  [(picture, how many, [3 numbers])] x2
#   word:   [(picture, [2 words], answer)] x3
#   blank:  6 letters left empty in the વર્ણ grid        nblank: 4 numbers left empty
#   make:   3 consonants; (sample word for the key)      jumble: [(letters, answer(s))] x3
#   write:  [(picture, word)] x2
# ----------------------------------------------------------------------------
PAPERS = [
  dict(circle=[("⚽", ["દ", "ધ", "ઘ"], "દ"), ("🚰", ["મ", "ન", "ભ"], "ન"), ("🔥", ["અ", "આ", "ય"], "આ")],
       match=[("🪁", "પ"), ("🌸", "ફ"), ("🦆", "બ"), ("🦚", "મ")], order=["મ", "પ", "બ", "ફ"],
       count=[("⭐", 12, [11, 12, 13]), ("🌸", 15, [14, 15, 16])],
       word=[("🏠", ["ઘર", "ધર"], "ઘર"), ("🦶", ["મગ", "પગ"], "પગ"), ("🦆", ["બતક", "બકત"], "બતક")],
       blank=["આ", "ગ", "જ", "ઠ", "ધ", "ફ"], nblank=[12, 14, 17, 19],
       make=[("મ", "મગ, મન, મગર"), ("ન", "નખ, નગર"), ("ર", "રમત, રથ")],
       jumble=[("ર ઘ", "ઘર"), ("ગ પ", "પગ"), ("મ ત ર", "રમત")],
       write=[("🐊", "મગર"), ("☕", "કપ")]),
  dict(circle=[("🚩", ["ઘ", "ધ", "દ"], "ધ"), ("🐃", ["બ", "મ", "ભ"], "ભ"), ("🍍", ["આ", "અ", "ય"], "અ")],
       match=[("🚌", "બ"), ("🤴", "ર"), ("🦷", "દ"), ("👃", "ન")], order=["ન", "બ", "ર", "દ"],
       count=[("⚽", 11, [11, 12, 13]), ("🐟", 18, [17, 18, 19])],
       word=[("🐊", ["નગર", "મગર"], "મગર"), ("🔥", ["આગ", "અગ"], "આગ"), ("☕", ["કપ", "પક"], "કપ")],
       blank=["અ", "ખ", "ચ", "ડ", "દ", "પ"], nblank=[11, 13, 16, 20],
       make=[("પ", "પગ, પદ"), ("બ", "બતક, બરફ"), ("ધ", "ધન")],
       jumble=[("ખ ન", "નખ"), ("ક ત બ", "બતક"), ("ર ગ મ", "મગર / ગરમ")],
       write=[("🏠", "ઘર"), ("🔥", "આગ")]),
  dict(circle=[("🦜", ["ફ", "પ", "ય"], "પ"), ("🐟", ["ભ", "ન", "મ"], "મ"), ("🪔", ["દ", "ધ", "થ"], "દ")],
       match=[("🚰", "ન"), ("🐻", "ર"), ("🏹", "ધ"), ("🎈", "ફ")], order=["ફ", "ર", "ન", "ધ"],
       count=[("🌙", 14, [13, 14, 15]), ("🍅", 20, [18, 19, 20])],
       word=[("🧊", ["બરફ", "બફર"], "બરફ"), ("💰", ["ઘન", "ધન"], "ધન"), ("🛁", ["ટબ", "બટ"], "ટબ")],
       blank=["આ", "ક", "ઘ", "ઝ", "ત", "બ"], nblank=[12, 15, 18, 19],
       make=[("ગ", "ગરમ, ગજ"), ("ક", "કપ, કમર"), ("ભ", "ભજન, ભય")],
       jumble=[("ન ધ", "ધન"), ("ફ બ ર", "બરફ"), ("ગ ન ર", "નગર")],
       write=[("🦆", "બતક"), ("🦶", "પગ")]),
  dict(circle=[("🧊", ["બ", "ભ", "મ"], "બ"), ("🤴", ["ન", "ર", "ય"], "ર"), ("👁️", ["અ", "આ", "ક"], "આ")],
       match=[("⚽", "દ"), ("🐊", "મ"), ("🪁", "પ"), ("🐃", "ભ")], order=["ભ", "દ", "મ", "પ"],
       count=[("🦋", 13, [12, 13, 14]), ("☂️", 17, [16, 17, 18])],
       word=[("💅", ["નખ", "નગ"], "નખ"), ("🐍", ["અજગર", "અગજર"], "અજગર"), ("🏙️", ["મગર", "નગર"], "નગર")],
       blank=["અ", "છ", "ટ", "ણ", "ન", "ભ"], nblank=[11, 14, 16, 17],
       make=[("ઘ", "ઘર, ઘટ"), ("ત", "તન, તરત"), ("જ", "જગ, જગત")],
       jumble=[("પ ક", "કપ"), ("ગ આ", "આગ"), ("જ ન ભ", "ભજન")],
       write=[("🧊", "બરફ"), ("💰", "ધન")]),
  dict(circle=[("🌸", ["પ", "ફ", "બ"], "ફ"), ("🚩", ["ધ", "ઘ", "દ"], "ધ"), ("🐕", ["ક", "ખ", "ગ"], "ક")],
       match=[("🦚", "મ"), ("🚌", "બ"), ("🔥", "આ"), ("🍍", "અ")], order=["અ", "મ", "આ", "બ"],
       count=[("🍌", 16, [15, 16, 17]), ("⭐", 19, [18, 19, 20])],
       word=[("🏠", ["ધર", "ઘર"], "ઘર"), ("🪨", ["ખડક", "ખટક"], "ખડક"), ("🦶", ["પગ", "પણ"], "પગ")],
       blank=["આ", "ગ", "ઠ", "થ", "મ", "ય"], nblank=[13, 15, 18, 20],
       make=[("ટ", "ટબ, ટપ"), ("ખ", "ખત, ખડક"), ("પ", "પગ, પદ")],
       jumble=[("બ ટ", "ટબ"), ("ર મ ગ", "મગર / ગરમ"), ("ન ય ન", "નયન")],
       write=[("🐊", "મગર"), ("🏠", "ઘર")]),
]


def _page_a(n, p):
    h = top("ગુજરાતી અભ્યાસ પત્ર %s" % gd(n), "Unit Test 2  |  ગુણ: ૨૫",
            "વ્યંજન ક થી ર  •  સ્વર અ, આ  •  સંખ્યા ૧૧ થી ૨૦", "નામ", "તારીખ", "ગુણ")
    h += "<div class='sec'>વિભાગ A &nbsp;-&nbsp; હેતુલક્ષી &nbsp;(૧૨ ગુણ)</div>"
    h += "<div class='q'>" + qh("પ્ર.૧  ચિત્ર જુઓ. સાચા વર્ણ પર ગોળ કરો.", "૩ ગુણ")
    h += options([(em(pic), ch) for pic, ch, _ in p["circle"]], 3, nums=["૧", "૨", "૩"], tight=True) + "</div>"
    h += "<div class='q'>" + qh("પ્ર.૨  જોડકાં જોડો.", "૪ ગુણ")
    h += match(p["match"], p["order"]) + "</div>"
    h += "<div class='q'>" + qh("પ્ર.૩  ચિત્રો ગણો. સાચી સંખ્યા પર ગોળ કરો.", "૨ ગુણ")
    for i, (pic, cnt, ch) in enumerate(p["count"], 1):
        h += ("<div class='oitem' style='margin-top:7px'><span class='n'>%s.</span>%s"
              "<div class='opts2'>%s</div></div>"
              % (gd(i), count_box(pic, cnt), "".join("<span>%s</span>" % gd(c) for c in ch)))
    h += "</div>"
    h += "<div class='q'>" + qh("પ્ર.૪  ચિત્ર જુઓ. સાચા શબ્દ પર ગોળ કરો.", "૩ ગુણ")
    h += options([(em(pic), ch) for pic, ch, _ in p["word"]], 2, words=True, nums=["૧", "૨", "૩"]) + "</div>"
    h += "<div class='ft'>પત્ર %s &nbsp;-&nbsp; પાનું ૧ / ૨</div>" % gd(n)
    return "<div class='page'>" + h + "</div>"


def _page_b(n, p):
    h = "<div class='sec' style='margin-top:0'>વિભાગ B &nbsp;-&nbsp; લેખિત &nbsp;(૧૩ ગુણ)</div>"
    h += "<div class='q'>" + qh("પ્ર.૫  ખાલી જગ્યામાં સાચો વર્ણ લખો.", "૩ ગુણ")
    h += boxes(SWAR, p["blank"], 9) + boxes(VYANJAN[:13], p["blank"], 13) + boxes(VYANJAN[13:], p["blank"], 12)
    h += "</div>"
    h += "<div class='q'>" + qh("પ્ર.૬  ખૂટતા અંક લખો.", "૨ ગુણ")
    h += boxes(NUMS, [gd(x) for x in p["nblank"]], 10) + "</div>"
    h += "<div class='q'>" + qh("પ્ર.૭  આપેલા વ્યંજનનો ઉપયોગ કરીને એક શબ્દ બનાવો.", "૩ ગુણ")
    h += "<div class='eg'>દા.ત. &nbsp; <b>ઘ</b> &rarr; ઘર</div>"
    h += "<div class='ogrid' style='grid-template-columns:repeat(3,1fr)'>"
    for i, (c, _) in enumerate(p["make"], 1):
        h += ("<div class='oitem'><span class='n'>%s.</span><span class='lt'>%s</span>"
              "<span>&rarr;</span><span class='wline'></span></div>" % (gd(i), esc(c)))
    h += "</div></div>"
    h += "<div class='q'>" + qh("પ્ર.૮  અક્ષરો ગોઠવીને સાચો શબ્દ બનાવો.", "૩ ગુણ")
    h += "<div class='ogrid' style='grid-template-columns:repeat(2,1fr);row-gap:14px'>"
    for i, (letters, _) in enumerate(p["jumble"], 1):
        h += ("<div class='oitem'><span class='n'>%s.</span><span class='lt'>%s</span>"
              "<span>&rarr;</span><span class='wline'></span></div>" % (gd(i), esc(letters)))
    h += "</div></div>"
    h += "<div class='q'>" + qh("પ્ર.૯  ચિત્ર ઓળખો. તેનું નામ લખો.", "૨ ગુણ")
    h += "<div class='ogrid' style='grid-template-columns:repeat(2,1fr)'>"
    for i, (pic, _) in enumerate(p["write"], 1):
        h += ("<div class='oitem'><span class='n'>%s.</span>%s<span class='wline'></span></div>"
              % (gd(i), em(pic)))
    h += "</div></div>"
    h += "<div class='ft'>પત્ર %s &nbsp;-&nbsp; પાનું ૨ / ૨ &nbsp;-&nbsp; શાબાશ!</div>" % gd(n)
    return "<div class='page pb'>" + h + "</div>"


def _nm(pic):
    return "%s %s" % (em(pic), esc(NAMES[pic]))


def _key_block(n, p):
    h = "<div><h3>Paper %d</h3><ol style='list-style:none;padding:0'>" % n
    h += "<li><b>Q1</b> " + "; ".join("%s &rarr; %s" % (_nm(a), esc(c)) for a, _, c in p["circle"]) + "</li>"
    h += "<li><b>Q2</b> " + "; ".join("%s &rarr; %s" % (_nm(a), esc(b)) for a, b in p["match"]) + "</li>"
    h += "<li><b>Q3</b> " + "; ".join("%s (%d)" % (gd(c), c) for _, c, _ in p["count"]) + "</li>"
    h += "<li><b>Q4</b> " + "; ".join(esc(a) for _, _, a in p["word"]) + "</li>"
    h += "<li><b>Q5</b> %s</li>" % esc(" ".join(p["blank"]))
    h += "<li><b>Q6</b> %s</li>" % " ".join(gd(x) for x in p["nblank"])
    h += "<li><b>Q7</b> any real word using the letter, e.g. " + "; ".join(
        "%s: %s" % (esc(c), esc(s)) for c, s in p["make"]) + "</li>"
    h += "<li><b>Q8</b> " + "; ".join(esc(a) for _, a in p["jumble"]) + "</li>"
    h += "<li><b>Q9</b> " + "; ".join("%s %s" % (em(a), esc(b)) for a, b in p["write"]) + "</li>"
    return h + "</ol></div>"


def _key_pages():
    note = ("<p>Marking: Q1 one mark each; Q2 one mark per match; Q3 one mark each; Q4 one mark each; "
            "Q5 and Q6 half a mark per box; Q7, Q8 and Q9 one mark each. The word beside each picture "
            "is the name the paper expects. If your child calls a picture by another correct name, "
            "accept the first letter of that name. In Q7 accept any real word that uses the letter.</p>")
    blocks = [_key_block(i, p) for i, p in enumerate(PAPERS, 1)]
    return ["<div class='page key'><h2>Answer key for grown-ups (Gujarati Unit Test 2 practice)</h2>"
            + note + "".join(blocks[:3]) + "</div>",
            "<div class='page key'><h2>Answer key (continued)</h2>" + "".join(blocks[3:]) + "</div>"]


def build_html(answers=False):
    pages = []
    for i, p in enumerate(PAPERS, 1):
        pages += [_page_a(i, p), _page_b(i, p)]
    if answers:
        pages += _key_pages()
    return document(pages, FONT_GU)
