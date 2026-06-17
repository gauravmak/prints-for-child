# -*- coding: utf-8 -*-
import math
from engine import star_path, rays, ribbon, WS_HARD

# ---------------------------------------------------------------------------
# local helpers
# ---------------------------------------------------------------------------
def _soccer_ball(cx, cy, r, sw=2.4):
    """A classic soccer ball: outline circle + a central pentagon and the
    seam lines fanning out to the rim. Everything is fill='#fff' / stroke only
    (NEVER a filled black panel)."""
    out = ["<circle cx='%g' cy='%g' r='%g' fill='#fff'/>" % (cx, cy, r)]
    # central pentagon
    pent = []
    for i in range(5):
        a = math.radians(-90 + i*72)
        pent.append((cx + r*0.34*math.cos(a), cy + r*0.34*math.sin(a)))
    d = "M%.1f,%.1f " % pent[0] + " ".join("L%.1f,%.1f" % p for p in pent[1:]) + " Z"
    out.append("<path d='%s' fill='#fff' stroke-width='%g'/>" % (d, sw*0.8))
    # seams: from each pentagon vertex outward, and short rim hexagon hints
    for i in range(5):
        a = math.radians(-90 + i*72)
        vx, vy = cx + r*0.34*math.cos(a), cy + r*0.34*math.sin(a)
        ex, ey = cx + r*0.95*math.cos(a), cy + r*0.95*math.sin(a)
        out.append("<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f' stroke-width='%g'/>"
                   % (vx, vy, ex, ey, sw*0.7))
    return "".join(out)

def _goal_net(x, y, w, h, sw=2.2):
    """A goal frame with a light criss-cross net (outlines only)."""
    out = ["<path d='M%g,%g V%g M%g,%g V%g M%g,%g H%g' stroke-width='%g'/>"
           % (x, y, y+h, x+w, y, y+h, x, y, x+w, sw)]  # two posts + crossbar
    grid = ["<g stroke-width='%g'>" % (sw*0.42)]
    nx = 5; ny = 4
    for i in range(1, nx):
        gx = x + w*i/nx
        grid.append("<line x1='%g' y1='%g' x2='%g' y2='%g'/>" % (gx, y, gx, y+h))
    for j in range(1, ny):
        gy = y + h*j/ny
        grid.append("<line x1='%g' y1='%g' x2='%g' y2='%g'/>" % (x, gy, x+w, gy))
    grid.append("</g>")
    return "".join(out) + "".join(grid)

# ---------------------------------------------------------------------------
# COLORING PAGE  (viewBox 0 0 200 200)
# A player kicking a soccer ball toward a goal net, with a sun.
# ---------------------------------------------------------------------------
COLORING = """
<g fill='none' stroke='#111' stroke-width='2.4' stroke-linejoin='round' stroke-linecap='round'>
  <!-- sun, top-left -->
  <g stroke-width='1.8'>%s</g>
  <circle cx='30' cy='30' r='10' fill='#fff'/>
  <!-- a couple of clouds, top-right -->
  <path d='M150,30 q4,-9 13,-6 q5,-7 13,-2 q9,-1 8,8 q-17,2 -34,0 Z' fill='#fff'/>
  <!-- ground line -->
  <path d='M12,184 H188' stroke-width='2.6'/>
  <path d='M40,184 l10,-9 M150,184 l-10,-9' stroke-width='1.3'/>

  <!-- GOAL NET on the right -->
  <g transform='translate(0,0)'>%s</g>

  <!-- PLAYER on the left, kicking -->
  <!-- back (planted) leg -->
  <path d='M70,128 C66,142 62,158 60,176 L72,176 C74,160 78,144 82,132 Z' fill='#fff'/>
  <ellipse cx='62' cy='178' rx='11' ry='5' fill='#fff'/>
  <!-- front (kicking) leg, raised toward the ball -->
  <path d='M84,126 C96,128 108,132 118,140 L114,150 C104,144 92,140 82,140 Z' fill='#fff'/>
  <ellipse cx='120' cy='143' rx='10' ry='5' fill='#fff' transform='rotate(20 120 143)'/>
  <!-- shorts -->
  <path d='M66,116 Q86,108 100,118 L96,134 Q86,128 82,134 L78,130 Q72,126 70,132 Z' fill='#fff'/>
  <!-- jersey / torso -->
  <path d='M72,86 Q86,78 98,86 L102,118 Q86,124 70,118 Z' fill='#fff'/>
  <!-- jersey number circle -->
  <circle cx='86' cy='102' r='7' fill='#fff'/>
  <!-- back arm (swung back) -->
  <path d='M74,90 Q60,96 54,108 L60,114 Q66,102 80,98 Z' fill='#fff'/>
  <circle cx='55' cy='112' r='6' fill='#fff'/>
  <!-- front arm (forward for balance) -->
  <path d='M96,90 Q110,92 118,100 L114,106 Q106,100 94,98 Z' fill='#fff'/>
  <circle cx='119' cy='102' r='6' fill='#fff'/>
  <!-- neck -->
  <rect x='82' y='80' width='8' height='8' fill='#fff'/>
  <!-- head -->
  <circle cx='86' cy='68' r='14' fill='#fff'/>
  <!-- simple hair -->
  <path d='M73,64 Q78,52 86,54 Q94,52 99,64 Q92,58 86,59 Q80,58 73,64 Z' fill='#fff'/>
  <!-- face -->
  <circle cx='82' cy='68' r='1.8' fill='#111'/>
  <circle cx='91' cy='68' r='1.8' fill='#111'/>
  <path d='M82,74 q4,3 8,0'/>

  <!-- THE SOCCER BALL, mid-air between player and goal -->
  <g transform='translate(0,0)'>%s</g>
  <!-- little motion lines behind the ball -->
  <g stroke-width='1.6'><path d='M118,118 l-8,-2 M120,128 l-9,0 M118,138 l-8,2'/></g>
</g>
""" % (
    rays(30, 30, 13, 20, 12),
    _goal_net(146, 96, 40, 56),
    _soccer_ball(135, 128, 16),
)

# ---------------------------------------------------------------------------
# COVER EMBLEM  (viewBox 0 0 200 200)
# Round badge: soccer ball + crossed boots, star, ray burst, ribbon "GOAL!"
# ---------------------------------------------------------------------------
def _boot(flip=False):
    # a simple side-view football boot, outline only, drawn in its own group
    s = -1 if flip else 1
    return (
      "<g transform='translate(100,118) scale(%g,1)'>"
      "<path d='M-22,-6 Q-20,-16 -8,-16 Q2,-16 6,-6 L20,-2 Q26,0 26,6 L26,12 "
      "Q26,16 20,16 L-20,16 Q-26,16 -26,10 Q-26,0 -22,-6 Z' fill='#fff'/>"
      "<path d='M-14,16 v5 M-4,16 v5 M6,16 v5 M16,16 v5' stroke-width='1.6'/>"  # studs
      "<path d='M-12,-8 q6,-4 12,0 M-6,-2 q6,-3 12,1' stroke-width='1.4'/>"      # laces
      "</g>" % s
    )

COVER = """
<g fill='none' stroke='#111' stroke-width='2.6' stroke-linejoin='round' stroke-linecap='round'>
  <circle cx='100' cy='100' r='86'/>
  <circle cx='100' cy='100' r='77'/>
  <g stroke-width='1.6'>%s</g>
  <!-- star at top -->
  <path d='%s' fill='#fff' stroke-width='2.4'/>
  <!-- crossed boots behind the ball -->
  <g transform='rotate(-20 100 116)'>%s</g>
  <g transform='rotate(20 100 116)'>%s</g>
  <!-- soccer ball, centre -->
  <g transform='translate(0,-6)'>%s</g>
  <!-- ribbon label -->
  %s
</g>
""" % (
    rays(100, 100, 58, 72, 24, 1.6),
    star_path(100, 70, 16, 7),
    _boot(False),
    _boot(True),
    _soccer_ball(100, 96, 24),
    ribbon(100, 158, 104, "GOAL!"),
)

# ---------------------------------------------------------------------------
# CORNER ICON: tiny soccer ball
# ---------------------------------------------------------------------------
CORNER = ("<svg viewBox='-12 -12 24 24' width='100%%' height='100%%'>"
          "<g fill='#fff' stroke='#111' stroke-width='1.2' stroke-linejoin='round'>"
          + _soccer_ball(0, 0, 10, sw=1.4) + "</g></svg>")

# ---------------------------------------------------------------------------
# MAZE ICONS  (0..100 box): start = ball, end = goal net
# ---------------------------------------------------------------------------
ICON_START = ("<g fill='#fff' stroke='#111' stroke-width='4' stroke-linejoin='round' "
              "stroke-linecap='round'>" + _soccer_ball(50, 50, 30, sw=4) + "</g>")
ICON_END = ("<g fill='#fff' stroke='#111' stroke-width='4' stroke-linejoin='round' "
            "stroke-linecap='round'>" + _goal_net(20, 24, 60, 52, sw=4) + "</g>")

# ---------------------------------------------------------------------------
# THEME DICT
# ---------------------------------------------------------------------------
theme = {
  "key": "football",
  "title": "FOOTBALL",
  "subtitle": "Activity Book",
  "seed": 401,
  "ws_dirs": WS_HARD,
  "words": ["FOOTBALL","GOAL","KICK","PASS","TEAM","REFEREE",
            "STRIKER","DEFENCE","SCORE","MATCH"],
  "math": [
     # 1. groups-of / repeated addition  -> 4 x 5 = 20
     ("There are 4 teams. Each team has 5 players. How many players in all?", "20"),
     # 2. missing addend
     ("Your team scored 7 goals. Fill the blank: 7 + ___ = 15.", "8"),
     # 3. two-step (add then subtract)
     ("A box has 12 balls. You add 9 more, then 6 roll away. How many balls now?", "15"),
     # 4. subtraction within ~30
     ("There are 24 fans cheering. 9 fans go home. How many fans are left?", "15"),
     # 5. simple addition with bigger numbers
     ("The Reds score 13 goals and the Blues score 8. How many goals together?", "21"),
     # 6. equal groups (doubles of pairs)
     ("3 pairs of socks are in the bag. How many socks is that in all?", "6"),
  ],
  "count": {"q":"How many footballs can you count?", "n":9,
            "icon":"<g fill='#fff' stroke='#111' stroke-width='3' stroke-linejoin='round' "
                   "stroke-linecap='round'>" + _soccer_ball(50, 50, 34, sw=3) + "</g>"},
  "maze": {"cols":15, "rows":15,
           "instr":"Dribble the ball to the goal!",
           "sub":"Find the path from START to END."},
  "icon_start": ICON_START, "icon_end": ICON_END,
  "cbn": {
     "reveal":"a soccer ball",
     # 1=white, 2=light gray (rim), 3=black panels, 4=mid-gray background
     "legend":{"W":(1,"White"), "R":(2,"LightGray"), "P":(3,"Black"), "G":(4,"Green")},
     "grid":[
        "GGGGGGGGGGGGGGGG",
        "GGGGGRRRRRRGGGGG",
        "GGGRRWWWWWWRRGGG",
        "GGRWWWWPPWWWWRGG",
        "GRWWWWPPPPWWWWRG",
        "GRWWWPPWWPPWWWRG",
        "GRWPPWWWWWWPPWRG",
        "GRWPWWWPPWWWPWRG",
        "GRWPWWWPPWWWPWRG",
        "GRWPPWWWWWWPPWRG",
        "GRWWWPPWWPPWWWRG",
        "GRWWWWPPPPWWWWRG",
        "GGRWWWWPPWWWWRGG",
        "GGGRRWWWWWWRRGGG",
        "GGGGGRRRRRRGGGGG",
        "GGGGGGGGGGGGGGGG",
     ]},
  "dots": {
     "reveal":"A Trophy", "hint":"It is the prize for the winning team!",
     "closed":True,
     "points":[
        (38,16),(62,16),(62,22),                       # cup rim top
        (78,22),(82,30),(78,40),(70,44),               # right handle (out & back)
        (66,52),(60,64),(58,72),                       # bowl tapers in on right
        (62,72),(62,80),                               # right side of stem top
        (70,82),(70,88),                               # right pedestal step
        (78,88),(78,96),                               # right base
        (22,96),(22,88),                               # left base
        (30,88),(30,82),                               # left pedestal step
        (38,80),(38,72),                               # left side of stem top
        (42,72),(40,64),(34,52),                       # bowl tapers in on left
        (30,44),(22,40),(18,30),(22,22),               # left handle
        (38,22),                                        # back to rim
     ]},
  "design": {
     "title":"Design your own football KIT and team badge!",
     "prompts":[
        "Color the jersey, shorts and socks in your team's colors.",
        "Draw a team badge with a cool symbol and your team's name.",
        "Add your lucky squad number on the back of the shirt!"]},
  "facts":[
     "A football match has two teams of 11 players each on the pitch.",
     "The goalkeeper is the only player allowed to use their hands.",
     "The referee uses a yellow card to warn and a red card to send off.",
     "The World Cup is held every four years and is watched all over the world."],
  "cover_svg": COVER,
  "coloring_svg": COLORING,
  "corner_svg": CORNER,
}

assert len(set(map(len, theme["cbn"]["grid"]))) == 1
