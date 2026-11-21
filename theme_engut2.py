# -*- coding: utf-8 -*-
"""
English Unit Test 2 — five practice papers for Grade 1.

Syllabus (school circular, Unit Test 2):  Wormland, The Caterpillar Who Got Lost,
Poppins in Snowland; poems Out in the Garden and The Blackbird; grammar One and Many
and This / That / These / Those.   25 marks per paper, in the school's paper style:

  Section A (Objective, 12):  Q1 MCQ 3 . Q2 Fill in the blanks 3 . Q3 True/False 2 .
                              Q4 One and many 2 . Q5 This/That/These/Those 2
  Section B (Subjective, 13): Q6 one-sentence answers 4 . Q7 think and answer 2x2 .
                              Q8 change one to many 2 . Q9 read and write (application) 3

All questions are written for this project. They ask about what happens in the stories
and poems; no story text or poem lines are printed, so it works as a closed-book test.
Each paper is 2 pages: Section A, then Section B.

Build:   bash package.sh engut2      -> output/pdfs/English-Unit-Test-2-Practice-Papers.pdf
Grown-up answer key (not in the child's copy):  python3 qabuild.py engut2
"""
from engine import esc, FONT
from theme_evsut2 import CSS as BASE_CSS, _gap, _qh, _lines

SYLLABUS = ("Wormland • The Caterpillar Who Got Lost • Poppins in Snowland • "
            "Poems: Out in the Garden, The Blackbird • Grammar: One and Many; This, That, These, Those")

# ----------------------------------------------------------------------------
# CONTENT
#   mcq:  (question, [options], index of answer)
#   fib:  bank = words in the box (one extra);  items = (sentence with ___, answer)
#   tf:   (statement, True/False)
#   many: [(one, many)] x4                      pick: (before, [two choices], after, answer)
#   one:  (question, sample answer)             why: (question, sample answer)
#   change: [(sentence, answer)] x2             write: (story, [questions], sample answer)
# ----------------------------------------------------------------------------
PAPERS = [
  dict(
    mcq=[("Wooky and Tooky are two ___.", ["worms", "ants", "birds"], 0),
         ("Who shows Tuli the way home?", ["a slug", "a firefly", "an ant"], 1),
         ("What colour is the blackbird's beak?", ["black", "red", "yellow"], 2)],
    bank=["leaves", "soil", "snow", "kite"],
    fib=[("Poppins loves to roll in the ___.", "snow"),
         ("Tuli eats a lot of ___.", "leaves"),
         ("In the garden, the child flies a ___.", "kite")],
    tf=[("Wormland is full of water.", False),
        ("Poppins is a polar bear cub.", True)],
    many=[("worm", "worms"), ("ball", "balls"), ("tree", "trees"), ("kite", "kites")],
    pick=[("", ["This", "These"], "is my ball.", "This"),
          ("Look at", ["that", "those"], "birds on the tree.", "those")],
    one=[("What do Wooky and Tooky eat?", "They eat boiled potato peels."),
         ("What happens when Tuli sits down to rest?", "She falls asleep."),
         ("What colour do Poppins's paws become?", "His paws become red."),
         ("Which two things does the child play with in the garden?", "A ball and a kite.")],
    why=[("Why do Wooky and Tooky hurry back home?",
          "They see a green coil and a head comes out with a hiss (a snake). They get scared."),
         ("Why is it hard to find Poppins in the snow?",
          "Poppins is a polar bear. He is white like the snow, so he is hard to spot.")],
    change=[("This is a kite.", "These are kites."), ("That is a tree.", "Those are trees.")],
    write=("Tuli got lost because she did not listen to her mother.",
           ["Write one thing your mother or father tells you to do.", "Why should we listen to them?"],
           "Own answer, e.g. 'My mother tells me to hold her hand on the road.' "
           "We should listen because our parents keep us safe."),
  ),
  dict(
    mcq=[("Where do Wooky and Tooky live?", ["in a tree", "in the soil", "in a pond"], 1),
         ("What does Poppins play with first?", ["a kite", "a ball", "a doll"], 1),
         ("Where does the child in the poem play?", ["in the garden", "at school", "in the kitchen"], 0)],
    bank=["tree", "mother", "river", "tunnels"],
    fib=[("Wooky and Tooky love to dig ___.", "tunnels"),
         ("Tuli's ___ tells her not to go too far.", "mother"),
         ("The blackbird sings high in a ___.", "tree")],
    tf=[("Tuli is a caterpillar.", True),
        ("Mama bear tells Poppins to play with the tub of colour.", False)],
    many=[("ant", "ants"), ("paw", "paws"), ("bird", "birds"), ("cap", "caps")],
    pick=[("", ["That", "Those"], "is a big tree far away.", "That"),
          ("", ["This", "These"], "are my new shoes.", "These")],
    one=[("What do the worms see crawling on the ground?", "They see a few ants."),
         ("Whom does Tuli meet first when she is lost?", "She meets a black slug."),
         ("Where does Poppins hide?", "He hides behind a heap of snow."),
         ("What colour are the blackbird's feathers?", "Its feathers are black.")],
    why=[("Why does Tuli start to cry?",
          "She is lost and it is dark. The slug does not help her."),
         ("How does Mama bear find Poppins?",
          "His red paws leave red marks on the snow. Mama follows the marks.")],
    change=[("This is a ball.", "These are balls."), ("That is a bird.", "Those are birds.")],
    write=("Mama said, 'Stay away from the tub.' But Poppins dipped his paws in it.",
           ["Was Poppins right?", "What should he say to Mama?",
            "Do you listen to your mother?"],
           "No, he did not listen. He should say sorry. Own answer for the last part, "
           "e.g. 'Yes, I listen to my mother.'"),
  ),
  dict(
    mcq=[("What does Tuli like to eat?", ["leaves", "honey", "fish"], 0),
         ("What colour is in Mama bear's tub?", ["blue", "red", "green"], 1),
         ("What do Wooky and Tooky see on the grassland?",
          ["a thick green coil", "a red ball", "a big tub"], 0)],
    bank=["kitchen", "garden", "firefly", "potato"],
    fib=[("The worms eat boiled ___ peels.", "potato"),
         ("A ___ turns on its light to help Tuli.", "firefly"),
         ("Mama bear wants to change the colour of the ___.", "kitchen")],
    tf=[("The child in the poem bounces a ball.", True),
        ("The blackbird is sad all day.", False)],
    many=[("root", "roots"), ("rock", "rocks"), ("tub", "tubs"), ("song", "songs")],
    pick=[("", ["This", "That"], "pencil in my hand is sharp.", "This"),
          ("", ["These", "Those"], "stars far away are bright.", "Those")],
    one=[("Name one thing found in Wormland other than soil.", "Any one: roots, bits of rocks."),
         ("What is the name of the caterpillar in the story?", "Her name is Tuli."),
         ("What does Poppins love to do in the snow?", "He loves to roll in the snow."),
         ("Where does the blackbird sing its song?", "It sings high in the tree.")],
    why=[("Why do Wooky and Tooky go up from Wormland?",
          "They want to see the grassland up top."),
         ("Why can't Tuli find her way home?",
          "She falls asleep. When she wakes up it is dark, so she cannot see the way.")],
    change=[("This is a rock.", "These are rocks."), ("That is a cub.", "Those are cubs.")],
    write=("The child in the poem loves to play in the garden.",
           ["Which game do you play outside?", "Who plays with you?", "Why do you like it?"],
           "Own answer in two or three sentences, e.g. 'I play football in the park. "
           "I play with my friends. I like it because I can run.'"),
  ),
  dict(
    mcq=[("What does the blackbird love to do?", ["sing", "swim", "dig"], 0),
         ("Who thanks the firefly at the end?", ["the slug", "Tuli's mother", "Poppins"], 1),
         ("What do the worms love to do after eating?", ["fly kites", "dig tunnels", "roll in snow"], 1)],
    bank=["slug", "nest", "paws", "ball"],
    fib=[("Poppins dips his ___ in the tub.", "paws"),
         ("The black ___ frowns and moves past Tuli.", "slug"),
         ("The child bounces a ___ in the garden.", "ball")],
    tf=[("Wooky and Tooky reach home safely.", True),
        ("When Tuli wakes up, the sun is shining.", False)],
    many=[("tunnel", "tunnels"), ("bear", "bears"), ("feather", "feathers"), ("garden", "gardens")],
    pick=[("", ["This", "These"], "are my friends.", "These"),
          ("", ["That", "Those"], "is the moon up in the sky.", "That")],
    one=[("What is the name of the polar bear cub?", "His name is Poppins."),
         ("How is the soil on the grassland?", "The soil there is not so soft."),
         ("What does the firefly turn on?", "It turns on the light at the end of its tail."),
         ("How does the blackbird feel all day?", "It feels happy (cheery).")],
    why=[("Why does Poppins think Mama will not find him?",
          "He hides behind a heap of snow. He does not know he has left red marks."),
         ("Why does Tuli always listen to her mother after that day?",
          "She did not listen and got lost. She has learnt her lesson.")],
    change=[("This is a tunnel.", "These are tunnels."), ("That is a bear.", "Those are bears.")],
    write=("You find a small lost puppy crying near your gate, just like Tuli.",
           ["Write two things you will do to help it.", "Who helped Tuli?"],
           "Own answer, e.g. 'I will tell my parents. I will give it water / look for its home.' "
           "The firefly helped Tuli."),
  ),
  dict(
    mcq=[("What kind of animal is Poppins?", ["a polar bear", "a penguin", "a rabbit"], 0),
         ("What do the worms find crawling on the ground up top?", ["bees", "ants", "fish"], 1),
         ("When Tuli wakes up, it is ___.", ["sunny", "raining", "dark"], 2)],
    bank=["red", "shell", "feathers", "grassland"],
    fib=[("Wooky and Tooky want to see the ___ up top.", "grassland"),
         ("Poppins leaves ___ marks on the snow.", "red"),
         ("The blackbird has black ___.", "feathers")],
    tf=[("The firefly helps Tuli.", True),
        ("The child in the poem plays inside the house.", False)],
    many=[("mark", "marks"), ("heap", "heaps"), ("peel", "peels"), ("path", "paths")],
    pick=[("", ["This", "These"], "is a red tub near me.", "This"),
          ("", ["That", "Those"], "are ants over there.", "Those")],
    one=[("Who are Wooky and Tooky?", "They are two worms."),
         ("Write one thing Tuli's mother tells her before the walk.",
          "Any one: be careful; do not go too far; do not eat too much; do not fall asleep."),
         ("What does Mama bear tell Poppins to stay away from?", "The tub (of colour)."),
         ("Where does the child in the poem go to play?", "The child goes out to the garden.")],
    why=[("Why is the blackbird happy?",
          "It is free. It sings its song in the tree the whole day."),
         ("Why are Poppins's paws red?",
          "He dips his paws in the tub of red colour.")],
    change=[("This is an ant.", "These are ants."), ("That is a kite.", "Those are kites.")],
    write=("Mummy is painting a wall. She says, 'Do not touch the wet paint.' "
           "Your little brother wants to touch it.",
           ["What will you tell him?", "Why?"],
           "Own answer, e.g. 'Do not touch it. Mummy said no. Your hands will get dirty "
           "and the wall will be spoilt.'"),
  ),
]

CSS = BASE_CSS + """
.top .syl { font-size:9.5pt; line-height:1.3; }
.grid2 { display:grid; grid-template-columns:1fr 1fr; gap:2px 30px; }
.pick b { font-weight:800; }
.eg { font-size:12.5pt; margin-top:6px; padding:4px 10px; border:2px dashed #111; border-radius:10px; }
.q { margin-top:9px; }
.it { margin-top:6px; }
.pb .wl { height:0.325in; }
.pb .q { margin-top:7px; }
.pb .it { margin-top:5px; }
.pb .story { padding:5px 12px; margin-top:5px; }
.pb .eg { margin-top:4px; padding:3px 10px; }
"""


def _top(n):
    return (
        "<div class='top'><h1>English Practice Paper %d <span>Unit Test 2 &nbsp;|&nbsp; Marks: 25</span></h1>"
        "<div class='syl'>%s</div>"
        "<div class='who'><div>Name: <i style='width:2.7in'></i></div>"
        "<div>Date: <i style='width:1.1in'></i></div>"
        "<div style='white-space:nowrap'>Marks: <i style='width:0.5in'></i>&nbsp;/&nbsp;25</div></div></div>"
        % (n, esc(SYLLABUS)))


def _item(i, inner):
    return "<div class='it'><div class='n'>%d.</div><div class='t'>%s</div></div>" % (i, inner)


def _page_a(n, p):
    h = _top(n) + "<div class='sec'>SECTION A &nbsp;-&nbsp; OBJECTIVE &nbsp;(12 marks)</div>"
    h += "<div class='q'>" + _qh("Q1. Tick the correct answer.", "3 marks")
    for i, (q, opts, _) in enumerate(p["mcq"], 1):
        h += _item(i, "%s<div class='opts'>%s</div>"
                   % (_gap(q), "".join("<span><b></b>%s</span>" % esc(o) for o in opts)))
    h += "</div>"
    h += "<div class='q'>" + _qh("Q2. Fill in the blanks. Use the words in the box.", "3 marks")
    h += "<div class='bank'>%s</div>" % "".join("<span>%s</span>" % esc(w) for w in p["bank"])
    for i, (s, _) in enumerate(p["fib"], 1):
        h += _item(i, _gap(s))
    h += "</div>"
    h += "<div class='q'>" + _qh("Q3. Write T for True and F for False.", "2 marks")
    for i, (s, _) in enumerate(p["tf"], 1):
        h += ("<div class='it'><div class='n'>%d.</div><div class='t'>%s</div><div class='tfbox'></div></div>"
              % (i, esc(s)))
    h += "</div>"
    h += "<div class='q'>" + _qh("Q4. One and many. Write the word for many.", "2 marks")
    h += "<div class='grid2'>"
    for i, (one, _) in enumerate(p["many"], 1):
        h += _item(i, "one %s &nbsp;&rarr;&nbsp; many <span class='gap'>&nbsp;</span>" % esc(one))
    h += "</div></div>"
    h += "<div class='q'>" + _qh("Q5. Circle the correct word.", "2 marks")
    for i, (before, ch, after, _) in enumerate(p["pick"], 1):
        h += _item(i, "<span class='pick'>%s ( <b>%s</b> &nbsp;/&nbsp; <b>%s</b> ) %s</span>"
                   % (esc(before), esc(ch[0]), esc(ch[1]), esc(after)))
    h += "</div>"
    h += "<div class='ft'>Paper %d &nbsp;-&nbsp; page 1 of 2 &nbsp;-&nbsp; please turn over</div>" % n
    return "<div class='page'>" + h + "</div>"


def _page_b(n, p):
    h = "<div class='sec' style='margin-top:0'>SECTION B &nbsp;-&nbsp; SUBJECTIVE &nbsp;(13 marks)</div>"
    h += "<div class='q'>" + _qh("Q6. Answer in one sentence.", "4 marks")
    for i, (q, _) in enumerate(p["one"], 1):
        h += _item(i, esc(q) + _lines(1))
    h += "</div>"
    h += "<div class='q'>" + _qh("Q7. Think and answer.", "4 marks")
    for i, (q, _) in enumerate(p["why"], 1):
        h += _item(i, esc(q) + _lines(2))
    h += "</div>"
    h += "<div class='q'>" + _qh("Q8. Change one to many. Write the new sentence.", "2 marks")
    h += "<div class='eg'><b>Example:</b> This is a cat. &rarr; These are cats. &nbsp;&nbsp; That is a cat. &rarr; Those are cats.</div>"
    for i, (s, _) in enumerate(p["change"], 1):
        h += _item(i, esc(s) + _lines(1))
    h += "</div>"
    story, asks, _ = p["write"]
    h += "<div class='q'>" + _qh("Q9. Read and write.", "3 marks")
    h += "<div class='story'>%s</div>" % esc(story)
    h += "<div class='asks'>%s</div>" % " &nbsp; ".join(
        "<b>(%s)</b> %s" % ("abc"[i], esc(a)) for i, a in enumerate(asks))
    h += _lines(3) + "</div>"
    h += "<div class='ft'>Paper %d &nbsp;-&nbsp; page 2 of 2 &nbsp;-&nbsp; well done!</div>" % n
    return "<div class='page pb'>" + h + "</div>"


def _key_block(n, p):
    h = "<div><h3>Paper %d</h3><ol style='list-style:none;padding:0'>" % n
    h += "<li><b>Q1</b> " + "; ".join("%d. %s" % (i, esc(o[a])) for i, (_, o, a) in enumerate(p["mcq"], 1)) + "</li>"
    h += "<li><b>Q2</b> " + "; ".join("%d. %s" % (i, esc(a)) for i, (_, a) in enumerate(p["fib"], 1)) + "</li>"
    h += "<li><b>Q3</b> " + "; ".join("%d. %s" % (i, "T" if a else "F") for i, (_, a) in enumerate(p["tf"], 1)) + "</li>"
    h += "<li><b>Q4</b> " + ", ".join(esc(m) for _, m in p["many"]) + "</li>"
    h += "<li><b>Q5</b> " + "; ".join("%d. %s" % (i, esc(a)) for i, (_, _, _, a) in enumerate(p["pick"], 1)) + "</li>"
    h += "<li><b>Q6</b> " + " ".join("%d. %s" % (i, esc(a)) for i, (_, a) in enumerate(p["one"], 1)) + "</li>"
    h += "<li><b>Q7</b> " + " ".join("%d. %s" % (i, esc(a)) for i, (_, a) in enumerate(p["why"], 1)) + "</li>"
    h += "<li><b>Q8</b> " + " ".join("%d. %s" % (i, esc(a)) for i, (_, a) in enumerate(p["change"], 1)) + "</li>"
    h += "<li><b>Q9</b> %s</li></ol></div>" % esc(p["write"][2])
    return h


def _key_pages():
    note = ("<p>Marking: Q1-Q3 one mark each; Q4 half a mark per word; Q5 one mark each; "
            "Q6 one mark each; Q7 two marks each; Q8 one mark each; Q9 three marks. "
            "In Section B accept any correct answer in the child's own words - the answers "
            "below are samples.</p>")
    blocks = [_key_block(i, p) for i, p in enumerate(PAPERS, 1)]
    p1 = ("<div class='page key'><h2>Answer key for grown-ups (English Unit Test 2 practice)</h2>"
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
