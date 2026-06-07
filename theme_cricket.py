# -*- coding: utf-8 -*-
from engine import star_path

# ---- reusable bits ----------------------------------------------------------
def _rays(cx, cy, r0, r1, n=12):
    import math
    out = []
    for i in range(n):
        a = math.radians(i*360.0/n)
        out.append("<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f'/>"
                   % (cx+r0*math.cos(a), cy+r0*math.sin(a),
                      cx+r1*math.cos(a), cy+r1*math.sin(a)))
    return "".join(out)

# ---- big cricket scene (coloring page), viewBox 0 0 200 200 -----------------
# A young batter in batting stance holding a bat, cap, with stumps behind,
# a ball + sun in the sky. All outlined white shapes a child can color.
COLORING = """
<g fill='none' stroke='#111' stroke-width='2.4' stroke-linejoin='round' stroke-linecap='round'>
  <!-- sun, top-left -->
  <g stroke-width='1.8'>%s</g>
  <circle cx='30' cy='30' r='10' fill='#fff'/>
  <!-- flying cricket ball, top-right with seam -->
  <circle cx='168' cy='40' r='12' fill='#fff'/>
  <path d='M159,34 Q168,40 159,46' stroke-width='1.6'/>
  <path d='M177,34 Q168,40 177,46' stroke-width='1.6'/>
  <g stroke-width='1.6'><path d='M150,30 l-9,-4 M152,40 l-10,0 M152,50 l-9,4'/></g>
  <!-- ground line -->
  <path d='M12,182 H188' stroke-width='2.6'/>
  <path d='M30,182 l-6,8 M150,182 l6,8 M90,182 l0,8' stroke-width='1.2'/>
  <!-- three stumps (wicket) behind, to the right of the batter -->
  <g stroke-width='2.2'>
    <rect x='150' y='118' width='6' height='64' rx='2.5' fill='#fff'/>
    <rect x='160' y='118' width='6' height='64' rx='2.5' fill='#fff'/>
    <rect x='170' y='118' width='6' height='64' rx='2.5' fill='#fff'/>
    <!-- two bails on top -->
    <rect x='150' y='113' width='16' height='5' rx='2.5' fill='#fff'/>
    <rect x='160' y='113' width='16' height='5' rx='2.5' fill='#fff'/>
  </g>
  <!-- BATTER ---------------------------------------------------------------- -->
  <!-- back leg -->
  <path d='M70,150 C66,162 62,172 60,182 L74,182 C76,172 80,162 84,152 Z' fill='#fff'/>
  <!-- front leg -->
  <path d='M96,150 C98,162 100,172 102,182 L116,182 C114,172 112,162 110,152 Z' fill='#fff'/>
  <!-- shoes -->
  <path d='M56,182 q-6,0 -6,-4 q0,-4 10,-4 l4,8 Z' fill='#fff'/>
  <path d='M98,182 q-2,-8 8,-8 q10,0 10,4 q0,4 -6,4 Z' fill='#fff'/>
  <!-- body / jersey -->
  <path d='M68,100 Q90,90 112,100 L110,152 L70,152 Z' fill='#fff'/>
  <!-- collar -->
  <path d='M82,98 L90,108 L98,98'/>
  <!-- back (left) arm reaching to bat handle -->
  <path d='M70,108 Q56,116 52,132 L60,138 Q66,124 78,118 Z' fill='#fff'/>
  <!-- front (right) arm reaching to bat handle -->
  <path d='M108,110 Q98,122 60,140 L64,148 Q104,130 116,120 Z' fill='#fff'/>
  <!-- gloves at handle -->
  <circle cx='56' cy='136' r='7' fill='#fff'/>
  <circle cx='62' cy='145' r='7' fill='#fff'/>
  <!-- CRICKET BAT held low, blade pointing down-left -->
  <g stroke-width='2.4'>
    <!-- handle -->
    <path d='M58,128 L46,144' stroke-width='5'/>
    <!-- blade -->
    <path d='M40,140 L52,148 L40,178 Q38,182 33,180 L28,170 Z' fill='#fff'/>
    <path d='M36,150 L44,156' stroke-width='1.4'/>
  </g>
  <!-- head -->
  <circle cx='90' cy='74' r='20' fill='#fff'/>
  <!-- cap: dome + peak pointing left -->
  <path d='M71,72 Q90,52 110,72 Z' fill='#fff'/>
  <path d='M71,72 q-10,1 -14,6 q12,3 14,-2 Z' fill='#fff'/>
  <path d='M90,55 v-5' stroke-width='1.6'/>
  <circle cx='90' cy='50' r='2' fill='#fff'/>
  <!-- face -->
  <circle cx='84' cy='76' r='2.2' fill='#111'/>
  <circle cx='97' cy='76' r='2.2' fill='#111'/>
  <path d='M82,84 q7,5 13,0' fill='none'/>
</g>
""" % (_rays(30,30,13,20,12),)

# ---- cover emblem: crossed bat & ball badge ---------------------------------
COVER = """
<g fill='none' stroke='#111' stroke-width='2.6' stroke-linejoin='round' stroke-linecap='round'>
  <circle cx='100' cy='100' r='86'/>
  <circle cx='100' cy='100' r='77'/>
  <g stroke-width='1.6'>%s</g>
  <!-- star at top -->
  <path d='%s' fill='#fff' stroke-width='2.4'/>
  <!-- crossed bats (X) behind -->
  <g stroke-width='2.4'>
    <!-- bat 1 (handle top-left, blade bottom-right) -->
    <path d='M64,60 L74,50' stroke-width='6'/>
    <path d='M70,66 L80,56 L132,108 Q135,112 131,116 L123,124 Q119,128 116,124 Z' fill='#fff'/>
    <!-- bat 2 (handle top-right, blade bottom-left) -->
    <path d='M136,60 L126,50' stroke-width='6'/>
    <path d='M130,66 L120,56 L68,108 Q65,112 69,116 L77,124 Q81,128 84,124 Z' fill='#fff'/>
  </g>
  <!-- stumps behind centre -->
  <g stroke-width='2'>
    <rect x='92' y='66' width='5' height='40' rx='2' fill='#fff'/>
    <rect x='100' y='66' width='5' height='40' rx='2' fill='#fff'/>
    <rect x='108' y='66' width='5' height='40' rx='2' fill='#fff'/>
  </g>
  <!-- cricket ball at centre with seam -->
  <circle cx='100' cy='118' r='15' fill='#fff'/>
  <path d='M89,110 Q100,118 89,126' stroke-width='1.6'/>
  <path d='M111,110 Q100,118 111,126' stroke-width='1.6'/>
  <!-- ribbon label -->
  <rect x='40' y='150' width='120' height='22' rx='6' fill='#fff' stroke='none'/>
  <path d='M40,150 l-12,11 12,11 Z' fill='#fff'/>
  <path d='M160,150 l12,11 -12,11 Z' fill='#fff'/>
  <rect x='40' y='150' width='120' height='22' rx='6' fill='none' stroke='#111' stroke-width='2'/>
  <text x='100' y='166' text-anchor='middle' font-family="'Nimbus Sans','DejaVu Sans',sans-serif"
        font-size='14' font-weight='800' letter-spacing='3' fill='#111' stroke='none'>PLAY BALL</text>
</g>
""" % (_rays(100,100,58,72,24), star_path(100,40,14,6))

# corner: tiny cricket ball with seam
CORNER = ("<svg viewBox='-12 -12 24 24' width='100%%' height='100%%'>"
          "<circle cx='0' cy='0' r='9' fill='#fff' stroke='#111' stroke-width='1.6'/>"
          "<path d='M-6,-6 Q0,0 -6,6' fill='none' stroke='#111' stroke-width='1'/>"
          "<path d='M6,-6 Q0,0 6,6' fill='none' stroke='#111' stroke-width='1'/></svg>")

# maze icons (0..100 box): start = cricket ball, end = boundary flag + rope
ICON_START = """<g fill='#fff' stroke='#111' stroke-width='4' stroke-linejoin='round' stroke-linecap='round'>
  <circle cx='50' cy='50' r='30'/>
  <path d='M28,32 Q50,50 28,68' fill='none' stroke-width='3'/>
  <path d='M72,32 Q50,50 72,68' fill='none' stroke-width='3'/></g>"""
ICON_END = """<g fill='#fff' stroke='#111' stroke-width='4' stroke-linejoin='round' stroke-linecap='round'>
  <path d='M30,18 V86'/>
  <path d='M30,22 L74,30 L30,40 Z'/>
  <path d='M16,86 H84' stroke-width='5'/></g>"""

theme = {
  "key": "cricket",
  "title": "CRICKET",
  "subtitle": "Activity Book",
  "seed": 73,
  "words": ["BAT","BALL","WICKET","RUNS","SIX","FOUR","BOWLER","CATCH"],
  "math": [
     ("Sam hits a FOUR (4 runs) and then a SIX (6 runs). How many runs in all?", "10"),
     ("A team scores 8 runs in the first over and 7 in the next. How many runs?", "15"),
     ("Mia needs 12 runs to win. She has scored 5. How many runs to go?", "7"),
     ("The bowler takes 3 wickets, then 2 more wickets. How many wickets?", "5"),
     ("There were 11 players. 4 went to bat. How many are waiting?", "7"),
     ("You hit two SIXES (6 runs each). How many runs is that?", "12"),
  ],
  "count": {"q":"How many cricket balls can you count?", "n":6,
            "icon":"<g fill='none' stroke='#111' stroke-width='5' stroke-linejoin='round'>"
                   "<circle cx='50' cy='50' r='34'/>"
                   "<path d='M26,28 Q50,50 26,72' stroke-width='3'/>"
                   "<path d='M74,28 Q50,50 74,72' stroke-width='3'/></g>"},
  "maze": {"cols":12, "rows":12,
           "instr":"Help the ball reach the boundary!",
           "sub":"Find the path from START to END."},
  "icon_start": ICON_START, "icon_end": ICON_END,
  "cbn": {
     "reveal":"a red cricket ball with a white seam",
     "legend":{"R":(1,"Red"), "W":(2,"White"), "G":(3,"Green")},
     # red ball on green, with a curved white seam down the middle
     "grid":[
        "GGGGGGGGGGGGG",
        "GGGGRRRRRGGGG",
        "GGGRRRWRRRRGG",
        "GGRRRRWRRRRGG",
        "GRRRRRWRRRRRG",
        "GRRRRRWRRRRRG",
        "GRRRRRWRRRRRG",
        "GRRRRRWRRRRRG",
        "GRRRRRWRRRRRG",
        "GGRRRRWRRRRGG",
        "GGRRRRWRRRGGG",
        "GGGGRRRRRGGGG",
        "GGGGGGGGGGGGG",
     ]},
  "dots": {
     "reveal":"A Cricket Bat", "hint":"You use it to hit the ball!",
     "closed":True,
     # handle (thin top) -> shoulder -> wide blade -> rounded toe, going
     # down the right side then back up the left side (closed loop).
     "points":[(47,7),(53,7),(53,20),(54,30),(60,34),(63,40),
               (64,48),(64,58),(62,68),(58,78),(53,86),(50,90),
               (47,86),(42,78),(38,68),(36,58),(36,48),(37,40),
               (40,34),(46,30),(46,20)]},
  "design": {
     "title":"Design your very own CRICKET BAT and team cap!",
     "prompts":[
        "Draw a cool pattern or your name on the bat.",
        "Pick your team colors and decorate the cap.",
        "Give your team a name and draw its flag!"]},
  "facts":[
     "A cricket match can last just a few hours, or even five whole days!",
     "Hitting the ball over the boundary without a bounce scores SIX runs.",
     "The bowler tries to knock the bails off the top of the stumps.",
     "A red cricket ball is very hard, so players wear pads and helmets."],
  "cover_svg": COVER,
  "coloring_svg": COLORING,
  "corner_svg": CORNER,
}

assert len(set(map(len, theme["cbn"]["grid"]))) == 1
