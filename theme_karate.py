# -*- coding: utf-8 -*-
from engine import star_path

# ---- reusable bits ----------------------------------------------------------
STAR = star_path(0,0,1)  # placeholder; use full helper inline below

def _rays(cx, cy, r0, r1, n=12):
    import math
    out = []
    for i in range(n):
        a = math.radians(i*360.0/n)
        out.append("<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f'/>"
                   % (cx+r0*math.cos(a), cy+r0*math.sin(a),
                      cx+r1*math.cos(a), cy+r1*math.sin(a)))
    return "".join(out)

# ---- big karate kid (coloring page), viewBox 0 0 200 200 --------------------
COLORING = """
<g fill='none' stroke='#111' stroke-width='2.4' stroke-linejoin='round' stroke-linecap='round'>
  <!-- little rising sun, top-left corner -->
  <g stroke-width='1.8'>%s</g>
  <circle cx='28' cy='28' r='9' fill='#fff'/>
  <!-- two clouds, top-right -->
  <path d='M150,30 q4,-9 13,-6 q5,-7 13,-2 q9,-1 8,8 q-17,2 -34,0 Z' fill='#fff'/>
  <!-- floor / dojo mat -->
  <path d='M14,186 H186' stroke-width='2.6'/>
  <path d='M40,186 l16,-12 M96,186 v-12 M152,186 l-16,-12' stroke-width='1.4'/>
  <!-- back (left) trouser leg -->
  <path d='M86,150 C78,162 70,172 60,185 L74,185 C82,174 90,164 96,154 Z' fill='#fff'/>
  <!-- front (right) trouser leg -->
  <path d='M112,152 C116,165 120,175 124,185 L138,185 C134,172 128,160 122,150 Z' fill='#fff'/>
  <!-- feet -->
  <ellipse cx='64' cy='186' rx='10' ry='4' fill='#fff'/>
  <ellipse cx='132' cy='186' rx='10' ry='4' fill='#fff'/>
  <!-- chambered (left) arm, drawn behind jacket -->
  <path d='M74,102 Q58,106 56,122 Q56,135 66,143 L79,140 Q69,128 78,110 Z' fill='#fff'/>
  <circle cx='69' cy='145' r='9' fill='#fff'/>
  <!-- gi jacket torso -->
  <path d='M66,100 Q100,86 134,100 L122,150 L78,150 Z' fill='#fff'/>
  <!-- lapels / collar V -->
  <path d='M100,90 L83,150 M100,90 L117,150'/>
  <path d='M88,96 L100,112 L112,96'/>
  <!-- belt -->
  <path d='M76,146 Q100,140 124,146 L124,158 Q100,153 76,158 Z' fill='#fff'/>
  <rect x='93' y='143' width='15' height='18' rx='2.5' fill='#fff'/>
  <path d='M96,161 l-3,15 6,0 Z' fill='#fff'/>
  <path d='M104,161 l3,15 -6,0 Z' fill='#fff'/>
  <!-- punching (right) arm -->
  <path d='M126,101 Q148,97 162,103 Q169,106 162,112 Q148,118 124,116 Z' fill='#fff'/>
  <circle cx='170' cy='107' r='11' fill='#fff'/>
  <path d='M164,103 q6,4 0,8'/>
  <!-- head -->
  <circle cx='100' cy='62' r='24' fill='#fff'/>
  <!-- headband -->
  <path d='M76,56 Q100,46 124,56 L124,64 Q100,55 76,64 Z' fill='#fff'/>
  <path d='M123,60 l18,-6 -5,8 11,3 -16,6 -6,-8 Z' fill='#fff'/>
  <!-- face -->
  <circle cx='91' cy='62' r='2.4' fill='#111'/>
  <circle cx='109' cy='62' r='2.4' fill='#111'/>
  <path d='M85,55 l8,3 M115,55 l-8,3'/>
  <ellipse cx='100' cy='73' rx='5' ry='6' fill='#fff'/>
  <!-- POW! impact star + motion lines near fist -->
  <path d='%s' fill='#fff' stroke-width='2'/>
  <path d='%s' fill='#fff' stroke-width='1.6'/>
  <g stroke-width='1.8'><path d='M150,92 l12,4 M150,122 l12,-4 M188,128 l-7,-5'/></g>
</g>
""" % (_rays(28,28,12,19,12), star_path(186,94,11,4.6), star_path(182,122,6,2.6))

# ---- cover emblem: black-belt badge -----------------------------------------
COVER = """
<g fill='none' stroke='#111' stroke-width='2.6' stroke-linejoin='round' stroke-linecap='round'>
  <circle cx='100' cy='100' r='86'/>
  <circle cx='100' cy='100' r='77'/>
  <g stroke-width='1.6'>%s</g>
  <!-- star at top -->
  <path d='%s' fill='#fff' stroke-width='2.4'/>
  <!-- belt band across the middle -->
  <path d='M26,108 Q100,94 174,108 L174,126 Q100,112 26,126 Z' fill='#fff'/>
  <rect x='86' y='102' width='28' height='30' rx='4' fill='#fff'/>
  <path d='M90,132 l-4,20 9,0 Z' fill='#fff'/>
  <path d='M110,132 l4,20 -9,0 Z' fill='#fff'/>
  <rect x='38' y='150' width='124' height='20' rx='6' fill='#fff' stroke='none'/>
  <text x='100' y='165' text-anchor='middle' font-family="'Nimbus Sans','DejaVu Sans',sans-serif"
        font-size='15' font-weight='800' letter-spacing='3' fill='#111' stroke='none'>BLACK BELT</text>
</g>
""" % (_rays(100,100,58,72,24), star_path(100,72,16,7))

CORNER = "<svg viewBox='-12 -12 24 24' width='100%%' height='100%%'><path d='%s' fill='#fff' stroke='#111' stroke-width='1.6' stroke-linejoin='round'/></svg>" % star_path(0,0,11,4.6)

# torii-gate end icon + headband-kid start icon for the maze (0..100 box)
ICON_START = """<g fill='#fff' stroke='#111' stroke-width='4' stroke-linejoin='round'>
  <circle cx='50' cy='42' r='26'/>
  <path d='M22,36 Q50,24 78,36 L78,46 Q50,36 22,46 Z'/>
  <circle cx='40' cy='44' r='3' fill='#111' stroke='none'/>
  <circle cx='60' cy='44' r='3' fill='#111' stroke='none'/>
  <path d='M40,56 q10,8 20,0' fill='none'/></g>"""
ICON_END = """<g fill='#fff' stroke='#111' stroke-width='4' stroke-linejoin='round' stroke-linecap='round'>
  <path d='M12,24 Q50,12 88,24 L84,32 Q50,22 16,32 Z'/>
  <path d='M20,34 H80'/>
  <path d='M30,34 V86 M70,34 V86'/></g>"""

theme = {
  "key": "karate",
  "title": "KARATE",
  "subtitle": "Activity Book",
  "seed": 41,
  "words": ["KICK","PUNCH","BELT","KARATE","DOJO","KATA","BLOCK","SENSEI"],
  "math": [
     ("There are 5 students in class. 3 more arrive. How many students now?", "8"),
     ("A belt has 7 stripes. Sensei adds 2 more. How many stripes?", "9"),
     ("Mia does 9 kicks and 4 punches. How many moves in all?", "13"),
     ("You bow 6 times before class and 6 times after. How many bows?", "12"),
     ("There are 14 mats. 5 are put away. How many are left?", "9"),
     ("Sam breaks 8 boards and Lee breaks 7 boards. How many together?", "15"),
  ],
  "count": {"q":"How many belts can you count?", "n":6,
            "icon":"<g fill='none' stroke='#111' stroke-width='6' stroke-linejoin='round'>"
                   "<path d='M14,44 Q50,32 86,44 L86,58 Q50,48 14,58 Z'/>"
                   "<rect x='42' y='40' width='16' height='22' rx='3'/></g>"},
  "maze": {"cols":12, "rows":12,
           "instr":"Help the student reach the dojo!",
           "sub":"Find the path from START to END."},
  "icon_start": ICON_START, "icon_end": ICON_END,
  "cbn": {
     "reveal":"a gold star",
     "legend":{"Y":(1,"Yellow"), "B":(2,"Blue")},
     "grid":[
        "BBBBBYBBBBB",
        "BBBBYYYBBBB",
        "BBBBYYYBBBB",
        "YYYYYYYYYYY",
        "BYYYYYYYYYB",
        "BBYYYYYYYBB",
        "BBBYYYYYBBB",
        "BBYYYBYYYBB",
        "BYYYBBBYYYB",
        "BYYBBBBBYYB",
        "BBBBBBBBBBB",
     ]},
  "dots": {
     "reveal":"A Trophy", "hint":"It is a prize for a champion!",
     "closed":True,
     "points":[(33,22),(67,22),(73,25),(82,29),(80,40),(70,43),(64,56),(57,64),
               (57,71),(62,71),(62,78),(70,82),(70,90),(30,90),(30,82),(38,78),
               (38,71),(43,71),(43,64),(36,56),(30,43),(20,40),(18,29),(27,25)]},
  "design": {
     "title":"Design your very own KARATE BELT and uniform!",
     "prompts":[
        "Draw a cool pattern or your name on the belt.",
        "Add stripes to show your rank, and decorate the gi (uniform).",
        "Give your dojo a name and draw its flag in the corner!"]},
  "facts":[
     "“Karate” means “empty hand” – you use no weapons, just your body.",
     "Belts start white and can go all the way to black as you learn more.",
     "Students bow to show respect before and after every practice.",
     "“Kata” is a set of moves you practice again and again, like a dance."],
  "cover_svg": COVER,
  "coloring_svg": COLORING,
  "corner_svg": CORNER,
}
