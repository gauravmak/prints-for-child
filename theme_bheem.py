# -*- coding: utf-8 -*-
"""
"Chhota Bheem" book — like the Barbie one, this is a GENERIC little-village-hero
theme (strong kid, laddoos, huts, mangoes, jungle), not a drawing of the
trademarked cartoon character.  File name keeps the requested title.

Harder set: WS_HARD word search, 15x15 maze, two-step / groups-of / missing-addend
math, 4-colour color-by-number, 30-point dot-to-dot.
"""
import math
from engine import star_path, rays, ribbon, WS_HARD

# ---------------------------------------------------------------------------
# local helpers  (outlines only: fill '#fff', stroke '#111')
# ---------------------------------------------------------------------------
# The flexed-arm outline lives here as points so the cover art and the
# dot-to-dot puzzle are literally the same shape.
ARM_PTS = [
    (54, 16), (60, 7), (70, 5), (81, 8), (88, 17), (89, 28),     # the fist
    (84, 33), (86, 45), (88, 57),                                # wrist -> forearm, outer edge
    (88, 68), (84, 79), (76, 87),                                # elbow
    (64, 91), (50, 92), (36, 92), (24, 91), (14, 88),            # under the upper arm
    (7, 82), (4, 72), (5, 62), (10, 52),                         # shoulder
    (18, 45), (28, 40), (38, 39), (47, 43), (51, 50),            # the bicep bulge
    (56, 64),                                                    # crook of the elbow
    (62, 50), (59, 39), (56, 30), (58, 24),                      # forearm, inner edge
]


def _arm(x, y, s, sw=2.4):
    """The flexed 'strong arm', drawn in a local 100x100 box and scaled to s."""
    k = s / 100.0
    L = sw / k
    d = ("M%g,%g " % ARM_PTS[0]) + " ".join("L%g,%g" % p for p in ARM_PTS[1:]) + " Z"
    return ("<g transform='translate(%g,%g) scale(%g)' stroke-width='%g'>"
            "<path d='%s' fill='#fff'/>"
            "<path d='M22,58 q10,-8 20,-3' fill='none' stroke-width='%g'/>"
            "<path d='M62,26 q8,2 12,8' fill='none' stroke-width='%g'/>"
            "</g>" % (x, y, k, L, d, L * 0.6, L * 0.6))


def _laddoo(cx, cy, r, sw=2.2):
    """A round Indian sweet: a circle with a bumpy, grainy texture."""
    out = ["<circle cx='%g' cy='%g' r='%g' fill='#fff' stroke-width='%g'/>" % (cx, cy, r, sw)]
    # a grainy, nutty texture — small offset specks, NOT an even ring of dots
    # (an even ring starts to look like flower petals when it is printed small)
    for a_deg, rf in ((20, 0.30), (95, 0.52), (165, 0.34), (240, 0.55), (310, 0.40)):
        a = math.radians(a_deg)
        out.append("<circle cx='%g' cy='%g' r='%g' fill='#fff' stroke-width='%g'/>"
                   % (cx + r * rf * math.cos(a), cy + r * rf * math.sin(a),
                      r * 0.15, sw * 0.6))
    return "".join(out)


def _plate(cx, cy, w, sw=2.2, n=3):
    """A plate seen from the front with n laddoos sitting on it."""
    out = ["<ellipse cx='%g' cy='%g' rx='%g' ry='%g' fill='#fff' stroke-width='%g'/>"
           % (cx, cy, w / 2.0, w * 0.11, sw)]
    r = w * 0.15
    for i in range(n):
        out.append(_laddoo(cx + (i - (n - 1) / 2.0) * (r * 2.1), cy - r * 0.9, r, sw * 0.9))
    return "".join(out)


def _hut(x, y, s, sw=2.4):
    """A village hut with a thatched roof, in a local 100x100 box scaled to s."""
    k = s / 100.0
    L = sw / k
    return (
      "<g transform='translate(%g,%g) scale(%g)' stroke-width='%g'>"
      "<path d='M2,44 L50,4 L98,44 Z' fill='#fff'/>"
      "<g stroke-width='%g'><path d='M18,32 L30,44 M34,20 L46,44 M50,12 L60,44 M66,24 L76,44'/></g>"
      "<path d='M12,44 H88 V96 H12 Z' fill='#fff'/>"
      "<path d='M38,62 h24 v34 h-24 Z' fill='#fff'/>"
      "<path d='M38,62 q12,-12 24,0' fill='#fff'/>"
      "<circle cx='58' cy='80' r='2' fill='#111' stroke='none'/>"
      "<path d='M18,56 h14 v12 h-14 Z' fill='#fff' stroke-width='%g'/>"
      "<path d='M25,56 v12 M18,62 h14' stroke-width='%g'/>"
      "</g>" % (x, y, k, L, L * 0.7, L * 0.8, L * 0.6)
    )


def _tree(cx, ybase, s, sw=2.4):
    """A mango tree: a trunk plus three canopy blobs with a few hanging fruits."""
    h = s
    out = ["<path d='M%g,%g Q%g,%g %g,%g L%g,%g Q%g,%g %g,%g Z' fill='#fff'/>"
           % (cx - h * 0.09, ybase, cx - h * 0.07, ybase - h * 0.30, cx - h * 0.08, ybase - h * 0.46,
              cx + h * 0.08, ybase - h * 0.46, cx + h * 0.07, ybase - h * 0.30, cx + h * 0.09, ybase)]
    out.append("<circle cx='%g' cy='%g' r='%g' fill='#fff'/>"
               % (cx, ybase - h * 0.70, h * 0.30))
    out.append("<circle cx='%g' cy='%g' r='%g' fill='#fff'/>"
               % (cx - h * 0.26, ybase - h * 0.52, h * 0.21))
    out.append("<circle cx='%g' cy='%g' r='%g' fill='#fff'/>"
               % (cx + h * 0.26, ybase - h * 0.52, h * 0.21))
    for dx, dy in ((-0.20, -0.50), (0.06, -0.44), (0.24, -0.36)):
        out.append("<ellipse cx='%g' cy='%g' rx='%g' ry='%g' fill='#fff' stroke-width='%g'/>"
                   % (cx + h * dx, ybase + h * dy, h * 0.055, h * 0.075, sw * 0.8))
    return "".join(out)


# ---------------------------------------------------------------------------
# COLORING PAGE  (viewBox 0 0 200 200)
# The little hero flexing his arm and holding a plate of laddoos, in front of a
# village hut, with a mango tree and the sun.
# ---------------------------------------------------------------------------
COLORING = """
<g fill='none' stroke='#111' stroke-width='2.4' stroke-linejoin='round' stroke-linecap='round'>
  <!-- sun -->
  <g stroke-width='1.8'>%s</g>
  <circle cx='26' cy='26' r='11' fill='#fff'/>
  <!-- two little birds -->
  <g stroke-width='1.8'>
    <path d='M142,50 q6,-6 12,0 q6,-6 12,0'/>
    <path d='M164,34 q5,-5 10,0 q5,-5 10,0'/>
  </g>
  <!-- mango tree, right (drawn first: the hero stands in front) -->
  %s
  <!-- village hut, left -->
  %s

  <!-- THE LITTLE HERO -->
  <!-- hair -->
  <path d='M80,84 q1,-17 16,-17 q15,0 16,17 q-6,-8 -16,-7 q-10,-1 -16,7 Z' fill='#fff'/>
  <!-- head -->
  <circle cx='96' cy='86' r='16' fill='#fff'/>
  <!-- face -->
  <circle cx='90' cy='85' r='2.1' fill='#111'/>
  <circle cx='102' cy='85' r='2.1' fill='#111'/>
  <path d='M89,93 q7,6 14,0' stroke-width='1.7'/>
  <!-- neck -->
  <path d='M90,100 v6 M102,100 v6'/>
  <!-- vest / torso -->
  <path d='M80,107 Q96,100 112,107 L116,142 Q96,150 76,142 Z' fill='#fff'/>
  <path d='M89,103 L96,113 L103,103' stroke-width='1.5'/>
  <!-- LEFT arm, flexed up in a strong-man pose (the same shape as the dot-to-dot) -->
  <g transform='translate(82,80) scale(-1,1)'>%s</g>
  <!-- RIGHT arm, holding out a plate of laddoos -->
  <path d='M112,110 Q124,113 130,124 L124,129 Q119,120 109,118 Z' fill='#fff'/>
  <circle cx='128' cy='131' r='6' fill='#fff'/>
  %s
  <!-- shorts -->
  <path d='M78,141 Q96,149 114,141 L117,161 Q96,168 75,161 Z' fill='#fff'/>
  <path d='M96,152 v9' stroke-width='1.4'/>
  <!-- legs + feet -->
  <path d='M82,160 L80,178 L92,178 L93,160 Z' fill='#fff'/>
  <path d='M99,160 L100,178 L112,178 L110,160 Z' fill='#fff'/>
  <ellipse cx='84' cy='180' rx='9' ry='4.5' fill='#fff'/>
  <ellipse cx='106' cy='180' rx='9' ry='4.5' fill='#fff'/>

  <!-- ground -->
  <path d='M6,184 H194' stroke-width='2.6'/>
  <g stroke-width='1.4'><path d='M24,184 l6,-6 M186,184 l-6,-6'/></g>
</g>
""" % (
    rays(26, 26, 14, 21, 12),
    _tree(172, 183, 50, sw=2.4),
    _hut(4, 120, 66, sw=2.4),
    _arm(0, 0, 50, sw=2.4),
    _plate(134, 124, 32, sw=2.0, n=3),
)

# ---------------------------------------------------------------------------
# COVER EMBLEM  (viewBox 0 0 200 200)
# Round badge: the strong arm in the middle, laddoos either side, ribbon.
# ---------------------------------------------------------------------------
COVER = """
<g fill='none' stroke='#111' stroke-width='2.6' stroke-linejoin='round' stroke-linecap='round'>
  <circle cx='100' cy='100' r='86'/>
  <circle cx='100' cy='100' r='77'/>
  <g stroke-width='1.6'>%s</g>
  <!-- star at the top -->
  <path d='%s' fill='#fff' stroke-width='2.4'/>
  <!-- the strong arm -->
  %s
  <!-- a laddoo on each side -->
  %s
  %s
  %s
</g>
""" % (
    rays(100, 100, 58, 72, 24, 1.6),
    star_path(100, 52, 15, 6.5),
    _arm(62, 72, 76, sw=2.6),
    _laddoo(44, 118, 13),
    _laddoo(156, 118, 13),
    ribbon(100, 162, 120, "BE STRONG!"),
)

# ---------------------------------------------------------------------------
# CORNER ICON: a tiny laddoo
# ---------------------------------------------------------------------------
CORNER = ("<svg viewBox='0 0 100 100' width='100%%' height='100%%'>"
          "<g fill='none' stroke='#111' stroke-linejoin='round' stroke-linecap='round'>"
          + _laddoo(50, 50, 44, sw=6) + "</g></svg>")

# ---------------------------------------------------------------------------
# MAZE ICONS  (0..100 box): start = the hero's arm, end = a plate of laddoos
# ---------------------------------------------------------------------------
ICON_START = ("<g fill='none' stroke='#111' stroke-linejoin='round' stroke-linecap='round'>"
              + _arm(4, 4, 92, sw=5) + "</g>")
ICON_END = ("<g fill='none' stroke='#111' stroke-linejoin='round' stroke-linecap='round'>"
            + _plate(50, 74, 92, sw=5, n=3) + "</g>")

# ---------------------------------------------------------------------------
# THEME DICT
# ---------------------------------------------------------------------------
theme = {
  "key": "bheem",
  "title": "LITTLE HERO",
  "subtitle": "Brave Village Adventures",
  "seed": 502,
  "ws_dirs": WS_HARD,
  "words": ["HERO", "BRAVE", "LADDOO", "VILLAGE", "FRIENDS",
            "STRONG", "RESCUE", "JUNGLE", "MANGO", "DRUM"],
  "math": [
     # 1. groups-of / repeated addition -> 4 x 3 = 12
     ("Veer eats 4 laddoos every day. How many laddoos does he eat in 3 days?", "12"),
     # 2. missing addend
     ("The plate had 9 laddoos. Fill the blank: 9 + ___ = 18 laddoos.", "9"),
     # 3. two-step (add then subtract)
     ("A basket has 16 mangoes. Veer picks 7 more, then gives 5 away. How many now?", "18"),
     # 4. subtraction within ~30
     ("28 villagers watch the match. 9 of them go home for dinner. How many are left?", "19"),
     # 5. addition with bigger numbers
     ("Veer runs 12 laps and his friend runs 9 laps. How many laps together?", "21"),
     # 6. equal groups
     ("4 friends each carry 5 mangoes home. How many mangoes in all?", "20"),
  ],
  "count": {"q": "How many laddoos can you count?", "n": 8,
            "icon": "<g fill='none' stroke='#111' stroke-linejoin='round' "
                    "stroke-linecap='round'>" + _laddoo(50, 50, 40, sw=4) + "</g>"},
  "maze": {"cols": 15, "rows": 15,
           "instr": "Run through the village to the plate of laddoos!",
           "sub": "Find the path from START to END."},
  "icon_start": ICON_START, "icon_end": ICON_END,
  "cbn": {
     "reveal": "a laddoo on a plate",
     "legend": {"S": (1, "Sky Blue"), "Y": (2, "Yellow"), "B": (3, "Blue"), "N": (4, "Brown")},
     "grid": [
        "SSSSSSSSSSSSSSSS",
        "SSSSSSYYYYSSSSSS",
        "SSSSYYYYYYYYSSSS",
        "SSSYYYYNYYYYYSSS",
        "SSYYYYYYYYYYYYSS",
        "SSYYNYYYYYYNYYSS",
        "SSYYYYYYYYYYYYSS",
        "SSYYYYYNYYYYYYSS",
        "SSYYYYYYYYYYYYSS",
        "SSSYYYYYYYYYYSSS",
        "SSSSYYYYYYYYSSSS",
        "SBBBBBBBBBBBBBBS",
        "SSBBBBBBBBBBBBSS",
        "SSSSBBBBBBBBSSSS",
     ]},
  "dots": {
     "reveal": "A Strong Arm", "hint": "Eat well, play a lot — and you get one too!",
     "closed": True,
     "points": ARM_PTS,
  },
  "design": {
     "title": "Invent your own hero and their village!",
     "prompts": [
        "Draw your hero — give them a cape, a badge and a super snack.",
        "What is your hero's special power? Draw it in action.",
        "Draw the village they protect: huts, trees, a well, a friendly dog."]},
  "facts": [
     "Laddoos are round Indian sweets made from flour, ghee and sugar.",
     "Your muscles get stronger every time you use them — run, climb, skip and swim!",
     "A real hero is brave AND kind. Helping a friend takes courage too.",
     "A mango tree can live for more than 100 years and still give fruit."],
  "cover_svg": COVER,
  "coloring_svg": COLORING,
  "corner_svg": CORNER,
}

assert len(set(map(len, theme["cbn"]["grid"]))) == 1
