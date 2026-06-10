# -*- coding: utf-8 -*-
import math
from engine import star_path, rays, ribbon

def _gear_pts(cx, cy, ro, ri, teeth):
    pts = []
    for i in range(teeth):
        a = 2*math.pi*i/teeth
        ht = math.pi/teeth*0.32
        b = a + math.pi/teeth
        pts += [(cx+ro*math.cos(a-ht), cy+ro*math.sin(a-ht)),
                (cx+ro*math.cos(a+ht), cy+ro*math.sin(a+ht)),
                (cx+ri*math.cos(b-ht), cy+ri*math.sin(b-ht)),
                (cx+ri*math.cos(b+ht), cy+ri*math.sin(b+ht))]
    return pts

def _gear(cx, cy, ro, ri, teeth, hub=True):
    p = _gear_pts(cx, cy, ro, ri, teeth)
    d = "M%.1f,%.1f " % p[0] + " ".join("L%.1f,%.1f" % q for q in p[1:]) + " Z"
    g = "<path d='%s' fill='#fff'/>" % d
    if hub: g += "<circle cx='%g' cy='%g' r='%g' fill='#fff'/>" % (cx, cy, ro*0.34)
    return g

# ---- robot (coloring page), viewBox 0 0 200 200 ----------------------------
COLORING = """
<g fill='none' stroke='#111' stroke-width='2.4' stroke-linejoin='round' stroke-linecap='round'>
  <!-- background gears + bolt + sparkles -->
  <g stroke-width='2'>%s</g>
  <g stroke-width='2'>%s</g>
  <path d='M150,34 m-12,0 l6,-10 l12,0 l6,10 l-6,10 l-12,0 Z' fill='#fff'/>
  <circle cx='156' cy='34' r='5' fill='#fff'/>
  <path d='%s' fill='#fff' stroke-width='1.6'/>
  <path d='%s' fill='#fff' stroke-width='1.6'/>
  <!-- ground -->
  <path d='M20,188 H180' stroke-width='2.2'/>
  <!-- legs + feet -->
  <rect x='80' y='150' width='16' height='30' rx='6' fill='#fff'/>
  <rect x='104' y='150' width='16' height='30' rx='6' fill='#fff'/>
  <rect x='73' y='178' width='26' height='10' rx='4' fill='#fff'/>
  <rect x='101' y='178' width='26' height='10' rx='4' fill='#fff'/>
  <!-- arms + hands (left waving up, right down) -->
  <rect x='46' y='62' width='14' height='46' rx='7' fill='#fff' transform='rotate(28 53 85)'/>
  <circle cx='44' cy='64' r='8' fill='#fff'/>
  <rect x='140' y='104' width='14' height='44' rx='7' fill='#fff' transform='rotate(18 147 126)'/>
  <circle cx='152' cy='150' r='8' fill='#fff'/>
  <!-- body -->
  <rect x='64' y='100' width='72' height='56' rx='12' fill='#fff'/>
  <circle cx='100' cy='118' r='10' fill='#fff'/>
  <path d='M100,118 L106,112' stroke-width='1.8'/>
  <rect x='80' y='136' width='40' height='12' rx='3' fill='#fff'/>
  <circle cx='86' cy='142' r='2' fill='#111'/><circle cx='100' cy='142' r='2' fill='#111'/>
  <circle cx='114' cy='142' r='2' fill='#111'/>
  <!-- neck -->
  <rect x='92' y='90' width='16' height='12' fill='#fff'/>
  <!-- head -->
  <rect x='70' y='44' width='60' height='48' rx='12' fill='#fff'/>
  <line x1='100' y1='44' x2='100' y2='30' stroke-width='2'/>
  <circle cx='100' cy='27' r='4.5' fill='#fff'/>
  <circle cx='86' cy='64' r='9' fill='#fff'/><circle cx='86' cy='64' r='3' fill='#111'/>
  <circle cx='114' cy='64' r='9' fill='#fff'/><circle cx='114' cy='64' r='3' fill='#111'/>
  <rect x='86' y='78' width='28' height='8' rx='3' fill='#fff'/>
  <line x1='95' y1='78' x2='95' y2='86'/><line x1='105' y1='78' x2='105' y2='86'/>
  <circle cx='70' cy='68' r='2.6' fill='#fff'/><circle cx='130' cy='68' r='2.6' fill='#fff'/>
</g>
""" % (_gear(40,150,16,11,7), _gear(168,165,14,9,7),
       star_path(34,52,7,3), star_path(176,120,6,2.6))

# ---- cover emblem ----------------------------------------------------------
COVER = """
<g fill='none' stroke='#111' stroke-width='2.6' stroke-linejoin='round' stroke-linecap='round'>
  <circle cx='100' cy='100' r='86'/>
  <circle cx='100' cy='100' r='77'/>
  %s
  <path d='%s' fill='#fff' stroke-width='2.4'/>
  <!-- wrench + screwdriver crossed -->
  <g transform='rotate(-32 100 108)'>
    <rect x='96' y='80' width='8' height='52' rx='3' fill='#fff'/>
    <path d='M92,80 a8,8 0 1 1 16,0 l-4,0 l0,-5 l-8,0 l0,5 Z' fill='#fff'/>
  </g>
  <g transform='rotate(34 100 108)'>
    <rect x='97' y='86' width='6' height='40' rx='2' fill='#fff'/>
    <rect x='94' y='124' width='12' height='14' rx='4' fill='#fff'/>
  </g>
  <!-- gear behind -->
  <g transform='translate(0,4)'>%s</g>
  %s
</g>
""" % (rays(100,100,58,72,24,1.6), star_path(100,70,16,7),
       _gear(100,104,20,14,8), ribbon(100,158,104,"BUILD IT"))

CORNER = ("<svg viewBox='-12 -12 24 24' width='100%%' height='100%%'><g fill='#fff' stroke='#111' "
          "stroke-width='1.4' stroke-linejoin='round'>" + _gear(0,0,10,6.5,7) + "</g></svg>")

ICON_START = ("<g fill='#fff' stroke='#111' stroke-width='4' stroke-linejoin='round'>"
              + _gear(50,48,26,17,7) + "</g>")
ICON_END = """<g fill='#fff' stroke='#111' stroke-width='4' stroke-linejoin='round' stroke-linecap='round'>
  <rect x='26' y='28' width='48' height='40' rx='8'/>
  <line x1='50' y1='28' x2='50' y2='18'/><circle cx='50' cy='15' r='4'/>
  <circle cx='40' cy='44' r='5'/><circle cx='60' cy='44' r='5'/>
  <rect x='40' y='56' width='20' height='6' rx='2'/></g>"""  # robot head

theme = {
  "key": "engineer",
  "title": "ENGINEER",
  "subtitle": "Mechanical Activity Book",
  "seed": 211,
  "words": ["GEAR","BOLT","ROBOT","MOTOR","WHEEL","TOOL","LEVER","ENGINE"],
  "math": [
     ("A robot has 2 arms and 2 legs. How many of these parts in all?", "4"),
     ("You tighten 8 bolts, then 7 more. How many bolts altogether?", "15"),
     ("A machine has 12 gears. 5 are taken out. How many gears are left?", "7"),
     ("Two robots each have 3 wheels. How many wheels in all?", "6"),
     ("You build 9 cars and 4 trucks. How many vehicles is that?", "13"),
     ("There are 14 tools in the box. You use 6. How many are left?", "8"),
  ],
  "count": {"q":"How many gears can you count?", "n":6,
            "icon":"<g fill='none' stroke='#111' stroke-width='5' stroke-linejoin='round'>"
                   + _gear(50,50,30,20,7) + "</g>"},
  "maze": {"cols":12, "rows":12,
           "instr":"Help the gear reach the robot!",
           "sub":"Find the path from START to END."},
  "icon_start": ICON_START, "icon_end": ICON_END,
  "cbn": {
     "reveal":"a robot",
     "legend":{"M":(1,"Gray"), "E":(2,"Blue"), "A":(2,"Blue"), "B":(3,"Green")},
     "grid":[
        "BBBBBBABBBBBB",
        "BBBBBBABBBBBB",
        "BBMMMMMMMMMBB",
        "BBMMMMMMMMMBB",
        "BBMMEEMEEMMBB",
        "BBMMEEMEEMMBB",
        "BBMMMMMMMMMBB",
        "BBMMMMMMMMMBB",
        "BBMMEEEEEMMBB",
        "BBMMMMMMMMMBB",
        "BBMMMMMMMMMBB",
        "BBBBBBBBBBBBB",
     ]},
  "dots": {
     "reveal":"A Gear", "hint":"It has teeth and helps machines turn!",
     "closed":True,
     "points":[(round(x),round(y)) for (x,y) in _gear_pts(50,50,40,28,6)]},
  "design": {
     "title":"Design your own amazing machine or robot!",
     "prompts":[
        "Add gears, buttons, levers and wheels.",
        "Give your robot a name and a special power (what does it do?).",
        "Draw the tools you would use to build it!"]},
  "facts":[
     "Engineers are people who design and build machines, bridges and robots.",
     "A gear is a wheel with teeth; gears turn each other to make machines move.",
     "A lever helps you lift heavy things with less effort — like a seesaw!",
     "Mechanical engineers figure out how things move and fit together."],
  "cover_svg": COVER,
  "coloring_svg": COLORING,
  "corner_svg": CORNER,
}
