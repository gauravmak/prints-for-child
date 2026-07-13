# -*- coding: utf-8 -*-
"""EVS Explorer — subject workbook (family, plants, animals, body, food, water,
seasons, safety, helpers)."""
from engine import rays, ribbon
from wb_engine import (document, page, p_cover, sec, instr, match_cols, blankline,
                       check_items, ruled_rows, draw_box, FONT)

T = "EVS EXPLORER"
S = "Environmental Studies Workbook"
FOOT = "EVS Explorer  •  Page %d"

EMBLEM = ("""
<g fill='none' stroke='#111' stroke-width='2.6' stroke-linejoin='round' stroke-linecap='round'>
  <circle cx='100' cy='100' r='86'/><circle cx='100' cy='100' r='77'/>
  %s
  <!-- globe with a little sprout on top -->
  <circle cx='100' cy='106' r='38' fill='#fff'/>
  <ellipse cx='100' cy='106' rx='16' ry='38' fill='none' stroke-width='1.8'/>
  <path d='M63,92 H137 M62,106 H138 M63,120 H137' stroke-width='1.8'/>
  <path d='M100,68 V50'/>
  <path d='M100,56 q-4,-14 -20,-14 q2,14 20,14 Z' fill='#fff'/>
  <path d='M100,56 q4,-14 20,-14 q-2,14 -20,14 Z' fill='#fff'/>
  %s
</g>
""" % (rays(100, 100, 58, 72, 24, 1.6), ribbon(100, 166, 120, "OUR WORLD")))


def p2_family():
    about = ""
    for lbl in ["My name is", "I am", "I live in", "My school is"]:
        suffix = " years old." if lbl == "I am" else "."
        about += ("<div class='mcq' style='font-size:15pt'>%s %s%s</div>"
                  % (lbl, blankline(240 if lbl != "I am" else 90), suffix))
    fam = ""
    for lbl in ["My father's name", "My mother's name",
                "My brother / sister", "My grandparents"]:
        fam += ("<div class='mcq' style='font-size:15pt'>%s: %s</div>"
                % (lbl, blankline(250)))
    body = (instr("All about me and my family!", "Ask a grown-up if you need help spelling.")
            + sec("1", "About me") + about
            + sec("2", "My family") + fam
            + sec("3", "Draw your family", "everyone you live with — pets too!")
            + draw_box(h="2.5in"))
    return page(T, "Me & My Family", body, FOOT % 2)


def p3_plants():
    plant = """
<g fill='none' stroke='#111' stroke-width='2.4' stroke-linejoin='round' stroke-linecap='round'>
  <path d='M100,178 q-3,-40 0,-78'/>
  <path d='M100,140 q-26,-8 -30,-32 q26,2 30,24 Z' fill='#fff'/>
  <path d='M100,124 q26,-8 30,-32 q-26,2 -30,24 Z' fill='#fff'/>
  <circle cx='100' cy='84' r='13' fill='#fff'/>
  <g fill='#fff'>
    <ellipse cx='100' cy='62' rx='8' ry='12'/><ellipse cx='100' cy='106' rx='8' ry='12'/>
    <ellipse cx='78' cy='84' rx='12' ry='8'/><ellipse cx='122' cy='84' rx='12' ry='8'/>
    <ellipse cx='84' cy='68' rx='9' ry='9'/><ellipse cx='116' cy='68' rx='9' ry='9'/>
    <ellipse cx='84' cy='100' rx='9' ry='9'/><ellipse cx='116' cy='100' rx='9' ry='9'/>
  </g>
  <path d='M60,178 H140' stroke-width='2'/>
  <path d='M100,178 q-14,10 -26,16 M100,178 q0,14 0,18 M100,178 q14,10 26,16' stroke-width='2'/>
  <!-- label lines -->
  <g stroke-width='1.4'>
    <line x1='100' y1='72' x2='152' y2='58'/>
    <line x1='118' y1='120' x2='154' y2='112'/>
    <line x1='100' y1='150' x2='152' y2='150'/>
    <line x1='114' y1='190' x2='152' y2='186'/>
  </g>
  <g font-family=%r font-size='9' font-weight='700' fill='#111' stroke='none'>
    <rect x='152' y='50' width='42' height='15' rx='4' fill='#fff' stroke='#111' stroke-width='1.6'/>
    <rect x='152' y='104' width='42' height='15' rx='4' fill='#fff' stroke='#111' stroke-width='1.6'/>
    <rect x='152' y='142' width='42' height='15' rx='4' fill='#fff' stroke='#111' stroke-width='1.6'/>
    <rect x='152' y='178' width='42' height='15' rx='4' fill='#fff' stroke='#111' stroke-width='1.6'/>
  </g>
</g>""" % FONT
    bank = ("<div class='wordbox'><span>flower</span><span>leaf</span><span>stem</span>"
            "<span>root</span></div>")
    gives = (
      "<div class='mcq' style='text-align:center'>Circle what plants give us: &nbsp;"
      "<span class='opt'>fruits</span><span class='opt'>plastic</span>"
      "<span class='opt'>fresh air</span><span class='opt'>vegetables</span>"
      "<span class='opt'>glass</span><span class='opt'>flowers</span></div>")
    needs = (
      "<div class='mcq' style='text-align:center'>A plant needs "
      "%s , %s and soil to grow.</div>"
      "<div class='wordbox'><span>water</span><span>sunlight</span></div>"
      % (blankline(120), blankline(120)))
    body = (instr("Parts of a plant — write each name in the correct box.",
                  "Use the word bank below.")
            + "<div class='center'><svg viewBox='40 30 170 180' width='60%' "
              "style='max-height:4.3in'>" + plant + "</svg></div>"
            + bank
            + sec("2", "Plants give us…") + gives
            + sec("3", "What does a plant need?") + needs)
    return page(T, "Plants", body, FOOT % 3)


def p4_animals():
    homes = [("Dog", "Kennel"), ("Bird", "Nest"), ("Bee", "Hive"),
             ("Lion", "Den"), ("Horse", "Stable"), ("Spider", "Web")]
    babies = "<div style='display:grid;grid-template-columns:1fr 1fr;gap:8px 30px'>"
    for a, b in [("Cat", "kitten"), ("Dog", "puppy"), ("Cow", "calf"), ("Hen", "chick")]:
        babies += ("<div class='mcq'>Baby %s = %s</div>" % (a.lower(), blankline(130)))
    babies += "</div>"
    bank = ("<div class='wordbox'><span>puppy</span><span>calf</span><span>chick</span>"
            "<span>kitten</span></div>")
    body = (instr("Where do they live? Match each animal to its home.")
            + match_cols(homes, seed=7)
            + sec("2", "Animal babies", "use the word bank")
            + babies + bank)
    return page(T, "Animals", body, FOOT % 4)


def p5_body():
    senses = [("Eyes", "I see"), ("Ears", "I hear"), ("Nose", "I smell"),
              ("Tongue", "I taste"), ("Skin", "I touch")]
    counts = "<div style='display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px 18px'>"
    for part in ["eyes", "nose", "ears", "hands", "fingers", "teeth (about)"]:
        counts += ("<div class='mcq' style='text-align:center'>"
                   "<span class='bigblank' style='width:52px;height:34px'></span> %s</div>" % part)
    counts += "</div>"
    habits = check_items([
        "I brush my teeth two times a day.",
        "I wash my hands before eating.",
        "I sleep early and wake up fresh.",
    ])
    body = (instr("My five senses! Match the body part to what it does.")
            + match_cols(senses, seed=3)
            + sec("2", "Count on your body", "write the number")
            + counts
            + sec("3", "Healthy me", "tick ✓ the habits you follow")
            + habits)
    return page(T, "My Body & Senses", body, FOOT % 5)


def p6_food():
    bank = ("<div class='wordbox'><span>apple</span><span>chips</span><span>milk</span>"
            "<span>cola</span><span>rice &amp; dal</span><span>candy</span>"
            "<span>banana</span><span>ice cream</span></div>")
    table = (
      "<table class='numgrid' style='margin:8px auto'>"
      "<tr><td style='width:3in;height:.45in'><b>Everyday food ✓</b></td>"
      "<td style='width:3in'><b>Sometimes food (treats)</b></td></tr>"
      + "".join("<tr><td style='height:.5in'></td><td></td></tr>" for _ in range(4))
      + "</table>")
    meals = (
      "<div class='mcq'>1. In the morning I eat %s</div>"
      "<div class='mcq'>2. My favourite fruit is %s</div>"
      "<div class='mcq'>3. Before eating I always %s my hands.</div>"
      % (blankline(220), blankline(220), blankline(140)))
    body = (instr("Sort the foods! Write each one in the right column.",
                  "Everyday food makes you strong. Sometimes food is a treat.")
            + bank + table
            + sec("2", "My meals") + meals)
    return page(T, "Food & Health", body, FOOT % 6)


def p7_water():
    sources = (
      "<div class='mcq' style='text-align:center'>Circle where water comes from: &nbsp;"
      "<span class='opt'>rain</span><span class='opt'>river</span>"
      "<span class='opt'>well</span><span class='opt'>rock</span>"
      "<span class='opt'>sea</span><span class='opt'>tap</span></div>")
    uses = (
      "<div class='mcq'>We use water for %s , %s and %s .</div>"
      "<div class='wordbox'><span>drinking</span><span>bathing</span><span>cooking</span></div>"
      % (blankline(130), blankline(130), blankline(130)))
    dodont = (
      "<table class='numgrid' style='margin:8px auto'>"
      "<tr><td style='width:4.2in;height:.42in;text-align:left;padding-left:10px'>"
      "Turn off the tap while brushing.</td><td style='width:1in'></td></tr>"
      "<tr><td style='text-align:left;padding-left:10px;height:.42in'>"
      "Let the tap run and run.</td><td></td></tr>"
      "<tr><td style='text-align:left;padding-left:10px;height:.42in'>"
      "Use a bucket for a bath.</td><td></td></tr>"
      "<tr><td style='text-align:left;padding-left:10px;height:.42in'>"
      "Fix a dripping tap.</td><td></td></tr>"
      "</table>"
      "<div style='text-align:center;font-size:12pt;font-weight:600'>"
      "Write ✓ for good, ✗ for wasteful.</div>")
    rain = ("<div class='mcq' style='text-align:center'>Rain falls from "
            "<span class='opt'>clouds</span><span class='opt'>trees</span> — circle one!</div>")
    body = (instr("Water is precious! Answer the questions.")
            + sec("1", "Where does water come from?") + sources
            + sec("2", "How do we use water?") + uses
            + sec("3", "Save water!", "✓ or ✗ in the box") + dodont
            + sec("4", "Quick one") + rain)
    return page(T, "Water", body, FOOT % 7)


def p8_seasons():
    pairs = [("Hot summer ☀", "Cap & cold water"), ("Rainy monsoon ☔", "Umbrella & raincoat"),
             ("Cold winter ❄", "Sweater & socks")]
    fill = (
      "<div class='mcq'>1. In summer the days are "
      "<span class='opt'>hot</span><span class='opt'>cold</span> .</div>"
      "<div class='mcq'>2. In the monsoon, clouds bring "
      "<span class='opt'>rain</span><span class='opt'>snow</span> .</div>"
      "<div class='mcq'>3. In winter we wear "
      "<span class='opt'>warm</span><span class='opt'>wet</span> clothes.</div>")
    draw = draw_box(h="2.2in", label="Draw your favourite season!")
    body = (instr("Match each season to what we use.")
            + match_cols(pairs, seed=13)
            + sec("2", "Circle the right word") + fill
            + sec("3", "Draw it!") + draw)
    return page(T, "Seasons & Weather", body, FOOT % 8)


def p9_safety():
    lights = (
      "<div class='mcq'>1. <b>RED</b> light means %s</div>"
      "<div class='mcq'>2. <b>YELLOW</b> light means %s</div>"
      "<div class='mcq'>3. <b>GREEN</b> light means %s</div>"
      "<div class='wordbox'><span>GO</span><span>STOP</span><span>WAIT / GET READY</span></div>"
      % (blankline(170), blankline(170), blankline(170)))
    rules = check_items([
        "I cross the road holding a grown-up's hand.",
        "I wear my helmet when I ride my cycle.",
        "I never play with fire or plugs.",
        "I know my parent's phone number.",
    ])
    phone = ("<div class='mcq'>My grown-up's phone number: "
             + "".join("<span class='bigblank' style='width:34px;height:36px;margin:0 2px'>"
                       "</span>" for _ in range(10)) + "</div>")
    body = (instr("Safety first! Fill in what each traffic light means.")
            + lights
            + sec("2", "My safety rules", "tick ✓ each rule you follow")
            + rules
            + sec("3", "Super important!", "learn it by heart") + phone)
    return page(T, "Staying Safe", body, FOOT % 9)


def p10_helpers():
    pairs = [("Doctor", "Makes us healthy"), ("Teacher", "Helps us learn"),
             ("Farmer", "Grows our food"), ("Police", "Keeps us safe"),
             ("Postman", "Brings letters"), ("Cook", "Makes tasty food")]
    quiz = (
      "<div class='mcq'>1. Who helps you when you are sick? %s</div>"
      "<div class='mcq'>2. Who teaches you at school? %s</div>"
      "<div class='mcq'>3. When I grow up, I want to be %s</div>"
      % (blankline(180), blankline(180), blankline(180)))
    body = (instr("Community helpers! Match the helper to their work.")
            + match_cols(pairs, seed=17)
            + sec("2", "Think and write") + quiz)
    return page(T, "People Who Help Us", body, FOOT % 10)


def build():
    pages = [
        p_cover(T, S, EMBLEM, tag="EVS PRACTICE WORKBOOK",
                tag2="My World · Plants · Animals · Body · Water · Safety"),
        p2_family(), p3_plants(), p4_animals(), p5_body(),
        p6_food(), p7_water(), p8_seasons(), p9_safety(), p10_helpers(),
    ]
    return document(pages)
