# -*- coding: utf-8 -*-
"""
Common & Proper Nouns — a print-at-home grammar practice worksheet for a ~7-year-old.

Same black line-art on white look as the activity books (reuses engine.page / bubble_title
/ CSS scaffold), but the pages are grammar exercises instead of puzzles.

Build:   python3 build.py nouns      -> output/nouns.html   (then bash render.sh nouns)
The build/qabuild/package scripts detect this module's build_html() automatically.

Convention used on every page:  O  circle = PROPER noun      ___  underline = COMMON noun

NOTE: no answer key is printed in the child's copy (project preference). A separate
grown-up answer sheet is available via build_html(answers=True)  (see qabuild.py / README).
"""
from engine import esc, FONT, CSS as BASE_CSS, page, bubble_title, star_path

TITLE = "COMMON & PROPER NOUNS"

# ----------------------------------------------------------------------------
# CONTENT DATA  (kept as data so the grown-up answer sheet can reuse it)
# ----------------------------------------------------------------------------
# a common noun  ->  an example proper noun for it
RULE_PAIRS = [
    ("a boy",   "Rohan"),
    ("a city",  "Delhi"),
    ("a dog",   "Rex"),
    ("a day",   "Monday"),
    ("a river", "Ganga"),
]

# Page: circle the proper noun in each pair (quick warm-up).  (common, proper)
PICK_PAIRS = [
    ("dog",     "Rex"),
    ("city",    "Delhi"),
    ("day",     "Monday"),
    ("river",   "Ganga"),
    ("girl",    "Anaya"),
    ("month",   "July"),
    ("boy",     "Rohan"),
    ("school",  "Delhi Public School"),
    ("pet",     "Simba"),
    ("country", "India"),
]

# Page: one clear common + one clear proper noun per sentence.  (sentence, proper, common)
SENTENCES = [
    ("Rohan lost his ball.",        "Rohan",   "ball"),
    ("My cat is named Simba.",      "Simba",   "cat"),
    ("The boy went to Delhi.",      "Delhi",   "boy"),
    ("Anaya has a new bag.",        "Anaya",   "bag"),
    ("My friend reads on Sunday.",  "Sunday",  "friend"),
    ("The girl met Maya.",          "Maya",    "girl"),
    ("Rohan swims in the pool.",    "Rohan",   "pool"),
    ("We saw a lion in Mysore.",    "Mysore",  "lion"),
    ("My sister is called Diya.",   "Diya",    "sister"),
    ("The team is from Chennai.",   "Chennai", "team"),
]

# Page: sort into two columns.  minimal pairs make the idea click (day/Monday, river/Ganga...)
SORT_COMMON = ["teacher", "park", "cat", "ball", "river", "city", "day", "mango"]
SORT_PROPER = ["Rohan", "Delhi", "Monday", "Simba", "Ganga", "Anaya", "June", "India"]
# fixed scrambled order for the printed word bank (deterministic)
SORT_BANK = ["river", "Rohan", "day", "Delhi", "cat", "Monday", "mango", "Ganga",
             "teacher", "Anaya", "city", "Simba", "ball", "June", "park", "India"]

# Page: capital letters.  single proper nouns written wrongly in small letters.
CAP_WORDS = [
    ("rohan",  "Rohan"),
    ("india",  "India"),
    ("monday", "Monday"),
    ("ganga",  "Ganga"),
    ("delhi",  "Delhi"),
    ("july",   "July"),
    ("anaya",  "Anaya"),
    ("chennai","Chennai"),
]
# whole sentences to rewrite correctly  (wrong, right)
CAP_SENTENCES = [
    ("my friend anaya is here.",   "My friend Anaya is here."),
    ("we go to school on monday.", "We go to school on Monday."),
    ("the river ganga is long.",   "The river Ganga is long."),
    ("rohan lives in mumbai.",     "Rohan lives in Mumbai."),
]

# Page: write your own proper noun for each common noun (answers vary)
GIVE_PROMPTS = ["a boy", "a girl", "a city", "a day",
                "a month", "a river", "your pet", "your school"]
# match a common noun to an example proper noun (answers can vary; this is the intended pairing)
MATCH_LEFT  = ["country", "month", "dog", "teacher"]
MATCH_RIGHT = ["July", "Rex", "India", "Mr Rao"]           # scrambled on the page
MATCH_KEY   = {"country": "India", "month": "July", "dog": "Rex", "teacher": "Mr Rao"}

FACTS = [
    "A proper noun always wears a Capital Letter hat — like Rohan, Delhi and Monday.",
    "Names of people, places, days, months and pets are proper nouns.",
    "A common noun names any one — boy, city, dog. It uses small letters "
    "(unless it starts a sentence).",
    "Days (Monday) and months (June) are always proper nouns!",
]

# ----------------------------------------------------------------------------
# ART
# ----------------------------------------------------------------------------
# cover: a "HELLO, my name is ___" badge  (a proper noun is a name!)
COVER_BADGE = """
<g fill='none' stroke='#111' stroke-linejoin='round' stroke-linecap='round'>
  <circle cx='100' cy='28' r='4.5' stroke-width='2.4' fill='#fff'/>
  <line x1='100' y1='32.5' x2='100' y2='46'/>
  <rect x='26' y='46' width='148' height='122' rx='14' stroke-width='3.2' fill='#fff'/>
  <path d='M26,78 v-18 a14,14 0 0 1 14,-14 h120 a14,14 0 0 1 14,14 v18 Z' stroke-width='3.2' fill='#fff'/>
  <line x1='26' y1='78' x2='174' y2='78' stroke-width='2.6'/>
  <text x='100' y='70' text-anchor='middle' font-family=%(f)r font-size='20'
        font-weight='800' letter-spacing='4' fill='#111' stroke='none'>HELLO</text>
  <text x='100' y='104' text-anchor='middle' font-family=%(f)r font-size='13.5'
        font-weight='700' fill='#111' stroke='none'>my name is</text>
  <line x1='42' y1='142' x2='158' y2='142' stroke-width='2.4'/>
  <text x='100' y='136' text-anchor='middle' font-family=%(f)r font-size='26'
        font-weight='800' fill='#111' stroke='none'>Rohan</text>
  <path d='%(s1)s' stroke-width='2' fill='#fff'/>
  <path d='%(s2)s' stroke-width='2' fill='#fff'/>
</g>
""" % {"f": FONT, "s1": star_path(48, 156, 8, 3.4), "s2": star_path(152, 156, 8, 3.4)}

# a capital A wearing a crown  = proper noun
CROWN_A = ("<svg viewBox='0 0 60 64' width='52'>"
           "<g fill='none' stroke='#111' stroke-width='2.6' stroke-linejoin='round' "
           "stroke-linecap='round'>"
           "<path d='M15,22 L21,13 L30,18 L39,13 L45,22 Z' fill='#fff'/>"
           "<line x1='15' y1='22' x2='45' y2='22'/>"
           "<circle cx='21' cy='13' r='1.7' fill='#111'/>"
           "<circle cx='30' cy='18' r='1.7' fill='#111'/>"
           "<circle cx='39' cy='13' r='1.7' fill='#111'/></g>"
           "<text x='30' y='57' text-anchor='middle' font-family=%r font-size='34' "
           "font-weight='800' fill='#111'>A</text></svg>" % FONT)
# a plain small 'a' in a box = common noun
PLAIN_A = ("<svg viewBox='0 0 60 60' width='52'><g fill='none' stroke='#111' "
           "stroke-width='2.6' stroke-linejoin='round'>"
           "<rect x='13' y='15' width='34' height='34' rx='7' fill='#fff'/>"
           "<text x='30' y='43' text-anchor='middle' font-family=%r font-size='30' "
           "font-weight='800' fill='#111' stroke='none'>a</text></g></svg>" % FONT)

CORNER = ("<svg viewBox='-12 -12 24 24' width='100%%' height='100%%'>"
          "<path d='%s' fill='#fff' stroke='#111' stroke-width='1.6' "
          "stroke-linejoin='round'/></svg>" % star_path(0, 0, 10, 4.4))

# ----------------------------------------------------------------------------
# EXTRA CSS  (appended after the engine's base CSS)
# ----------------------------------------------------------------------------
GRAMMAR_CSS = """
.lead { font-size:13.5pt; text-align:center; margin:0 0 12px; font-weight:600; }
.legendbar { text-align:center; font-size:12pt; font-weight:700; margin:2px 0 12px; }
.legendbar b { letter-spacing:.02em; }
.cards { display:grid; grid-template-columns:1fr 1fr; gap:16px; }
.card { border:2.6px solid #111; border-radius:16px; padding:12px 14px; }
.card.dash { border-style:dashed; }
.card .ch { display:flex; align-items:center; gap:10px; margin-bottom:6px; }
.card h3 { margin:0; font-size:14pt; letter-spacing:.03em; }
.card p { margin:0 0 8px; font-size:12.5pt; line-height:1.45; }
.card .exs { display:flex; flex-wrap:wrap; gap:6px 8px; }
.chip { border:2px solid #111; border-radius:999px; padding:3px 12px; font-size:13pt;
        font-weight:700; background:#fff; }
.chip.cap { border-width:2.6px; }
.chart { margin:14px auto 0; border-collapse:separate; border-spacing:0; width:88%; }
.chart td { font-size:14.5pt; font-weight:700; padding:7px 12px; text-align:center; }
.chart td.c { border:2px solid #111; border-radius:10px; }
.chart td.p { border:2.6px solid #111; border-radius:10px; }
.chart td.arw { border:none; font-weight:800; font-size:15pt; width:44px; }
.chart tr td { padding-top:9px; }
.tip { border:2.4px dashed #111; border-radius:14px; padding:10px 14px; margin-top:14px;
       font-size:12.5pt; font-weight:600; text-align:center; }
.tip b { font-weight:800; }

ol.numlist { list-style:none; margin:0; padding:0; counter-reset:q; }
ol.numlist li { counter-increment:q; font-size:15.5pt; line-height:2.0; margin-bottom:9px; }
ol.numlist li::before { content:counter(q) ".\\00a0\\00a0"; font-weight:800; }

.pick { list-style:none; margin:0; padding:0; display:grid; grid-template-columns:1fr 1fr;
        gap:11px 26px; }
.pick li { counter-increment:q; font-size:15.5pt; font-weight:700; display:flex;
           align-items:center; gap:10px; }
.pick { counter-reset:q; }
.pick li::before { content:counter(q) "."; font-weight:800; width:22px; }
.pick .w { border:2px solid #111; border-radius:10px; padding:5px 0; text-align:center;
           flex:1; background:#fff; }

.bank { border:2.6px solid #111; border-radius:14px; padding:12px 14px; margin:0 0 14px;
        display:flex; flex-wrap:wrap; gap:9px 12px; justify-content:center; }
.bank span { font-size:14pt; font-weight:700; border:1.8px solid #111; border-radius:8px;
             padding:4px 12px; background:#fff; }
.sortgrid { display:grid; grid-template-columns:1fr 1fr; gap:18px; }
.sortcol h3 { text-align:center; margin:0 0 8px; font-size:13.5pt; letter-spacing:.04em;
              border:2.4px solid #111; border-radius:10px; padding:5px; }
.sortcol.proper h3 { border-width:3px; }

.wline { border-bottom:2.2px solid #111; height:0.40in; }
.rewrite { display:grid; grid-template-columns:1fr 1fr; gap:12px 26px; margin:0 0 6px; }
.rewrite .row { display:flex; align-items:flex-end; gap:10px; font-size:15pt; }
.rewrite .given { font-weight:700; min-width:92px; }
.rewrite .arw { font-weight:800; }
.rewrite .blank { flex:1; border-bottom:2.2px solid #111; height:0.30in; }
.subh { font-size:12.5pt; font-weight:800; letter-spacing:.05em; text-transform:uppercase;
        margin:12px 0 8px; }
.capsent { font-size:14pt; margin:0 0 2px; font-weight:600; }

.give { list-style:none; margin:0; padding:0; display:grid; grid-template-columns:1fr 1fr;
        gap:14px 26px; }
.give li { display:flex; align-items:flex-end; gap:10px; font-size:15pt; font-weight:700; }
.give li .lbl { min-width:96px; }
.give li .blank { flex:1; border-bottom:2.2px solid #111; height:0.30in; }
.match { display:grid; grid-template-columns:1fr 1fr; gap:0 1.2in; margin-top:6px; }
.match ul { list-style:none; margin:0; padding:0; }
.match li { font-size:15.5pt; font-weight:700; padding:11px 0; display:flex; align-items:center; }
.match .r li { justify-content:flex-end; }
.match .dot { width:12px; height:12px; border:2.4px solid #111; border-radius:50%;
              background:#fff; }
.match .l .dot { margin-left:12px; }
.match .r .dot { margin-right:12px; }

.drawbox { border:2.6px solid #111; border-radius:16px; flex:1 1 auto; min-height:2.6in;
           position:relative; }
.drawbox .cap { position:absolute; top:8px; left:0; right:0; text-align:center;
                font-size:11.5pt; font-weight:700; color:#333; }
.tagline { display:flex; gap:26px; margin-top:14px; }
.tagline .t { flex:1; font-size:13pt; font-weight:700; }
.tagline .blank { display:block; border-bottom:2.2px solid #111; height:0.34in; margin-top:8px; }

.akcols { columns:2; font-size:11.5pt; line-height:1.5; }
.akcols p { margin:0 0 5px; break-inside:avoid; }
.akcols b { font-weight:800; }
"""


def document(pages):
    css = BASE_CSS.replace("__FONT__", FONT) + GRAMMAR_CSS
    return ("<!doctype html><html><head><meta charset='utf-8'><style>" + css +
            "</style></head><body>" + "".join(pages) + "</body></html>")


LEGEND = ("<div class='legendbar'><b>O circle</b> the <b>proper noun</b> "
          "&nbsp;·&nbsp; <b>___ underline</b> the <b>common noun</b></div>")

# ----------------------------------------------------------------------------
# PAGES
# ----------------------------------------------------------------------------
def p_cover():
    body = (
      "<div class='center' style='flex:1;flex-direction:column'>"
      "<svg viewBox='0 0 200 200' width='60%' style='max-height:4.4in'>" + COVER_BADGE + "</svg>"
      "<div style='font-size:14pt;font-weight:700;letter-spacing:.08em;margin-top:8px'>"
      "A GRAMMAR PRACTICE BOOK</div>"
      "<div style='font-size:12pt;font-weight:700;margin-top:2px'>"
      "Naming words for people, places, animals &amp; things</div>"
      "</div>"
      "<div class='namelines'>"
      "<div class='line'>This book belongs to: <span class='rule'></span></div>"
      "<div class='line' style='font-weight:600;font-size:13pt'>Ages 6–8 "
      "&nbsp;&nbsp; Date: <span class='rule' style='max-width:150px'></span></div>"
      "</div>"
    )
    return page(TITLE, "A Naming-Words Practice Book", body, "Made with love ❤  •  Print me!", CORNER)


def p_learn():
    common_chips = "".join("<span class='chip'>%s</span>" % esc(w)
                           for w in ["boy", "city", "dog", "day", "river"])
    proper_chips = "".join("<span class='chip cap'>%s</span>" % esc(w)
                           for w in ["Rohan", "Delhi", "Rex", "Monday", "Ganga"])
    rows = ""
    for c, p in RULE_PAIRS:
        rows += ("<tr><td class='c'>%s</td><td class='arw'>&#8594;</td>"
                 "<td class='p'>%s</td></tr>" % (esc(c), esc(p)))
    body = (
      "<p class='lead'>A <b>noun</b> is a naming word — a person, place, animal or thing.</p>"
      "<div class='cards'>"
        "<div class='card'>"
          "<div class='ch'>" + PLAIN_A + "<h3>Common noun</h3></div>"
          "<p>Names <b>any</b> person, place, animal or thing. It uses small letters.</p>"
          "<div class='exs'>" + common_chips + "</div>"
        "</div>"
        "<div class='card'>"
          "<div class='ch'>" + CROWN_A + "<h3>Proper noun</h3></div>"
          "<p>The <b>special</b> name of one. It always starts with a "
          "<b>Capital Letter</b>.</p>"
          "<div class='exs'>" + proper_chips + "</div>"
        "</div>"
      "</div>"
      "<table class='chart'>" + rows + "</table>"
      "<div class='tip'>Say it like this: a common noun is <b>a</b> dog… a proper noun is "
      "<b>the dog's name</b>, <b>Rex</b>. 🐕</div>"
    )
    return page(TITLE, "Let's Learn the Rule", body, "Learn the Rule", CORNER)


def p_pick():
    items = ""
    for c, p in PICK_PAIRS:
        items += ("<li><span class='w'>%s</span><span class='w'>%s</span></li>"
                  % (esc(c), esc(p)))
    body = (
      "<p class='instr'>Circle the <b>proper noun</b> in each pair. "
      "<small>The special name — it starts with a Capital Letter.</small></p>"
      "<ol class='pick'>" + items + "</ol>"
    )
    return page(TITLE, "Circle the Proper Noun", body, "Warm-up", CORNER)


def p_circle():
    items = "".join("<li>%s</li>" % esc(s) for s, pr, cm in SENTENCES)
    body = (
      "<p class='instr'>Read each sentence. Circle the proper noun and underline the "
      "common noun. <small>One of each is hiding in every sentence.</small></p>"
      + LEGEND +
      "<ol class='numlist'>" + items + "</ol>"
    )
    # subtitle is HTML-escaped by engine.page(), so pass a literal & (not &amp;)
    return page(TITLE, "Circle & Underline", body, "Nouns in Sentences", CORNER)


def p_sort():
    bank = "".join("<span>%s</span>" % esc(w) for w in SORT_BANK)
    lines = "".join("<div class='wline'></div>" for _ in range(8))
    body = (
      "<p class='instr'>Sort the words from the box into the right column. "
      "<small>Remember: proper nouns wear a Capital Letter.</small></p>"
      "<div class='bank'>" + bank + "</div>"
      "<div class='sortgrid'>"
        "<div class='sortcol'><h3>Common nouns</h3>" + lines + "</div>"
        "<div class='sortcol proper'><h3>Proper nouns</h3>" + lines + "</div>"
      "</div>"
    )
    return page(TITLE, "Sort It Out", body, "Two Columns", CORNER)


def p_capitals():
    rows = ""
    for wrong, right in CAP_WORDS:
        rows += ("<div class='row'><span class='given'>%s</span>"
                 "<span class='arw'>&#8594;</span><span class='blank'></span></div>"
                 % esc(wrong))
    sents = ""
    for wrong, right in CAP_SENTENCES:
        sents += ("<p class='capsent'>%s</p><div class='wline' "
                  "style='height:0.34in'></div>" % esc(wrong))
    body = (
      "<p class='instr'>Proper nouns need a <b>Capital Letter</b>. Write each one the "
      "right way. <small>Fix the small letter at the start.</small></p>"
      "<div class='rewrite'>" + rows + "</div>"
      "<div class='subh'>Now fix the whole sentence</div>"
      + sents
    )
    return page(TITLE, "Capital Letters", body, "Fix the Capitals", CORNER)


def p_give():
    gives = ""
    for w in GIVE_PROMPTS:
        gives += ("<li><span class='lbl'>%s</span><span class='blank'></span></li>"
                  % esc(w))
    left = "".join("<li>%s<span class='dot'></span></li>" % esc(w) for w in MATCH_LEFT)
    right = "".join("<li><span class='dot'></span>%s</li>" % esc(w) for w in MATCH_RIGHT)
    body = (
      "<p class='instr'>Write your own <b>proper noun</b> for each common noun. "
      "<small>Any special name works — start it with a Capital Letter!</small></p>"
      "<ul class='give'>" + gives + "</ul>"
      "<div class='subh'>Match each common noun to a proper noun (draw a line)</div>"
      "<div class='match'>"
        "<ul class='l'>" + left + "</ul>"
        "<ul class='r'>" + right + "</ul>"
      "</div>"
    )
    return page(TITLE, "Your Turn", body, "Write &amp; Match", CORNER)


def p_create():
    body = (
      "<p class='instr'>Write 2 sentences. Use one common noun and one proper noun in "
      "each. <small>Circle the proper noun and underline the common noun!</small></p>"
      "<div class='wline'></div><div class='wline'></div>"
      "<div class='wline'></div><div class='wline'></div>"
      "<div class='subh'>Draw yourself</div>"
      "<div class='drawbox'><div class='cap'>Draw a picture of you here</div></div>"
      "<div class='tagline'>"
        "<div class='t'>My name (proper noun): <span class='blank'></span></div>"
        "<div class='t'>One word about me (common noun): <span class='blank'></span></div>"
      "</div>"
    )
    return page(TITLE, "Write & Draw", body, "Create", CORNER)


def p_answers():
    # Grown-up answer sheet — NOT included in the child's printed copy by default.
    a1 = " &nbsp; ".join("<b>%d.</b> %s" % (i, esc(p))
                         for i, (c, p) in enumerate(PICK_PAIRS, 1))
    a2 = ""
    for i, (s, pr, cm) in enumerate(SENTENCES, 1):
        a2 += ("<p><b>%d.</b> proper = <b>%s</b>, common = <u>%s</u></p>"
               % (i, esc(pr), esc(cm)))
    a3 = ("<p><b>Common:</b> %s</p><p><b>Proper:</b> %s</p>"
          % (", ".join(esc(w) for w in SORT_COMMON),
             ", ".join(esc(w) for w in SORT_PROPER)))
    a4 = " &nbsp; ".join("%s&#8594;<b>%s</b>" % (esc(w), esc(r)) for w, r in CAP_WORDS)
    a4b = "".join("<p>&#8594; %s</p>" % esc(r) for w, r in CAP_SENTENCES)
    a5 = " &nbsp; ".join("%s&#8594;<b>%s</b>" % (esc(k), esc(v)) for k, v in MATCH_KEY.items())
    body = (
      "<p class='instr' style='margin-bottom:8px'>For grown-ups — no peeking! 😊 "
      "<small>The “Your Turn”, drawing and write-a-sentence pages are open — answers will vary.</small></p>"
      "<div class='akcols'>"
        "<p><b>Circle the Proper Noun:</b> " + a1 + "</p>"
        "<p><b>Circle &amp; Underline:</b></p>" + a2 +
        "<p><b>Sort It Out:</b></p>" + a3 +
        "<p><b>Capital Letters:</b> " + a4 + "</p>" + a4b +
        "<p><b>Match (example):</b> " + a5 + " &nbsp;(other answers can vary)</p>"
      "</div>"
    )
    return page(TITLE, "Answer Key", body, "Answers", CORNER)


ORDER = [p_cover, p_learn, p_pick, p_circle, p_sort, p_capitals, p_give, p_create]


def build_html(answers=False):
    pages = [b() for b in ORDER]
    if answers:
        pages.append(p_answers())
    return document(pages)


if __name__ == "__main__":
    import os
    os.makedirs("output", exist_ok=True)
    with open("output/nouns.html", "w") as f:
        f.write(build_html())
    print("wrote output/nouns.html")
