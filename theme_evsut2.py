# -*- coding: utf-8 -*-
"""
EVS Unit Test 2 — five practice papers for Grade 1.

Syllabus (school circular, Unit Test 2):  Ch.5 Our Food, Ch.7 Houses Around Us,
Ch.8 Clothes We Wear.   25 marks per paper, in the school's paper style:

  Section A (Objective, 12):  Q1 MCQ 3 . Q2 Fill in the blanks 3 . Q3 True/False 3 . Q4 Sort 3
  Section B (Subjective, 13): Q5 one sentence 4x1 . Q6 one or two sentences 3x2 . Q7 situation 3

All questions are written for this project (they test the chapters' ideas; none are
copied from the textbook's exercises). Each paper is 2 pages: Section A, then Section B.

Build:   python3 build.py evsut2     -> output/evsut2.html   (then bash render.sh evsut2)
Grown-up answer key (not in the child's copy):  python3 qabuild.py evsut2
"""
from engine import esc, FONT

SYLLABUS = "Ch 5 Our Food  •  Ch 7 Houses Around Us  •  Ch 8 Clothes We Wear"

# ----------------------------------------------------------------------------
# CONTENT
#   mcq:  (question, [options], index of answer)
#   fib:  bank = words in the box (one extra);  items = (sentence with ___, answer)
#   tf:   (statement, True/False)
#   sort: (left heading, right heading, bank order, left answers, right answers)
#   one:  (question, sample answer)        two: (question, sample answer)
#   sit:  (story, [questions], sample answer)
# ----------------------------------------------------------------------------
PAPERS = [
  dict(
    mcq=[("Which meal do we eat in the morning?", ["breakfast", "lunch", "dinner"], 0),
         ("A strong house made of bricks and cement is a ___ house.", ["kuchcha", "pucca", "mud"], 1),
         ("Which clothes keep us warm in winter?", ["cotton clothes", "a raincoat", "woollen clothes"], 2)],
    bank=["uniform", "caves", "energy", "kitchen"],
    fib=[("Food gives us ___ to work and play.", "energy"),
         ("We cook our food in the ___.", "kitchen"),
         ("Children wear a ___ to school.", "uniform")],
    tf=[("We get milk and eggs from plants.", False),
        ("A house keeps us safe from rain and wind.", True),
        ("We get cotton from the cotton plant.", True)],
    sort=("Food from PLANTS", "Food from ANIMALS",
          ["rice", "egg", "mango", "milk", "wheat", "meat"],
          ["rice", "mango", "wheat"], ["egg", "milk", "meat"]),
    one=[("How many meals do most of us eat in a day?", "We eat three meals in a day."),
         ("Name any two things that are made from milk.", "Any two: curd, butter, ghee, paneer, cheese."),
         ("In which room do we sleep and rest?", "We sleep and rest in the bedroom."),
         ("Name one thing that keeps us dry in the rain.", "Any one: raincoat, umbrella, gumboots.")],
    two=[("Why does a small baby eat only soft food?",
          "A baby has no teeth, so it cannot chew. It drinks milk and eats soft food."),
         ("Why do houses on the mountains have sloping roofs?",
          "So that snow and rain can slide off the roof easily."),
         ("Why do we wear cotton clothes in summer?",
          "Cotton clothes are light. They keep our body cool when it is hot.")],
    sit=("Riya's mother cut an apple in the morning and left it open on the table. "
         "In the evening, flies are sitting on it. Riya is hungry.",
         ["Should Riya eat this apple?", "Why?", "What should she eat instead?"],
         "No. The cut fruit was left uncovered for a long time and is not fresh; it can make her "
         "ill. She should eat a fresh fruit that has been washed well."),
  ),
  dict(
    mcq=[("Which of these is made from milk?", ["paneer", "egg", "rice"], 0),
         ("Where do we take a bath?", ["kitchen", "bedroom", "bathroom"], 2),
         ("We get wool from the hair of a ___.", ["cow", "sheep", "silkworm"], 1)],
    bank=["dustbin", "dinner", "silkworms", "lunch"],
    fib=[("We eat ___ in the afternoon.", "lunch"),
         ("We throw waste in a ___.", "dustbin"),
         ("We get silk from ___.", "silkworms")],
    tf=[("We should wash fruits before we eat them.", True),
        ("A kuchcha house is stronger than a pucca house.", False),
        ("We wear woollen clothes in summer.", False)],
    sort=("PUCCA house is made of", "KUCHCHA house is made of",
          ["bricks", "mud", "cement", "straw", "steel", "dry grass"],
          ["bricks", "cement", "steel"], ["mud", "straw", "dry grass"]),
    one=[("Which is the last meal of the day?", "Dinner is the last meal of the day."),
         ("Name one food that we can eat raw.", "Any one: a fruit (apple, banana...), nuts, peas."),
         ("What do we call a house made of mud and straw?", "It is called a kuchcha house (a hut)."),
         ("What do we call the special clothes people wear to work?", "They are called a uniform.")],
    two=[("Why should we not eat stale food?",
          "Stale food is not fresh. It can make us fall ill."),
         ("Why should a dustbin be kept covered?",
          "A covered dustbin keeps flies away. It keeps the house clean."),
         ("How do we take care of our clothes?",
          "We wash them with soap and water to remove dirt. Then we iron them.")],
    sit=("After a birthday party, Aarav's room has wrappers, paper cups and toys all over the floor.",
         ["What two things should Aarav do?", "Why should we keep our house clean?"],
         "He should throw the wrappers and cups in the dustbin and put his toys back in their "
         "proper place. We keep our house clean to stay healthy."),
  ),
  dict(
    mcq=[("Which of these must be cooked before we eat it?", ["banana", "rice", "apple"], 1),
         ("Long, long ago, people lived in ___.", ["caves", "bungalows", "tall buildings"], 0),
         ("What do we wear on our feet when it rains?", ["a sweater", "gumboots", "a cap"], 1)],
    bank=["cool", "animals", "hot", "bedroom"],
    fib=[("Milk, eggs and meat come from ___.", "animals"),
         ("We sleep in the ___.", "bedroom"),
         ("Cotton clothes keep us ___.", "cool")],
    tf=[("A small baby can eat hard food like nuts.", False),
        ("Plants make a house look beautiful.", True),
        ("A school uniform tells us which school a child goes to.", True)],
    sort=("SUMMER clothes", "WINTER clothes",
          ["sweater", "cotton T-shirt", "woollen cap", "shorts", "jacket", "cotton frock"],
          ["cotton T-shirt", "shorts", "cotton frock"], ["sweater", "woollen cap", "jacket"]),
    one=[("Name one special food that is made on a festival.",
          "Any one: sewian (Eid), gujiya (Diwali), cake (Christmas)."),
         ("Name two animals that give us milk.", "Any two: cow, goat, buffalo, camel, yak."),
         ("What is the top part of a house called?", "It is called the roof."),
         ("From where do we get silk?", "We get silk from silkworms.")],
    two=[("Why do we need food?",
          "Food helps us to grow. It gives us energy and keeps us strong and healthy."),
         ("Why do we need a house?",
          "A house keeps us safe. It protects us from heat, cold, wind, rain, animals and thieves."),
         ("Why do children wear a uniform to school?",
          "The uniform shows which school the child goes to. All children look neat and the same.")],
    sit=("It is a very cold winter morning. Kabir wants to go out to play in a thin cotton "
         "T-shirt and shorts.",
         ["Is Kabir wearing the right clothes?", "What should he wear?", "Why?"],
         "No. He should wear woollen clothes like a sweater, a jacket and a cap, because "
         "woollen clothes keep the body warm."),
  ),
  dict(
    mcq=[("Which of these comes from a plant?", ["egg", "milk", "wheat"], 2),
         ("We eat our meals in the ___ room.", ["dining", "bath", "bed"], 0),
         ("A fine, smooth cloth worn on special days is ___.", ["silk", "wool", "plastic"], 0)],
    bank=["thatched", "soap", "weak", "strong"],
    fib=[("Good food makes us ___ and healthy.", "strong"),
         ("A roof made of dry straw and grass is a ___ roof.", "thatched"),
         ("We wash our clothes with ___ and water.", "soap")],
    tf=[("Curd and butter are made from eggs.", False),
        ("We sit with our guests in the drawing room.", True),
        ("Shoes protect our feet.", True)],
    sort=("Can be eaten RAW", "Must be COOKED",
          ["apple", "rice", "banana", "potato", "nuts", "wheat"],
          ["apple", "banana", "nuts"], ["rice", "potato", "wheat"]),
    one=[("Which meal do we eat in the afternoon?", "We eat lunch in the afternoon."),
         ("What should we do to fruits and vegetables before eating them?", "We should wash them well."),
         ("Name any two rooms in a house.",
          "Any two: kitchen, bedroom, bathroom, dining room, drawing room."),
         ("Which clothes do we wear in winter?", "We wear woollen clothes in winter.")],
    two=[("Why do old people eat soft food?",
          "Old people start losing their teeth. So they cannot chew hard food."),
         ("How is a pucca house different from a kuchcha house?",
          "A pucca house is strong; it is made of bricks, cement and steel. "
          "A kuchcha house is not very strong; it is made of mud and straw."),
         ("Why do we need clothes?",
          "Clothes cover our body. They protect us from heat, cold, wind and rain.")],
    sit=("At a wedding, Meera took too much food on her plate. Now she is full and wants to "
         "throw half of it in the dustbin.",
         ["Is this a good habit?", "Why?", "What should Meera do next time?"],
         "No. We should not waste food. Next time she should take only a little food, "
         "and take more only if she is still hungry."),
  ),
  dict(
    mcq=[("Gujiya is a sweet made on ___.", ["Diwali", "Eid", "Christmas"], 0),
         ("Houses on the mountains usually have ___ roofs.", ["flat", "sloping", "glass"], 1),
         ("Who wears a uniform to work?", ["a baby", "a police officer", "a guest"], 1)],
    bank=["mud", "paint", "water", "iron"],
    fib=[("We need food and ___ to live.", "water"),
         ("A hut is made of ___ and straw.", "mud"),
         ("We should ___ our clothes after washing them.", "iron")],
    tf=[("We should eat our meals on time.", True),
        ("We should throw waste on the floor.", False),
        ("Cotton clothes keep us warm in winter.", False)],
    sort=("Found in the KITCHEN", "Found in the BEDROOM",
          ["stove", "bed", "pillow", "cooking pot", "blanket", "plates"],
          ["stove", "cooking pot", "plates"], ["bed", "pillow", "blanket"]),
    one=[("Name any two foods that we get from plants.",
          "Any two: fruits, vegetables, rice, wheat (grains)."),
         ("Name any two things a house protects us from.",
          "Any two: heat, cold, wind, rain, animals, thieves."),
         ("From which plant do we get cotton?", "We get cotton from the cotton plant."),
         ("Name one dress that people wear on festivals.",
          "Any one: saree, dhoti-kurta, kurta-pyjama, salwar-kameez.")],
    two=[("Write two good eating habits.",
          "Any two: eat fresh, well-cooked food; eat on time; wash fruits; drink milk; "
          "eat fruits and vegetables; do not waste food."),
         ("How can we make our house look beautiful?",
          "We can decorate it with paintings, pictures and wall hangings. We can keep plants."),
         ("What do we wear and carry in the rainy season? Why?",
          "We wear a raincoat and gumboots and carry an umbrella. They help us to stay dry.")],
    sit=("It is raining heavily and a strong wind is blowing. Ravi and his puppy are standing "
         "outside on the road.",
         ["Where should they go?", "How will a house help them?",
          "Which house is safer in a storm - pucca or kuchcha?"],
         "They should go inside the house. The house will protect them from the rain and wind "
         "and keep them safe and dry. A pucca house is safer because it is strong."),
  ),
]

# ----------------------------------------------------------------------------
# STYLE  (plain exam-paper look; black on white, big type and wide writing lines)
# ----------------------------------------------------------------------------
CSS = """
@page { size: Letter; margin: 0; }
* { box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
html, body { margin:0; padding:0; background:#fff; }
body { font-family: __FONT__; color:#111; }
.page { position:relative; width:8.5in; height:11in; overflow:hidden; background:#fff;
        page-break-after:always; padding:0.5in 0.6in 0.45in; display:flex; flex-direction:column; }
.page:last-child { page-break-after:auto; }
.top { border:2.4px solid #111; border-radius:12px; padding:8px 14px 9px; }
.top h1 { margin:0; font-size:19pt; letter-spacing:.03em; display:flex;
          justify-content:space-between; align-items:baseline; }
.top h1 span { font-size:13pt; font-weight:700; }
.top .syl { font-size:10.5pt; font-weight:600; margin-top:2px; }
.top .who { display:flex; gap:16px; font-size:12pt; font-weight:700; margin-top:9px; }
.top .who div { display:flex; align-items:flex-end; gap:6px; }
.top .who i { display:inline-block; border-bottom:1.8px solid #111; height:1px; }
.sec { margin:11px 0 0; font-size:13pt; font-weight:800; letter-spacing:.05em; text-align:center;
       border-top:2px solid #111; border-bottom:2px solid #111; padding:3px 0; }
.q { margin-top:11px; }
.qh { display:flex; justify-content:space-between; align-items:baseline; font-size:13.5pt;
      font-weight:800; }
.qh span { font-size:11.5pt; white-space:nowrap; padding-left:10px; }
.it { font-size:13.5pt; line-height:1.35; margin-top:7px; display:flex; gap:8px; }
.it .n { flex:0 0 auto; font-weight:700; min-width:22px; }
.it .t { flex:1 1 auto; }
.opts { display:flex; gap:26px; margin-top:3px; }
.opts span { white-space:nowrap; }
.opts b { display:inline-block; width:15px; height:15px; border:1.8px solid #111; border-radius:50%;
          vertical-align:-2px; margin-right:6px; }
.gap { display:inline-block; min-width:1.25in; border-bottom:1.8px solid #111; text-align:center; }
.bank { border:2px dashed #111; border-radius:10px; padding:5px 10px; margin-top:7px;
        display:flex; justify-content:space-around; flex-wrap:wrap; gap:4px 18px;
        font-size:13.5pt; font-weight:700; }
.tfbox { flex:0 0 auto; width:38px; height:26px; border:1.8px solid #111; border-radius:6px;
         text-align:center; font-weight:800; line-height:23px; }
.cols { display:grid; grid-template-columns:1fr 1fr; gap:12px; margin-top:8px; }
.col { border:2px solid #111; border-radius:10px; padding:5px 12px 9px; }
.col h4 { margin:0 0 2px; font-size:12.5pt; text-align:center; }
.wl { border-bottom:1.6px solid #111; height:0.36in; font-size:13pt; font-weight:700;
      display:flex; align-items:flex-end; padding:0 4px 2px; }
.col .wl { height:0.31in; }
.story { font-size:13.5pt; line-height:1.4; border:2px solid #111; border-radius:10px;
         padding:7px 12px; margin-top:7px; }
.asks { font-size:13.5pt; margin:5px 0 0; padding-left:26px; line-height:1.4; }
.ft { margin-top:auto; padding-top:6px; text-align:center; font-size:9.5pt; letter-spacing:.06em; }
.key h2 { margin:0 0 4px; font-size:15pt; }
.key h3 { margin:9px 0 2px; font-size:11.5pt; }
.key p, .key li { font-size:10.5pt; line-height:1.4; margin:0; }
.key ol { margin:0; padding-left:20px; }
.keygrid { display:grid; grid-template-columns:1fr 1fr; gap:0 22px; }
"""


def _gap(sentence, answer=None):
    """Turn ___ into a writing blank."""
    return esc(sentence).replace("___", "<span class='gap'>&nbsp;</span>")


def _qh(label, marks):
    return "<div class='qh'><div>%s</div><span>[%s]</span></div>" % (label, marks)


def _lines(n):
    return "".join("<div class='wl'></div>" for _ in range(n))


def _top(n):
    return (
        "<div class='top'><h1>EVS Practice Paper %d <span>Unit Test 2 &nbsp;|&nbsp; Marks: 25</span></h1>"
        "<div class='syl'>%s</div>"
        "<div class='who'><div>Name: <i style='width:2.7in'></i></div>"
        "<div>Date: <i style='width:1.1in'></i></div>"
        "<div style='white-space:nowrap'>Marks: <i style='width:0.5in'></i>&nbsp;/&nbsp;25</div></div></div>"
        % (n, esc(SYLLABUS)))


def _page_a(n, p):
    h = _top(n) + "<div class='sec'>SECTION A &nbsp;-&nbsp; OBJECTIVE &nbsp;(12 marks)</div>"
    # Q1 MCQ
    h += "<div class='q'>" + _qh("Q1. Tick the correct answer.", "3 marks")
    for i, (q, opts, _) in enumerate(p["mcq"], 1):
        h += ("<div class='it'><div class='n'>%d.</div><div class='t'>%s<div class='opts'>%s</div></div></div>"
              % (i, _gap(q), "".join("<span><b></b>%s</span>" % esc(o) for o in opts)))
    h += "</div>"
    # Q2 fill in the blanks
    h += "<div class='q'>" + _qh("Q2. Fill in the blanks. Use the words in the box.", "3 marks")
    h += "<div class='bank'>%s</div>" % "".join("<span>%s</span>" % esc(w) for w in p["bank"])
    for i, (s, _) in enumerate(p["fib"], 1):
        h += "<div class='it'><div class='n'>%d.</div><div class='t'>%s</div></div>" % (i, _gap(s))
    h += "</div>"
    # Q3 true / false
    h += "<div class='q'>" + _qh("Q3. Write T for True and F for False.", "3 marks")
    for i, (s, _) in enumerate(p["tf"], 1):
        h += ("<div class='it'><div class='n'>%d.</div><div class='t'>%s</div><div class='tfbox'></div></div>"
              % (i, esc(s)))
    h += "</div>"
    # Q4 sort
    left, right, bank, _, _ = p["sort"]
    h += "<div class='q'>" + _qh("Q4. Sort the words. Write each word in the correct box.", "3 marks")
    h += "<div class='bank'>%s</div>" % "".join("<span>%s</span>" % esc(w) for w in bank)
    h += ("<div class='cols'><div class='col'><h4>%s</h4>%s</div><div class='col'><h4>%s</h4>%s</div></div>"
          % (esc(left), _lines(3), esc(right), _lines(3)))
    h += "</div>"
    h += "<div class='ft'>Paper %d &nbsp;-&nbsp; page 1 of 2 &nbsp;-&nbsp; please turn over</div>" % n
    return "<div class='page'>" + h + "</div>"


def _page_b(n, p):
    h = "<div class='sec' style='margin-top:0'>SECTION B &nbsp;-&nbsp; SUBJECTIVE &nbsp;(13 marks)</div>"
    h += "<div class='q'>" + _qh("Q5. Answer in one sentence.", "4 marks")
    for i, (q, _) in enumerate(p["one"], 1):
        h += ("<div class='it'><div class='n'>%d.</div><div class='t'>%s%s</div></div>"
              % (i, esc(q), _lines(1)))
    h += "</div>"
    h += "<div class='q'>" + _qh("Q6. Answer in one or two sentences.", "6 marks")
    for i, (q, _) in enumerate(p["two"], 1):
        h += ("<div class='it'><div class='n'>%d.</div><div class='t'>%s%s</div></div>"
              % (i, esc(q), _lines(2)))
    h += "</div>"
    story, asks, _ = p["sit"]
    h += "<div class='q'>" + _qh("Q7. Read and answer.", "3 marks")
    h += "<div class='story'>%s</div>" % esc(story)
    h += "<div class='asks'>%s</div>" % " &nbsp; ".join(
        "<b>(%s)</b> %s" % ("abc"[i], esc(a)) for i, a in enumerate(asks))
    h += _lines(3) + "</div>"
    h += "<div class='ft'>Paper %d &nbsp;-&nbsp; page 2 of 2 &nbsp;-&nbsp; well done!</div>" % n
    return "<div class='page'>" + h + "</div>"


def _key_block(n, p):
    left, right, _, la, ra = p["sort"]
    h = "<div><h3>Paper %d</h3><ol style='list-style:none;padding:0'>" % n
    h += "<li><b>Q1</b> " + "; ".join("%d. %s" % (i, esc(o[a])) for i, (_, o, a) in enumerate(p["mcq"], 1)) + "</li>"
    h += "<li><b>Q2</b> " + "; ".join("%d. %s" % (i, esc(a)) for i, (_, a) in enumerate(p["fib"], 1)) + "</li>"
    h += "<li><b>Q3</b> " + "; ".join("%d. %s" % (i, "T" if a else "F") for i, (_, a) in enumerate(p["tf"], 1)) + "</li>"
    h += "<li><b>Q4</b> %s: %s. %s: %s.</li>" % (esc(left), esc(", ".join(la)), esc(right), esc(", ".join(ra)))
    h += "<li><b>Q5</b> " + " ".join("%d. %s" % (i, esc(a)) for i, (_, a) in enumerate(p["one"], 1)) + "</li>"
    h += "<li><b>Q6</b> " + " ".join("%d. %s" % (i, esc(a)) for i, (_, a) in enumerate(p["two"], 1)) + "</li>"
    h += "<li><b>Q7</b> %s</li></ol></div>" % esc(p["sit"][2])
    return h


def _key_pages():
    note = ("<p>Marking: Q1-Q3 one mark each; Q4 half a mark per word; Q5 one mark each; "
            "Q6 two marks each; Q7 three marks. In Section B accept any correct answer in the "
            "child's own words - the answers below are samples.</p>")
    blocks = [_key_block(i, p) for i, p in enumerate(PAPERS, 1)]
    p1 = ("<div class='page key'><h2>Answer key for grown-ups (EVS Unit Test 2 practice)</h2>"
          + note + "".join(blocks[:3]) + "</div>")
    p2 = "<div class='page key'><h2>Answer key (continued)</h2>" + "".join(blocks[3:]) + "</div>"
    return [p1, p2]


def build_html(answers=False):
    pages = []
    for i, p in enumerate(PAPERS, 1):
        pages += [_page_a(i, p), _page_b(i, p)]
    if answers:
        pages += _key_pages()
    return ("<!doctype html><html><head><meta charset='utf-8'><style>" + CSS.replace("__FONT__", FONT)
            + "</style></head><body>" + "".join(pages) + "</body></html>")
