# -*- coding: utf-8 -*-
"""English Fun — subject workbook (phonics, words, sentences, reading, writing)."""
from engine import rays, ribbon, star_path
from wb_engine import (document, page, p_cover, sec, instr, match_cols, ruled_rows,
                       blankline, FONT)

T = "ENGLISH FUN"
S = "English Practice Workbook"
FOOT = "English Fun  •  Page %d"

EMBLEM = ("""
<g fill='none' stroke='#111' stroke-width='2.6' stroke-linejoin='round' stroke-linecap='round'>
  <circle cx='100' cy='100' r='86'/><circle cx='100' cy='100' r='77'/>
  %s
  <!-- open book -->
  <path d='M100,70 C86,60 64,60 52,66 L52,124 C64,118 86,118 100,128
           C114,118 136,118 148,124 L148,66 C136,60 114,60 100,70 Z' fill='#fff'/>
  <path d='M100,70 L100,128'/>
  <path d='M60,76 h30 M60,86 h30 M60,96 h30 M60,106 h26' stroke-width='1.8'/>
  <path d='M110,76 h30 M110,86 h30 M110,96 h30 M110,106 h26' stroke-width='1.8'/>
  <g font-family=%r font-weight='800' fill='#111' stroke='none' text-anchor='middle'>
    <text x='100' y='52' font-size='24'>A B C</text>
  </g>
  <path d='%s' fill='#fff'/>
  %s
</g>
""" % (rays(100, 100, 58, 72, 24, 1.6), FONT, star_path(100, 148, 9, 4),
       ribbon(100, 168, 112, "I ❤ READING")))


def p2_phonics():
    words = [("_pple", "a"), ("_all", "b"), ("_at", "c"), ("_og", "d"),
             ("_gg", "e"), ("_ish", "f"), ("_oat", "g"), ("_en", "h")]
    grid = "<div style='display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:10px 20px'>"
    for w, _ in words:
        grid += ("<div class='mcq' style='font-size:17pt;text-align:center'>"
                 "<span class='bigblank' style='width:42px;height:34px'></span>%s</div>"
                 % w.lstrip("_"))
    grid += "</div>"
    bank = ("<div class='wordbox'>" +
            "".join("<span>%s</span>" % l for _, l in words) + "</div>")
    vowels = (
      "<div class='mcq' style='text-align:center;font-size:17pt;letter-spacing:.08em'>"
      "sun &nbsp;·&nbsp; cake &nbsp;·&nbsp; milk &nbsp;·&nbsp; frog &nbsp;·&nbsp; "
      "jump &nbsp;·&nbsp; tree &nbsp;·&nbsp; ship &nbsp;·&nbsp; hand</div>"
      "<div style='text-align:center;font-size:12pt;font-weight:600;margin-top:2px'>"
      "(The vowels are:  a &nbsp; e &nbsp; i &nbsp; o &nbsp; u)</div>")
    ends = (
      "<div class='mcq' style='text-align:center;font-size:16pt'>"
      "su__ &nbsp;&nbsp; be__ &nbsp;&nbsp; cu__ &nbsp;&nbsp; pi__ &nbsp;&nbsp; ha__</div>"
      "<div class='wordbox'><span>n</span><span>d</span><span>p</span><span>g</span>"
      "<span>t</span></div>")
    body = (instr("Write the missing first letter.", "Use the letter bank to help you.")
            + grid + bank
            + sec("2", "Circle the vowels", "circle every a, e, i, o, u you can find")
            + vowels
            + sec("3", "Ending sounds", "write the missing last letter")
            + ends)
    return page(T, "Letter Sounds", body, FOOT % 2)


def p3_sightwords():
    words = ["the", "and", "said", "have", "they", "what"]
    rows = ruled_rows(6, texts=[w + "   " + w + "   " + w for w in words], row_h=58, gap=13)
    body = (instr("Trace each word, then write it two more times.",
                  "These are super-words — you see them everywhere!")
            + rows
            + sec("2", "Use it!", "write one sentence using the word “they”")
            + ruled_rows(1, texts=[""], row_h=58))
    return page(T, "Sight Words", body, FOOT % 3)


def p4_nouns():
    sents = [
      "The <b>dog</b> runs in the park.",
      "My sister eats a mango.",
      "The teacher reads a book.",
      "A bird sits on the tree.",
    ]
    s_html = "".join("<div class='mcq'>%d. %s</div>" % (i+1, s.replace("<b>", "").replace("</b>", ""))
                     for i, s in enumerate(sents))
    sort_words = "doctor · school · cow · chair · farmer · garden · parrot · spoon"
    table = (
      "<div class='wordbox'>%s</div>"
      "<table class='numgrid' style='margin:8px auto'>"
      "<tr><td style='width:1.6in;height:.4in'><b>Person</b></td>"
      "<td style='width:1.6in'><b>Place</b></td>"
      "<td style='width:1.6in'><b>Animal</b></td>"
      "<td style='width:1.6in'><b>Thing</b></td></tr>"
      "<tr><td style='height:.55in'></td><td></td><td></td><td></td></tr>"
      "<tr><td style='height:.55in'></td><td></td><td></td><td></td></tr>"
      "</table>" % " &nbsp;·&nbsp; ".join(sort_words.split(" · ")))
    body = (instr("Naming words! Circle all the naming words (nouns).",
                  "A naming word is a person, place, animal or thing.")
            + s_html
            + sec("2", "Sort the words", "write each word in the right column")
            + table)
    return page(T, "Naming Words", body, FOOT % 4)


def p5_opposites():
    pairs = [("big", "small"), ("hot", "cold"), ("day", "night"), ("fast", "slow"),
             ("happy", "sad"), ("open", "shut"), ("up", "down"), ("full", "empty")]
    write = (
      "<div class='mcq'>1. The opposite of <b>tall</b> is %s</div>"
      "<div class='mcq'>2. The opposite of <b>wet</b> is %s</div>"
      % (blankline(120), blankline(120)))
    body = (instr("Match each word to its opposite.", "Draw a line from dot to dot.")
            + match_cols(pairs, seed=5)
            + sec("2", "Write the opposite") + write)
    return page(T, "Opposites", body, FOOT % 5)


def p6_plurals():
    plu = "<div style='display:grid;grid-template-columns:1fr 1fr;gap:8px 40px'>"
    for w in ["cat", "book", "star", "mango", "bus", "box"]:
        plu += ("<div class='mcq' style='font-size:15.5pt'>one %s → many %s</div>"
                % (w, blankline(110)))
    plu += "</div>"
    aan = "<div style='display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px 22px'>"
    for w in ["apple", "ball", "egg", "dog", "umbrella", "kite"]:
        aan += ("<div class='mcq' style='font-size:15.5pt;text-align:center'>%s %s</div>"
                % (blankline(52), w))
    aan += "</div>"
    hint = ("<div style='text-align:center;font-size:12pt;font-weight:600;margin:2px 0 4px'>"
            "Use <b>an</b> before a, e, i, o, u sounds — use <b>a</b> before the rest.</div>")
    body = (instr("Make it many! Write the plural.",
                  "Most words just add -s.  Watch out: bus → buses, box → boxes, "
                  "mango → mangoes!")
            + plu
            + sec("2", "A or An?", "write a or an before each word")
            + hint + aan)
    return page(T, "One and Many · A or An", body, FOOT % 6)


def p7_sentences():
    jumbles = [
      "is / sun / hot / The / .",
      "like / I / mangoes / .",
      "school / We / to / go / .",
      "cat / The / milk / drinks / .",
    ]
    j_html = ""
    for i, j in enumerate(jumbles):
        j_html += ("<div class='mcq'>%d. &nbsp;<b>%s</b></div>" % (i+1, j)
                   + ruled_rows(1, [""], row_h=52, gap=8))
    fix = ("<div class='mcq'>1. &nbsp;<b>i like to play cricket</b></div>"
           + ruled_rows(1, [""], row_h=52, gap=8)
           + "<div class='mcq'>2. &nbsp;<b>my friend is kind</b></div>"
           + ruled_rows(1, [""], row_h=52, gap=8))
    body = (instr("Sentence scramble! Put the words in order and write the sentence.",
                  "Start with a capital letter. End with a full stop.")
            + j_html
            + sec("2", "Fix it!", "rewrite with a capital letter and a full stop")
            + fix)
    return page(T, "Make a Sentence", body, FOOT % 7)


def p8_reading():
    story = (
      "<div class='story'>Bruno is a small brown dog. He lives with Meera. "
      "Every morning they run in the park. Bruno loves to chase his red ball. "
      "One day the ball rolled into the pond! Bruno jumped in with a big splash "
      "and brought it back. Meera laughed and gave him a biscuit.</div>")
    qs = ""
    for i, q in enumerate([
        "What is the dog's name?",
        "What colour is the ball?",
        "Where did the ball roll?",
        "What did Meera give Bruno?"]):
        qs += ("<div class='mcq'>%d. %s</div>" % (i+1, q)) + ruled_rows(1, [""], row_h=46, gap=6)
    tf = ("<div class='mcq'>1. Bruno is a cat. &nbsp; <span class='opt'>True</span> "
          "<span class='opt'>False</span></div>"
          "<div class='mcq'>2. Bruno jumped into the pond. &nbsp; <span class='opt'>True</span> "
          "<span class='opt'>False</span></div>")
    body = (instr("Read the story slowly. Then answer the questions.")
            + story + qs
            + sec("2", "True or false?", "circle the right answer") + tf)
    return page(T, "Reading Time", body, FOOT % 8)


def p9_rhymes():
    pairs = [("cat", "hat"), ("star", "car"), ("tree", "bee"),
              ("sun", "fun"), ("cake", "lake"), ("king", "ring")]
    own = ("<div class='mcq'>1. dog &nbsp;→&nbsp; %s &nbsp;&nbsp;&nbsp; "
           "2. pen &nbsp;→&nbsp; %s &nbsp;&nbsp;&nbsp; 3. ball &nbsp;→&nbsp; %s</div>"
           % (blankline(110), blankline(110), blankline(110)))
    poem = (
      "<div class='story' style='text-align:center'>One, two — tie my shoe.<br>"
      "Three, four — shut the %s.<br>"
      "Five, six — pick up %s.</div>"
      % (blankline(110), blankline(110)))
    body = (instr("Match the rhyming words.", "Rhyming words end with the same sound.")
            + match_cols(pairs, seed=9)
            + sec("2", "Your turn!", "write a word that rhymes") + own
            + sec("3", "Finish the rhyme", "hint: door … sticks") + poem)
    return page(T, "Rhyme Time", body, FOOT % 9)


def p10_picture():
    scene = """
<g fill='none' stroke='#111' stroke-width='2' stroke-linejoin='round' stroke-linecap='round'>
  <circle cx='170' cy='26' r='10'/>
  <g stroke-width='1.5'>
    <line x1='170' y1='8' x2='170' y2='13'/><line x1='170' y1='39' x2='170' y2='44'/>
    <line x1='152' y1='26' x2='157' y2='26'/><line x1='183' y1='26' x2='188' y2='26'/>
    <line x1='157' y1='13' x2='161' y2='17'/><line x1='179' y1='35' x2='183' y2='39'/>
    <line x1='183' y1='13' x2='179' y2='17'/><line x1='161' y1='35' x2='157' y2='39'/>
  </g>
  <path d='M28,90 q-16,-2 -14,-16 q2,-12 14,-12 q4,-14 18,-12 q12,2 14,12 q12,0 12,14
           q0,12 -12,14 Z' transform='translate(8,-34)'/>
  <rect x='52' y='56' width='7' height='34' />
  <path d='M10,92 H190'/>
  <circle cx='104' cy='60' r='8'/>
  <path d='M104,68 L104,82 M104,72 L96,78 M104,72 L112,78 M104,82 L98,92 M104,82 L110,92'/>
  <circle cx='134' cy='78' r='7'/>
  <path d='M134,85 L134,92 M134,87 L128,84 M134,87 L141,83'/>
  <circle cx='122' cy='66' r='5'/>
</g>"""
    bank = ("<div class='wordbox'><span>park</span><span>sun</span><span>tree</span>"
            "<span>ball</span><span>boy</span><span>girl</span><span>play</span>"
            "<span>happy</span></div>")
    body = (instr("Look at the picture. Write 3 sentences about it.",
                  "Use the word bank. Remember capital letters and full stops!")
            + "<div class='center'><svg viewBox='0 0 200 100' width='68%' "
              "style='max-height:2.5in'>" + scene + "</svg></div>"
            + bank
            + ruled_rows(3, ["", "", ""], row_h=62, gap=18))
    return page(T, "Look and Write", body, FOOT % 10)


def build():
    pages = [
        p_cover(T, S, EMBLEM, tag="ENGLISH PRACTICE WORKBOOK",
                tag2="Sounds · Words · Sentences · Reading · Writing"),
        p2_phonics(), p3_sightwords(), p4_nouns(), p5_opposites(),
        p6_plurals(), p7_sentences(), p8_reading(), p9_rhymes(), p10_picture(),
    ]
    return document(pages)
