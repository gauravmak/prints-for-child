# -*- coding: utf-8 -*-
"""
Maths Unit Test 2 — five practice papers for Grade 1.

Syllabus (school circular, Unit Test 2):  Ch.3 Subtraction, Ch.4 More About Subtraction,
Ch.10 Time.   25 marks per paper, in the school's paper style:

  Section A (Objective, 10):  Q1 MCQ 3x1 . Q2 Match the following 4x1 . Q3 Fill in the blanks 3x1
  Section B (Subjective, 15): Q4 Do as directed -
                              (A) VSAQ 5x1 . (B) SAQ 3x2 . (C) LAQ 1x4 (word problem, two parts)

Level follows the textbook chapters: subtraction facts within 20 (take away, minus, difference,
n - 0 = n, n - n = 0); subtracting tens; 2-digit minus 2-digit WITHOUT borrowing, in columns
(T O) and in tens-and-ones (expanded) form; tens-to-ones regrouping (4 tens 2 ones = 3 tens
12 ones); add-then-subtract; word problems.  Time: day and night, parts of the day, order of
events, longer / shorter time, days of the week (Sunday first), 24 hours in a day.  The book's
Time chapter does not teach reading a clock, so there are no clock faces here.

All questions are written for this project (none are copied from the textbook's exercises).
Each paper is 2 pages: Section A, then Section B.

Build:   python3 build.py mathut2    -> output/mathut2.html   (then bash render.sh mathut2)
Grown-up answer key (not in the child's copy):  python3 qabuild.py mathut2
"""
from engine import esc, FONT
from theme_evsut2 import CSS as BASE_CSS, _gap, _qh

SYLLABUS = "Ch 3 Subtraction  •  Ch 4 More About Subtraction  •  Ch 10 Time"

M = "−"   # minus sign used on the paper

# ----------------------------------------------------------------------------
# CONTENT   ("chk" = a Python expression that recomputes the answer; DAYS is Sunday-first.
#            It is only used by the QA check script, never printed.)
#   mcq:   (question, [3 options], index of answer, chk)
#   match: pairs = [(left, right, chk)] x4;  ro = order in which the right column is printed
#   fib:   (sentence with ___, answer, chk)
#   vsa:   (question, answer, chk)                      -> 1 mark each
#   saq:   three 2-mark items, one of
#            cols    sums=[(a, b), (a, b)]              (column subtraction, T O)
#            exp     a, b                               (tens-and-ones form)
#            regroup items=[(tens, ones), (tens, ones)]  -> tens-1 tens + (10+ones) ones
#            tick    q, rows=[(choice0, choice1, index of answer)] x2
#            order   q, items=[4 shown], ans=[number 1-4 for each shown item]
#            two     items=[(prompt, answer, chk)] x2
#   laq:   (story, [(question, answer, chk)] x2)          -> 2 marks each part
# ----------------------------------------------------------------------------
PAPERS = [
  dict(  # ---------------------------------------------------------------- 1
    mcq=[("16 %s 0 = ___" % M, ["0", "16", "15"], 1, "16-0"),
         ("80 %s 50 = ___" % M, ["20", "40", "30"], 2, "80-50"),
         ("Which is the first day of the week?", ["Sunday", "Monday", "Saturday"], 0, "DAYS[0]")],
    match=dict(pairs=[("9 %s 9" % M, "0", "9-9"), ("14 %s 3" % M, "11", "14-3"),
                      ("60 %s 20" % M, "40", "60-20"), ("47 %s 15" % M, "32", "47-15")],
               ro=[2, 3, 1, 0]),
    fib=[("The answer of a subtraction sum is called the ___.", "difference", None),
         ("7 tens %s 3 tens = ___ tens" % M, 4, "7-3"),
         ("We go to bed at ___.", "night", None)],
    vsa=[("18 %s 6 = ___" % M, 12, "18-6"),
         ("Subtract 30 from 90.  ___", 60, "90-30"),
         ("Which day comes just after Wednesday?  ___", "Thursday",
          "DAYS[DAYS.index('Wednesday')+1]"),
         ("How many days are there in a week?  ___", 7, "len(DAYS)"),
         ("10 + 6 %s 4 = ___" % M, 12, "10+6-4")],
    saq=[dict(k="cols", sums=[(68, 25), (97, 63)]),
         dict(k="exp", a=86, b=42),
         dict(k="tick", q="Tick (✓) the one that takes LONGER time.",
              rows=[("sharpening a pencil", "painting a big picture", 1),
                    ("a train trip to Nani's village", "clapping your hands", 0)])],
    laq=("The school library has 69 storybooks. On Monday, children take 25 books home.",
         [("How many books are left in the library?", 44, "69-25"),
          ("On Tuesday, children take 14 more books. How many books are left now?", 30, "69-25-14")]),
  ),
  dict(  # ---------------------------------------------------------------- 2
    mcq=[("13 %s 13 = ___" % M, ["13", "1", "0"], 2, "13-13"),
         ("Which part of the day comes just after afternoon?",
          ["evening", "morning", "mid-day"], 0, "PARTS[PARTS.index('afternoon')+1]"),
         ("56 %s 20 = ___" % M, ["26", "36", "76"], 1, "56-20")],
    match=dict(pairs=[("The sun comes up. We brush our teeth.", "morning", None),
                      ("The sun is high up. We eat lunch.", "mid-day", None),
                      ("The sun sets. Birds fly back home.", "evening", None),
                      ("We see the moon and the stars.", "night", None)],
               ro=[3, 2, 0, 1]),
    fib=[("When we take away 0 from a number, the answer is the ___ number.", "same", None),
         ("5 tens + 8 ones = 4 tens + ___ ones", 18, "58-40"),
         ("Saturday is the ___ day of the week.", "last (7th)", None)],
    vsa=[("19 %s 7 = ___" % M, 12, "19-7"),
         ("90 %s 40 = ___" % M, 50, "90-40"),
         ("Which day comes just before Friday?  ___", "Thursday",
          "DAYS[DAYS.index('Friday')-1]"),
         ("How many hours make one day?  ___", 24, "24"),
         ("Take away 3 from 14. What is left?  ___", 11, "14-3")],
    saq=[dict(k="cols", sums=[(75, 42), (89, 36)]),
         dict(k="exp", a=95, b=51),
         dict(k="order", q="Rohan gets ready for school. Write 1, 2, 3, 4 to show the correct order.",
              items=["Rohan eats breakfast.", "Rohan wakes up.",
                     "Rohan gets on the school bus.", "Rohan brushes his teeth."],
              ans=[3, 1, 4, 2])],
    laq=("A fruit seller has 87 bananas. He sells 45 bananas in the morning.",
         [("How many bananas are left?", 42, "87-45"),
          ("In the evening he sells 31 more. How many bananas are left now?", 11, "87-45-31")]),
  ),
  dict(  # ---------------------------------------------------------------- 3
    mcq=[("11 %s ___ = 11" % M, ["11", "0", "1"], 1, "11-11"),
         ("Which day comes between Monday and Wednesday?",
          ["Tuesday", "Thursday", "Sunday"], 0, "DAYS[DAYS.index('Monday')+1]"),
         ("4 tens 6 ones %s 2 tens 1 one = ___" % M, ["24", "67", "25"], 2, "46-21")],
    match=dict(pairs=[("17 %s 7" % M, "10", "17-7"), ("20 %s 0" % M, "20", "20-0"),
                      ("85 %s 30" % M, "55", "85-30"), ("66 %s 44" % M, "22", "66-44")],
               ro=[1, 3, 0, 2]),
    fib=[("In subtraction we use the ___ sign ( %s )." % M, "minus", None),
         ("90 %s ___ = 60" % M, 30, "90-60"),
         ("The day after Saturday is ___.", "Sunday", "DAYS[(DAYS.index('Saturday')+1)%7]")],
    vsa=[("16 %s 5 = ___" % M, 11, "16-5"),
         ("70 %s 70 = ___" % M, 0, "70-70"),
         ("Which day comes just after Sunday?  ___", "Monday", "DAYS[DAYS.index('Sunday')+1]"),
         ("Is it dark outside in the day or at night?  ___", "at night", None),
         ("12 + 6 %s 5 = ___" % M, 13, "12+6-5")],
    saq=[dict(k="cols", sums=[(58, 34), (96, 71)]),
         dict(k="regroup", items=[(5, 3), (8, 5)]),
         dict(k="tick", q="Tick (✓) the one that takes SHORTER time.",
              rows=[("drinking a glass of water", "cleaning the whole house", 0),
                    ("a cricket match", "tying your shoelace", 1)])],
    laq=("Meena has 78 beads. She uses 35 beads to make a necklace.",
         [("How many beads are left?", 43, "78-35"),
          ("Then she uses 23 beads to make a bracelet. How many beads are left now?", 20, "78-35-23")]),
  ),
  dict(  # ---------------------------------------------------------------- 4
    mcq=[("19 %s 8 = ___" % M, ["11", "12", "10"], 0, "19-8"),
         ("We eat dinner at ___.", ["morning", "mid-day", "night"], 2, None),
         ("Subtract 40 from 70.", ["110", "30", "40"], 1, "70-40")],
    match=dict(pairs=[("The day just after Monday", "Tuesday", "DAYS[DAYS.index('Monday')+1]"),
                      ("The day just before Thursday", "Wednesday", "DAYS[DAYS.index('Thursday')-1]"),
                      ("The first day of the week", "Sunday", "DAYS[0]"),
                      ("The day between Thursday and Saturday", "Friday",
                       "DAYS[DAYS.index('Thursday')+1]")],
               ro=[2, 0, 3, 1]),
    fib=[("15 %s ___ = 0" % M, 15, "15-0"),
         ("The difference between 87 and 50 is ___.", 37, "87-50"),
         ("The sun sets in the ___.", "evening", None)],
    vsa=[("14 %s 2 = ___" % M, 12, "14-2"),
         ("60 %s 10 = ___" % M, 50, "60-10"),
         ("Which day comes just after Saturday?  ___", "Sunday", "DAYS[(DAYS.index('Saturday')+1)%7]"),
         ("At what time of the day do we eat lunch?  ___", "mid-day (noon)", None),
         ("15 %s 5 + 7 = ___" % M, 17, "15-5+7")],
    saq=[dict(k="cols", sums=[(79, 46), (64, 22)]),
         dict(k="exp", a=68, b=27),
         dict(k="order", q="Write 1, 2, 3, 4 to put the parts of the day in order.",
              items=["night", "morning", "evening", "afternoon"], ans=[4, 1, 3, 2])],
    laq=("An empty school bus has 57 seats. At the first stop, 24 children get in.",
         [("How many seats are still empty?", 33, "57-24"),
          ("At the next stop, 13 more children get in. How many seats are empty now?", 20, "57-24-13")]),
  ),
  dict(  # ---------------------------------------------------------------- 5
    mcq=[("Which is the last day of the week?", ["Monday", "Sunday", "Saturday"], 2, "DAYS[-1]"),
         ("17 %s 3 = ___" % M, ["20", "14", "13"], 1, "17-3"),
         ("9 tens %s 4 tens = ___" % M, ["50", "40", "13"], 0, "90-40")],
    match=dict(pairs=[("12 %s 0" % M, "12", "12-0"), ("18 %s 8" % M, "10", "18-8"),
                      ("73 %s 21" % M, "52", "73-21"), ("50 %s 30" % M, "20", "50-30")],
               ro=[3, 0, 1, 2]),
    fib=[("When we take away a number from itself, we get ___.", 0, "8-8"),
         ("39 %s 16 = ___" % M, 23, "39-16"),
         ("We wake up in the ___.", "morning", None)],
    vsa=[("13 %s 2 = ___" % M, 11, "13-2"),
         ("80 %s 20 = ___" % M, 60, "80-20"),
         ("Which day comes just before Tuesday?  ___", "Monday", "DAYS[DAYS.index('Tuesday')-1]"),
         ("Which takes more time: a wink or a school day?  ___", "a school day", None),
         ("11 + 7 %s 6 = ___" % M, 12, "11+7-6")],
    saq=[dict(k="cols", sums=[(87, 53), (99, 45)]),
         dict(k="regroup", items=[(9, 1), (2, 9)]),
         dict(k="two", items=[("Just before Thursday:", "Wednesday", "DAYS[DAYS.index('Thursday')-1]"),
                              ("Just after Thursday:", "Friday", "DAYS[DAYS.index('Thursday')+1]")],
              q="Write the day that comes just before and just after Thursday.")],
    laq=("Class 1 plants 46 saplings in the school garden. Goats eat 12 of them.",
         [("How many saplings are left?", 34, "46-12"),
          ("Then the class plants 21 new saplings. How many saplings are there now?", 55, "46-12+21")]),
  ),
]

# ----------------------------------------------------------------------------
# STYLE  (on top of the shared Unit Test 2 look in theme_evsut2)
# ----------------------------------------------------------------------------
CSS = BASE_CSS + """
.opts { gap:40px; }
.opts span { font-size:14.5pt; }
.match { display:grid; grid-template-columns:1.45fr 1.1in 1fr; gap:8px 0; margin-top:6px; }
.match .row { display:flex; align-items:center; gap:10px; min-height:0.42in;
              font-size:13.5pt; border:1.8px solid #111; border-radius:8px; padding:3px 10px; }
.match .ml { justify-content:space-between; }
.match .row.num { font-size:16pt; font-weight:800; }
.match .mr { justify-content:flex-start; }
.match .mr.num { width:1.3in; }
.dot { flex:0 0 auto; width:12px; height:12px; border-radius:50%; background:#111; }
.rough { flex:1 1 auto; min-height:0.6in; margin-top:12px; border:2px dashed #111; border-radius:10px;
         padding:4px 12px; font-size:11pt; font-weight:700; }
.sub { margin-top:8px; font-size:12.5pt; font-weight:800; display:flex; justify-content:space-between;
       border-bottom:1.5px solid #111; padding-bottom:1px; }
.sub span { font-size:11pt; }
.pb .q { margin-top:6px; }
.pb .it { margin-top:5px; }
.vs { border-collapse:collapse; font-size:17pt; font-weight:700; }
.vs th { font-size:11pt; width:0.42in; text-align:center; padding:0; }
.vs td { width:0.42in; height:0.36in; text-align:center; padding:0; }
.vs td.op { width:0.3in; }
.vs tr.ans td { border-top:2px solid #111; height:0.46in; }
.vs tr.ans td.b { border-left:1px dashed #555; }
.bx { display:inline-block; width:0.48in; height:0.36in; border:1.8px solid #111; border-radius:5px;
      vertical-align:middle; margin:0 4px; }
.exp { font-size:14pt; line-height:1; border-collapse:collapse; }
.exp td { padding:3px 2px; }
.exp tr.tot td { padding-top:6px; }
.exp tr.tot td.ln { border-top:2px solid #111; }
.rg { margin-top:6px; white-space:nowrap; font-size:14pt; }
.two { display:grid; grid-template-columns:1fr 1fr; gap:6px 24px; align-items:center; }
.tk { display:flex; gap:26px; font-size:13.5pt; margin-top:4px; }
.tk span { display:flex; align-items:center; gap:7px; }
.tk i { display:inline-block; width:22px; height:22px; border:1.8px solid #111; border-radius:4px; }
.ord { display:grid; grid-template-columns:1fr 1fr; gap:6px 24px; font-size:13.5pt; margin-top:4px; }
.ord span { display:flex; align-items:center; gap:8px; }
.ord i { display:inline-block; flex:0 0 auto; width:30px; height:28px; border:1.8px solid #111;
         border-radius:5px; }
.laq { display:grid; grid-template-columns:1fr 1fr; gap:0 14px; margin-top:6px; font-size:13.5pt;
       line-height:1.3; align-items:end; flex:1 1 auto; grid-template-rows:auto 1fr auto;
       margin-bottom:8px; }
.pb .q4 { flex:1 1 auto; display:flex; flex-direction:column; }
.laq .lq { align-self:start; }
.wk { border:1.8px solid #111; border-radius:8px; min-height:0.95in; height:100%; margin-top:5px; padding:2px 8px;
      font-size:10pt; font-weight:700; }
.ansl { margin-top:6px; font-weight:700; display:flex; align-items:baseline; gap:8px; white-space:nowrap; }
.ansl .gap { flex:0 0 2in; }
.key .sm { font-size:10.5pt; }
"""


def _top(n):
    return (
        "<div class='top'><h1>Maths Practice Paper %d <span>Unit Test 2 &nbsp;|&nbsp; Marks: 25</span></h1>"
        "<div class='syl'>%s</div>"
        "<div class='who'><div>Name: <i style='width:2.7in'></i></div>"
        "<div>Date: <i style='width:1.1in'></i></div>"
        "<div style='white-space:nowrap'>Marks: <i style='width:0.5in'></i>&nbsp;/&nbsp;25</div></div></div>"
        % (n, esc(SYLLABUS)))


def _item(i, inner):
    return "<div class='it'><div class='n'>%s</div><div class='t'>%s</div></div>" % (i, inner)


def _sub(label, marks):
    return "<div class='sub'><div>%s</div><span>[%s]</span></div>" % (label, marks)


def _isnum(s):
    return s.isdigit()


# ---------------------------------------------------------------- page 1
def _page_a(n, p):
    h = _top(n) + "<div class='sec'>SECTION A &nbsp;-&nbsp; OBJECTIVE &nbsp;(10 marks)</div>"
    h += "<div class='q'>" + _qh("Q1. Tick (✓) the correct answer.", "3 marks")
    for i, (q, opts, _, _) in enumerate(p["mcq"], 1):
        h += _item("%d." % i, "%s<div class='opts'>%s</div>"
                   % (_gap(q), "".join("<span><b></b>%s</span>" % esc(o) for o in opts)))
    h += "</div>"
    m = p["match"]
    h += "<div class='q'>" + _qh("Q2. Match the following. Draw a line.", "4 marks")
    rows = ""   # one grid row per line: left item, gap to draw in, shuffled right item
    for (a, _, _), j in zip(m["pairs"], m["ro"]):
        b = m["pairs"][j][1]
        rows += ("<div class='row ml%s'><span>%s</span><span class='dot'></span></div><div></div>"
                 "<div class='row mr%s'><span class='dot'></span><span>%s</span></div>"
                 % (" num" if any(c.isdigit() for c in a) and len(a) < 9 else "", esc(a),
                    " num" if _isnum(b) else "", esc(b)))
    h += "<div class='match'>%s</div>" % rows
    h += "</div>"
    h += "<div class='q'>" + _qh("Q3. Fill in the blanks.", "3 marks")
    for i, (s, _, _) in enumerate(p["fib"], 1):
        h += _item("%d." % i, _gap(s))
    h += "</div>"
    h += "<div class='rough'>Rough work</div>"
    h += "<div class='ft'>Paper %d &nbsp;-&nbsp; page 1 of 2 &nbsp;-&nbsp; please turn over</div>" % n
    return "<div class='page'>" + h + "</div>"


# ---------------------------------------------------------------- page 2 pieces
def _vsum(a, b):
    ta, oa, tb, ob = a // 10, a % 10, b // 10, b % 10
    return ("<table class='vs'><tr><th></th><th>T</th><th>O</th></tr>"
            "<tr><td class='op'></td><td>%d</td><td>%d</td></tr>"
            "<tr><td class='op'>%s</td><td>%d</td><td>%d</td></tr>"
            "<tr class='ans'><td class='op'></td><td></td><td class='b'></td></tr></table>"
            % (ta, oa, M, tb, ob))


def _saq(s):
    """Return (heading, body html) for one 2-mark item."""
    k = s["k"]
    if k == "cols":
        body = "<div style='display:flex;gap:0.7in;margin-top:2px'>%s</div>" % "".join(
            "<div style='display:flex;gap:8px'><b style='font-size:13pt'>(%s)</b>%s</div>"
            % ("ab"[i], _vsum(a, b)) for i, (a, b) in enumerate(s["sums"]))
        return "Subtract.", body
    if k == "exp":
        a, b = s["a"], s["b"]
        bx = "<span class='bx'></span>"
        row = lambda lead, num: ("<tr><td>%s</td><td style='font-weight:800'>%d</td><td>&rarr;</td>"
                                 "<td>%s tens &nbsp;+&nbsp; %s ones</td></tr>" % (lead, num, bx, bx))
        body = ("<table class='exp'>%s%s<tr class='tot'><td></td><td></td><td></td>"
                "<td class='ln'>%s tens &nbsp;+&nbsp; %s ones &nbsp;=&nbsp; %s</td></tr></table>"
                % (row("", a), row(M, b), bx, bx, bx))
        return "Subtract using tens and ones: &nbsp;%d %s %d" % (a, M, b), body
    if k == "regroup":
        body = "".join(
            "<div class='rg'>(%s) &nbsp;%d tens + %d %s &nbsp;=&nbsp; %d %s + <span class='bx'></span> ones</div>"
            % ("ab"[i], t, o, "one" if o == 1 else "ones", t - 1, "ten" if t == 2 else "tens")
            for i, (t, o) in enumerate(s["items"]))
        return "Fill in the boxes.", body
    if k == "tick":
        body = "".join("<div class='tk'><b>(%s)</b><span><i></i>%s</span><span><i></i>%s</span></div>"
                       % ("ab"[i], esc(x), esc(y)) for i, (x, y, _) in enumerate(s["rows"]))
        return esc(s["q"]), body
    if k == "order":
        body = "<div class='ord'>%s</div>" % "".join(
            "<span><i></i>%s</span>" % esc(t) for t in s["items"])
        return esc(s["q"]), body
    if k == "two":
        body = "<div class='two'>%s</div>" % "".join(
            "<div>%s <span class='gap'>&nbsp;</span></div>" % esc(q) for q, _, _ in s["items"])
        return esc(s["q"]), body
    raise ValueError(k)


def _page_b(n, p):
    h = "<div class='sec' style='margin-top:0'>SECTION B &nbsp;-&nbsp; SUBJECTIVE &nbsp;(15 marks)</div>"
    h += "<div class='q q4'>" + _qh("Q4. Do as directed.", "15 marks")
    h += _sub("(A) Very short answer questions", "5 &times; 1 = 5 marks")
    for i, (q, _, _) in enumerate(p["vsa"], 1):
        h += _item("%d." % i, _gap(q))
    h += _sub("(B) Short answer questions", "3 &times; 2 = 6 marks")
    for i, s in enumerate(p["saq"], 1):
        head, body = _saq(s)
        h += _item("%d." % i, head + body)
    story, parts = p["laq"]
    h += _sub("(C) Long answer question", "4 marks")
    h += "<div class='story'>%s</div>" % esc(story)
    # grid rows: both questions, then both working boxes, then both answer lines (stay aligned)
    h += "<div class='laq'>%s%s%s</div>" % (
        "".join("<div class='lq'><b>(%s)</b> %s</div>" % ("ab"[i], esc(q)) for i, (q, _, _) in enumerate(parts)),
        "<div class='wk'>Working</div>" * len(parts),
        "<div class='ansl'>Answer: <span class='gap'>&nbsp;</span></div>" * len(parts))
    h += "</div>"
    h += "<div class='ft'>Paper %d &nbsp;-&nbsp; page 2 of 2 &nbsp;-&nbsp; well done!</div>" % n
    return "<div class='page pb'>" + h + "</div>"


# ---------------------------------------------------------------- answer key
def _tu(n):
    """'86' -> '8 tens + 6 ones' (singular for 1)."""
    t, o = n // 10, n % 10
    return "%d %s + %d %s" % (t, "ten" if t == 1 else "tens", o, "one" if o == 1 else "ones")


def _saq_key(s):
    k = s["k"]
    if k == "cols":
        return ", ".join("%d %s %d = %d" % (a, M, b, a - b) for a, b in s["sums"])
    if k == "exp":
        a, b = s["a"], s["b"]
        return "%d = %s; %d = %s; %s = %d" % (a, _tu(a), b, _tu(b), _tu(a - b), a - b)
    if k == "regroup":
        return ", ".join("%s = %d %s + %d ones" % (_tu(10 * t + o), t - 1, "ten" if t == 2 else "tens", 10 + o)
                         for t, o in s["items"])
    if k == "tick":
        return ", ".join("(%s) %s" % ("ab"[i], r[r[2]]) for i, r in enumerate(s["rows"]))
    if k == "order":
        return "; ".join("%d - %s" % (a, t.rstrip(".")) for a, t in sorted(zip(s["ans"], s["items"])))
    if k == "two":
        return ", ".join("%s %s" % (q, a) for q, a, _ in s["items"])


def _key_block(n, p):
    m = p["match"]
    h = "<div><h3>Paper %d</h3><ol style='list-style:none;padding:0'>" % n
    h += "<li><b>Q1</b> " + "; ".join("%d. %s" % (i, esc(o[a])) for i, (_, o, a, _) in enumerate(p["mcq"], 1)) + "</li>"
    h += "<li><b>Q2</b> " + "; ".join("%s &rarr; %s" % (esc(a), esc(b)) for a, b, _ in m["pairs"]) + "</li>"
    h += "<li><b>Q3</b> " + "; ".join("%d. %s" % (i, esc(str(a))) for i, (_, a, _) in enumerate(p["fib"], 1)) + "</li>"
    h += "<li><b>Q4 (A)</b> " + "; ".join("%d. %s" % (i, esc(str(a))) for i, (_, a, _) in enumerate(p["vsa"], 1)) + "</li>"
    h += "<li><b>Q4 (B)</b> " + " ".join("%d. %s." % (i, esc(_saq_key(s))) for i, s in enumerate(p["saq"], 1)) + "</li>"
    story, parts = p["laq"]
    h += "<li><b>Q4 (C)</b> " + " ".join("(%s) %s = %s." % ("ab"[i], esc(c.replace("-", " %s " % M).replace("+", " + ")), a)
                                         for i, (_, a, c) in enumerate(parts)) + "</li>"
    h += "</ol></div>"
    return h


def _key_pages():
    note = ("<p>Marking: Q1-Q3 one mark each (Q2: one mark per correct line). Q4 (A) one mark each. "
            "Q4 (B) two marks each: one mark per column sum; tens-and-ones form - one mark for the "
            "two rows, one for the answer; tick / day questions one mark each part; ordering half a "
            "mark per box. Q4 (C) two marks per part: one for the sum (number sentence), one for "
            "the answer. Accept answers like 'afternoon' for mid-day where it makes sense.</p>")
    blocks = [_key_block(i, p) for i, p in enumerate(PAPERS, 1)]
    p1 = ("<div class='page key'><h2>Answer key for grown-ups (Maths Unit Test 2 practice)</h2>"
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
