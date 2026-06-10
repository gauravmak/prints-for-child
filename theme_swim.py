# -*- coding: utf-8 -*-
from engine import star_path, rays, ribbon

def _goggles(cx, cy, lr, sep):
    """outline points for a pair of swim goggles centred at (cx,cy)."""
    lx, rx = cx-sep, cx+sep
    return [(lx-lr,cy-lr*0.6),(lx,cy-lr),(lx+lr*0.6,cy-lr*0.55),(cx,cy-lr*0.35),
            (rx-lr*0.6,cy-lr*0.55),(rx,cy-lr),(rx+lr,cy-lr*0.6),(rx+lr*1.1,cy),
            (rx+lr,cy+lr*0.6),(rx,cy+lr),(rx-lr*0.6,cy+lr*0.55),(cx,cy+lr*0.3),
            (lx+lr*0.6,cy+lr*0.55),(lx,cy+lr),(lx-lr,cy+lr*0.6),(lx-lr*1.1,cy)]

# ---- coloring page: a young swimmer by the pool, viewBox 0 0 200 200 -------
COLORING = """
<g fill='none' stroke='#111' stroke-width='2.4' stroke-linejoin='round' stroke-linecap='round'>
  <!-- sun, top-right -->
  <g stroke-width='1.8'>%s</g>
  <circle cx='172' cy='32' r='11' fill='#fff'/>
  <!-- pool, bottom-right, with fish + ripples -->
  <rect x='110' y='150' width='78' height='38' rx='10' fill='#fff'/>
  <path d='M114,160 q8,-5 16,0 t16,0 t16,0 t10,0' stroke-width='1.6'/>
  <path d='M114,172 q8,-5 16,0 t16,0 t16,0 t10,0' stroke-width='1.6'/>
  <g><path d='M150,180 q-10,-7 0,-12 q-3,6 0,6 q3,0 0,-6 q10,5 0,12 Z' fill='#fff'/>
     <path d='M150,178 l8,-3 0,6 Z' fill='#fff'/><circle cx='146' cy='176' r='1' fill='#111'/></g>
  <!-- beach ball floating -->
  <circle cx='128' cy='146' r='11' fill='#fff'/>
  <path d='M128,135 v22 M117,146 h22 M120,139 q8,7 16,0' stroke-width='1.4'/>
  <!-- deck -->
  <path d='M14,186 H104' stroke-width='2.2'/>
  <!-- legs + feet -->
  <rect x='62' y='128' width='12' height='42' rx='6' fill='#fff'/>
  <rect x='78' y='128' width='12' height='42' rx='6' fill='#fff'/>
  <ellipse cx='66' cy='172' rx='9' ry='4' fill='#fff'/>
  <ellipse cx='86' cy='172' rx='9' ry='4' fill='#fff'/>
  <!-- arms up -->
  <rect x='44' y='62' width='12' height='40' rx='6' fill='#fff' transform='rotate(34 50 82)'/>
  <circle cx='40' cy='60' r='7' fill='#fff'/>
  <rect x='96' y='62' width='12' height='40' rx='6' fill='#fff' transform='rotate(-34 102 82)'/>
  <circle cx='112' cy='60' r='7' fill='#fff'/>
  <!-- swimsuit body -->
  <path d='M58,88 Q76,80 94,88 L88,130 L64,130 Z' fill='#fff'/>
  <path d='M66,90 L70,86 M86,90 L82,86'/>
  <path d='%s' fill='#fff' stroke-width='1.6'/>
  <!-- head + swim cap + goggles -->
  <circle cx='76' cy='66' r='20' fill='#fff'/>
  <path d='M57,64 Q76,40 95,64'/>
  <circle cx='84' cy='42' r='2.4' fill='#fff'/>
  <circle cx='69' cy='68' r='6.5' fill='#fff'/><circle cx='84' cy='68' r='6.5' fill='#fff'/>
  <line x1='75' y1='68' x2='78' y2='68'/>
  <path d='M62,67 q-6,-1 -6,3 M91,67 q6,-1 6,3' stroke-width='1.6'/>
  <circle cx='69' cy='68' r='1.6' fill='#111'/><circle cx='84' cy='68' r='1.6' fill='#111'/>
  <path d='M69,80 q7,5 14,0'/>
  <!-- water droplets -->
  <g stroke-width='1.6'><path d='M100,108 q3,4 0,6 q-3,-2 0,-6 Z' fill='#fff'/>
    <path d='M110,120 q3,4 0,6 q-3,-2 0,-6 Z' fill='#fff'/></g>
</g>
""" % (rays(172,32,14,21,12), star_path(76,108,8,3.4))

# ---- cover emblem ----------------------------------------------------------
COVER = ("""
<g fill='none' stroke='#111' stroke-width='2.6' stroke-linejoin='round' stroke-linecap='round'>
  <circle cx='100' cy='100' r='86'/>
  <circle cx='100' cy='100' r='77'/>
  %s
  <path d='%s' fill='#fff' stroke-width='2.4'/>
  <!-- goggles -->
  <g transform='translate(0,-4)'><path d='%s' fill='#fff'/>
     <circle cx='84' cy='102' r='10' fill='#fff'/><circle cx='116' cy='102' r='10' fill='#fff'/>
     <line x1='94' y1='102' x2='106' y2='102'/></g>
  <!-- waves below goggles -->
  <g stroke-width='2.2'>
    <path d='M58,128 q11,-7 22,0 t22,0 t22,0'/>
    <path d='M58,138 q11,-7 22,0 t22,0 t22,0'/></g>
  %s
</g>
""" % (rays(100,100,58,72,24,1.6), star_path(100,68,16,7),
       "M70,102 a16,12 0 0 1 60,0 a16,12 0 0 1 -60,0 Z", ribbon(100,160,96,"SPLASH!")))

CORNER = ("<svg viewBox='-12 -12 24 24' width='100%%' height='100%%'>"
          "<path d='M0,-9 q7,9 0,14 q-7,-5 0,-14 Z' fill='#fff' stroke='#111' "
          "stroke-width='1.6' stroke-linejoin='round'/></svg>")  # water drop

ICON_START = ("<g fill='#fff' stroke='#111' stroke-width='4' stroke-linejoin='round'>"
              "<circle cx='38' cy='50' r='13'/><circle cx='64' cy='50' r='13'/>"
              "<line x1='51' y1='50' x2='51' y2='50'/><path d='M25,50 h-6 M77,50 h6'/></g>")  # goggles
ICON_END = """<g fill='#fff' stroke='#111' stroke-width='4' stroke-linejoin='round' stroke-linecap='round'>
  <line x1='34' y1='20' x2='34' y2='82'/>
  <path d='M34,24 L66,32 L34,42 Z'/></g>"""  # finish flag

theme = {
  "key": "swim",
  "title": "SWIMMING",
  "subtitle": "Splash Activity Book",
  "seed": 304,
  "words": ["SWIM","POOL","GOGGLES","SPLASH","DIVE","FLOAT","WATER","KICK"],
  "math": [
     ("You swim 6 laps, then 5 more. How many laps in all?", "11"),
     ("There are 12 kids in the pool. 4 get out. How many are still swimming?", "8"),
     ("You dive 3 times and your friend dives 3 times. How many dives?", "6"),
     ("You blow 8 bubbles, then 7 more. How many bubbles altogether?", "15"),
     ("A pool has 14 floats. 6 are being used. How many floats are left?", "8"),
     ("You kick 9 times, then 4 more. How many kicks in all?", "13"),
  ],
  "count": {"q":"How many fish can you count?", "n":6,
            "icon":"<g fill='none' stroke='#111' stroke-width='6' stroke-linejoin='round'>"
                   "<path d='M16,50 Q40,28 68,50 Q40,72 16,50 Z'/>"
                   "<path d='M68,50 L86,36 L86,64 Z'/>"
                   "<circle cx='30' cy='46' r='3' fill='#111' stroke='none'/></g>"},
  "maze": {"cols":12, "rows":12,
           "instr":"Swim across the pool to the finish flag!",
           "sub":"Find the path from START to END."},
  "icon_start": ICON_START, "icon_end": ICON_END,
  "cbn": {
     "reveal":"a fish",
     "legend":{"F":(1,"Orange"), "T":(1,"Orange"), "E":(2,"Blue"), "B":(3,"Sky Blue")},
     "grid":[
        "BBBBBBBBBBBBB",
        "BBBFFFFFBBBBB",
        "BBFFFFFFFFBTB",
        "BFFEFFFFFFTTB",
        "BFFFFFFFFFFTT",
        "BFFFFFFFFFFTT",
        "BFFFFFFFFFTTB",
        "BBFFFFFFFFBTB",
        "BBBFFFFFBBBBB",
        "BBBBBBBBBBBBB",
     ]},
  "dots": {
     "reveal":"Swim Goggles", "hint":"Wear them to see underwater!",
     "closed":True,
     "points":[(round(x),round(y)) for (x,y) in _goggles(50,45,16,16)]},
  "design": {
     "title":"Design your own swimsuit and a splashy pool!",
     "prompts":[
        "Draw a fun pattern on the swimsuit — stripes, spots or stars.",
        "Add pool toys: a float, a ball, or a slide.",
        "Draw who you like to swim with!"]},
  "facts":[
     "Our bodies can float because we are lighter than the water we push aside.",
     "Take a big breath and blow bubbles out slowly under the water.",
     "Freestyle, backstroke and breaststroke are three ways to swim.",
     "Always swim with a grown-up watching — safety first!"],
  "cover_svg": COVER,
  "coloring_svg": COLORING,
  "corner_svg": CORNER,
}
