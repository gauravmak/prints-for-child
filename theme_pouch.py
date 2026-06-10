# -*- coding: utf-8 -*-
from engine import star_path, rays, ribbon

# ---- big drawstring pouch (coloring page), viewBox 0 0 200 200 --------------
COLORING = """
<g fill='none' stroke='#111' stroke-width='2.4' stroke-linejoin='round' stroke-linecap='round'>
  <!-- sparkles + little sun-ray accent top-left -->
  <path d='%s' fill='#fff' stroke-width='2'/>
  <path d='%s' fill='#fff' stroke-width='1.6'/>
  <!-- spool of thread, top-right -->
  <g>
    <rect x='150' y='28' width='34' height='26' rx='4' fill='#fff'/>
    <line x1='150' y1='34' x2='184' y2='34'/><line x1='150' y1='48' x2='184' y2='48'/>
    <path d='M167,40 q8,2 0,4 q-8,2 0,-4' />
    <path d='M167,42 q14,4 20,-6' stroke-width='1.6'/>
  </g>
  <!-- button, bottom-left -->
  <g>
    <circle cx='34' cy='150' r='15' fill='#fff'/>
    <circle cx='30' cy='146' r='1.8' fill='#111'/><circle cx='38' cy='146' r='1.8' fill='#111'/>
    <circle cx='30' cy='154' r='1.8' fill='#111'/><circle cx='38' cy='154' r='1.8' fill='#111'/>
  </g>
  <!-- needle + thread, bottom-right -->
  <g>
    <line x1='150' y1='176' x2='182' y2='150' stroke-width='2'/>
    <ellipse cx='151' cy='175' rx='3' ry='1.6' transform='rotate(-39 151 175)'/>
    <path d='M151,176 q-14,-2 -18,8 q-2,8 8,8' stroke-width='1.6'/>
  </g>
  <!-- ground -->
  <path d='M22,188 H178' stroke-width='2.2'/>
  <!-- drawstrings tied in a bow at the cinch -->
  <path d='M86,80 q-16,-12 -26,-2 q-6,8 4,10 q10,1 22,-8 Z' fill='#fff'/>
  <path d='M114,80 q16,-12 26,-2 q6,8 -4,10 q-10,1 -22,-8 Z' fill='#fff'/>
  <circle cx='100' cy='80' r='6' fill='#fff'/>
  <path d='M92,84 q-8,16 -6,26 M108,84 q8,16 6,26'/>
  <!-- gathered top above the cinch -->
  <path d='M80,86 q3,-10 -1,-16 M89,88 q2,-12 -1,-18 M100,88 q0,-12 0,-18
           M111,88 q-2,-12 1,-18 M120,86 q-3,-10 1,-16' stroke-width='1.8'/>
  <!-- cinch band -->
  <path d='M76,86 Q100,80 124,86 L124,96 Q100,90 76,96 Z' fill='#fff'/>
  <!-- pouch body -->
  <path d='M74,94 Q64,150 84,172 Q100,182 116,172 Q136,150 126,94 Q100,100 74,94 Z' fill='#fff'/>
  <!-- decorations to colour: heart + dots -->
  <path d='M100,150 c-9,-12 -22,-2 -10,8 l10,9 10,-9 c12,-10 -1,-20 -10,-8 Z' fill='#fff'/>
  <circle cx='86' cy='122' r='2.4' fill='#fff'/><circle cx='114' cy='122' r='2.4' fill='#fff'/>
  <circle cx='100' cy='116' r='2.4' fill='#fff'/>
  <path d='%s' fill='#fff' stroke-width='1.6'/>
</g>
""" % (star_path(40,40,9,3.8), star_path(168,170,6,2.6), star_path(150,120,6,2.6))

# ---- cover emblem ----------------------------------------------------------
COVER = """
<g fill='none' stroke='#111' stroke-width='2.6' stroke-linejoin='round' stroke-linecap='round'>
  <circle cx='100' cy='100' r='86'/>
  <circle cx='100' cy='100' r='77'/>
  %s
  <path d='%s' fill='#fff' stroke-width='2.4'/>
  <!-- little pouch -->
  <path d='M78,84 Q100,79 122,84 L122,92 Q100,87 78,92 Z' fill='#fff'/>
  <path d='M80,90 Q72,128 88,144 Q100,151 112,144 Q128,128 120,90 Q100,95 80,90 Z' fill='#fff'/>
  <path d='M86,86 q-12,-8 -20,-1 M114,86 q12,-8 20,-1' stroke-width='2'/>
  <path d='M96,120 c-6,-8 -15,-1 -7,5 l7,6 7,-6 c8,-6 -1,-13 -7,-5 Z' fill='#fff'/>
  <!-- needle bottom-right of pouch -->
  <line x1='126' y1='150' x2='146' y2='132' stroke-width='2'/>
  %s
</g>
""" % (rays(100,100,58,72,24,1.6), star_path(100,72,16,7), ribbon(100,158,108,"HANDMADE"))

CORNER = ("<svg viewBox='-12 -12 24 24' width='100%%' height='100%%'>"
          "<path d='M0,-7 c-6,-8 -16,-1 -7,6 l7,7 7,-7 c9,-7 -1,-14 -7,-6 Z' "
          "fill='#fff' stroke='#111' stroke-width='1.6' stroke-linejoin='round'/></svg>")

ICON_START = """<g fill='#fff' stroke='#111' stroke-width='4' stroke-linejoin='round'>
  <rect x='22' y='34' width='40' height='30' rx='5'/>
  <line x1='22' y1='42' x2='62' y2='42'/><line x1='22' y1='56' x2='62' y2='56'/></g>"""  # spool
ICON_END = """<g fill='#fff' stroke='#111' stroke-width='4' stroke-linejoin='round' stroke-linecap='round'>
  <line x1='28' y1='74' x2='70' y2='30'/>
  <ellipse cx='30' cy='72' rx='6' ry='3.5' transform='rotate(-46 30 72)'/></g>"""  # needle

theme = {
  "key": "pouch",
  "title": "POUCH CRAFT",
  "subtitle": "Activity Book",
  "seed": 137,
  "words": ["POUCH","FABRIC","THREAD","NEEDLE","BUTTON","BEAD","SEW","ZIP"],
  "math": [
     ("You sew 6 stitches, then 5 more. How many stitches in all?", "11"),
     ("A jar has 12 beads. You use 4. How many beads are left?", "8"),
     ("You sew on 8 red buttons and 7 blue buttons. How many buttons?", "15"),
     ("One pouch needs 2 strings. How many strings for 3 pouches?", "6"),
     ("There are 14 pins. 5 fall on the floor. How many pins left?", "9"),
     ("You add 9 sequins, then 4 more. How many sequins altogether?", "13"),
  ],
  "count": {"q":"How many buttons can you count?", "n":6,
            "icon":"<g fill='none' stroke='#111' stroke-width='6'>"
                   "<circle cx='50' cy='50' r='34'/>"
                   "<circle cx='40' cy='40' r='4' fill='#111' stroke='none'/>"
                   "<circle cx='60' cy='40' r='4' fill='#111' stroke='none'/>"
                   "<circle cx='40' cy='60' r='4' fill='#111' stroke='none'/>"
                   "<circle cx='60' cy='60' r='4' fill='#111' stroke='none'/></g>"},
  "maze": {"cols":12, "rows":12,
           "instr":"Help the thread reach the needle!",
           "sub":"Find the path from START to END."},
  "icon_start": ICON_START, "icon_end": ICON_END,
  "cbn": {
     "reveal":"a little pouch",
     "legend":{"P":(1,"Pink"), "T":(2,"Brown"), "B":(3,"Blue")},
     "grid":[
        "BBBBTBTBBBBBB",
        "BBBBTBTBBBBBB",
        "BBBTTTTTBBBBB",
        "BBPPPPPPPBBBB",
        "BPPPPPPPPPBBB",
        "BPPPPPPPPPBBB",
        "BPPPTTTPPPBBB",
        "BPPPTTTPPPBBB",
        "BPPPPPPPPPBBB",
        "BBPPPPPPPBBBB",
        "BBBPPPPPBBBBB",
        "BBBBBBBBBBBBB",
     ]},
  "dots": {
     "reveal":"A Pouch", "hint":"You can keep little treasures in it!",
     "closed":True,
     "points":[(50,18),(58,22),(60,30),(70,34),(78,42),(82,54),(80,68),(72,80),
               (60,86),(50,88),(40,86),(28,80),(20,68),(18,54),(22,42),(30,34),
               (40,30),(42,22)]},
  "design": {
     "title":"Design your very own treasure pouch!",
     "prompts":[
        "Draw a pattern: stripes, dots, stars or flowers.",
        "Add a button, a zip, or a drawstring bow on top.",
        "Write your name on it and draw what you keep inside!"]},
  "facts":[
     "A pouch is a tiny bag — perfect for coins, beads or little treasures.",
     "Long ago, people sewed pouches by hand before zippers were invented.",
     "A running stitch is the easiest stitch — in and out, in and out!",
     "You can decorate a pouch with buttons, beads, ribbons or fabric paint."],
  "cover_svg": COVER,
  "coloring_svg": COLORING,
  "corner_svg": CORNER,
}
