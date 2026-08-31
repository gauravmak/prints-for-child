# -*- coding: utf-8 -*-
"""
Janmashtami activity book — Krishna's birthday festival for a ~7-year-old:
the matki (dahi handi), the bansuri (flute), a peacock feather, cows and laddoos.

Harder set (like football/basketball/nail/barbie): WS_HARD word search, 15x15 maze,
two-step / groups-of / missing-addend math, 5-colour color-by-number, 30-point dot-to-dot.
"""
import math
from engine import star_path, rays, ribbon, WS_HARD

# ---------------------------------------------------------------------------
# local helpers  (outlines only: fill '#fff', stroke '#111' — never a black fill)
# ---------------------------------------------------------------------------
def _matki(x, y, s, sw=2.4, band=True):
    """A clay pot (matki / dahi handi), drawn in a local 100x100 box then scaled
    to size s with its top-left corner at (x, y).  sw is in the caller's units."""
    k = s / 100.0
    L = sw / k                      # stroke width expressed in local units
    out = ["<g transform='translate(%g,%g) scale(%g)' stroke-width='%g'>" % (x, y, k, L)]
    out.append("<path d='M26,20 Q50,12 74,20 L68,30 Q88,44 88,66 Q88,94 50,97 "
               "Q12,94 12,66 Q12,44 32,30 Z' fill='#fff'/>")
    out.append("<ellipse cx='50' cy='20' rx='24' ry='7' fill='#fff'/>")
    if band:
        out.append("<path d='M15,58 Q50,70 85,58' fill='none' stroke-width='%g'/>" % (L * 0.6))
        out.append("<g stroke-width='%g' fill='#fff'>"
                   "<path d='M30,71 l5,6 l-5,6 l-5,-6 Z'/>"
                   "<path d='M50,75 l5,6 l-5,6 l-5,-6 Z'/>"
                   "<path d='M70,71 l5,6 l-5,6 l-5,-6 Z'/></g>" % (L * 0.6))
    out.append("</g>")
    return "".join(out)


def _flute(x, y, L, sw=2.2, h=9):
    """A bansuri (bamboo flute) lying flat: left end at (x, y), length L."""
    out = ["<rect x='%g' y='%g' width='%g' height='%g' rx='%g' fill='#fff' "
           "stroke-width='%g'/>" % (x, y, L, h, h / 2.0, sw)]
    out.append("<path d='M%g,%g v%g M%g,%g v%g' stroke-width='%g'/>"
               % (x + L * 0.10, y, h, x + L * 0.90, y, h, sw * 0.6))
    for i in range(6):
        out.append("<circle cx='%g' cy='%g' r='%g' fill='#fff' stroke-width='%g'/>"
                   % (x + L * (0.24 + i * 0.11), y + h / 2.0, h * 0.17, sw * 0.6))
    return "".join(out)


def _feather(cx, ytip, H, sw=2.2):
    """A peacock feather standing upright: tip at (cx, ytip), total height H."""
    w = H * 0.26
    vane_bot = ytip + H * 0.80
    yeye = ytip + H * 0.38
    d = ("M%g,%g C%g,%g %g,%g %g,%g C%g,%g %g,%g %g,%g Z"
         % (cx, ytip,
            cx - w, ytip + H * 0.16, cx - w, vane_bot - H * 0.12, cx, vane_bot,
            cx + w, vane_bot - H * 0.12, cx + w, ytip + H * 0.16, cx, ytip))
    out = ["<path d='%s' fill='#fff' stroke-width='%g'/>" % (d, sw)]
    out.append("<ellipse cx='%g' cy='%g' rx='%g' ry='%g' fill='#fff' stroke-width='%g'/>"
               % (cx, yeye, w * 0.66, H * 0.17, sw * 0.8))
    out.append("<ellipse cx='%g' cy='%g' rx='%g' ry='%g' fill='#fff' stroke-width='%g'/>"
               % (cx, yeye, w * 0.34, H * 0.09, sw * 0.7))
    # a few soft chevrons INSIDE the lower vane (they must never poke outside it,
    # or the feather starts to look like a fish bone)
    barbs = []
    for t, f in ((0.54, 0.74), (0.62, 0.62), (0.70, 0.44)):
        yy = ytip + H * t
        dx = w * f
        barbs.append("<path d='M%g,%g L%g,%g L%g,%g'/>"
                     % (cx - dx, yy, cx, yy + H * 0.05, cx + dx, yy))
    out.append("<g stroke-width='%g'>%s</g>" % (sw * 0.55, "".join(barbs)))
    out.append("<path d='M%g,%g V%g' stroke-width='%g'/>" % (cx, vane_bot, ytip + H, sw))
    return "".join(out)


def _flower(cx, cy, r, sw=1.6, petals=5):
    """A small 5-petal flower for the garland."""
    out = []
    for i in range(petals):
        a = math.radians(-90 + i * 360.0 / petals)
        out.append("<ellipse cx='%g' cy='%g' rx='%g' ry='%g' fill='#fff' "
                   "transform='rotate(%g %g %g)'/>"
                   % (cx + r * 0.62 * math.cos(a), cy + r * 0.62 * math.sin(a),
                      r * 0.46, r * 0.30,
                      math.degrees(a), cx + r * 0.62 * math.cos(a), cy + r * 0.62 * math.sin(a)))
    out.append("<circle cx='%g' cy='%g' r='%g' fill='#fff'/>" % (cx, cy, r * 0.26))
    return "<g stroke-width='%g'>%s</g>" % (sw, "".join(out))


def _cow(x, y, s, sw=2.2):
    """A friendly little cow facing left, local 100x60 box scaled to width s."""
    k = s / 100.0
    L = sw / k
    return (
      "<g transform='translate(%g,%g) scale(%g)' stroke-width='%g'>"
      # body
      "<path d='M30,20 Q26,8 40,8 H80 Q94,8 94,22 Q94,36 80,36 H40 Q30,34 30,20 Z' fill='#fff'/>"
      # legs
      "<path d='M42,36 V56 M54,36 V56 M74,36 V56 M86,36 V56'/>"
      "<path d='M38,56 h8 M50,56 h8 M70,56 h8 M82,56 h8' stroke-width='%g'/>"
      # tail
      "<path d='M94,16 q10,6 6,22'/><circle cx='101' cy='42' r='4' fill='#fff'/>"
      # head + muzzle
      "<ellipse cx='18' cy='24' rx='15' ry='13' fill='#fff'/>"
      "<ellipse cx='7' cy='30' rx='8' ry='6' fill='#fff'/>"
      "<circle cx='4' cy='29' r='1.6' fill='#111' stroke='none'/>"
      "<circle cx='10' cy='30' r='1.6' fill='#111' stroke='none'/>"
      # ears + horns
      "<ellipse cx='6' cy='13' rx='7' ry='4' fill='#fff' transform='rotate(-28 6 13)'/>"
      "<ellipse cx='30' cy='13' rx='7' ry='4' fill='#fff' transform='rotate(28 30 13)'/>"
      "<path d='M12,12 q0,-9 8,-11 M26,12 q2,-9 10,-9' stroke-width='%g'/>"
      # eye + smile
      "<circle cx='16' cy='21' r='2' fill='#111' stroke='none'/>"
      "<path d='M8,33 q5,3 9,0' stroke-width='%g'/>"
      # bell
      "<path d='M32,26 q6,4 12,0' stroke-width='%g'/>"
      "<path d='M35,30 h6 l2,7 h-10 Z' fill='#fff' stroke-width='%g'/>"
      # spots (outline only)
      "<circle cx='56' cy='18' r='6' fill='#fff' stroke-width='%g'/>"
      "<circle cx='74' cy='26' r='5' fill='#fff' stroke-width='%g'/>"
      "</g>" % (x, y, k, L, L * 0.8, L * 0.8, L * 0.7, L * 0.7, L * 0.7, L * 0.7, L * 0.7)
    )


# ---------------------------------------------------------------------------
# COLORING PAGE  (viewBox 0 0 200 200)
# A decorated matki hanging from a flower-garland rope, little Krishna below
# playing the flute, and a cow.
# ---------------------------------------------------------------------------
COLORING = """
<g fill='none' stroke='#111' stroke-width='2.4' stroke-linejoin='round' stroke-linecap='round'>
  <!-- garland rope across the top -->
  <path d='M8,20 Q100,34 192,20' stroke-width='2.6'/>
  <g stroke-width='1.6'>
    <path d='M28,25 v9 M52,29 v9 M148,29 v9 M172,25 v9'/>
  </g>
  %s %s %s %s
  <!-- hanging string + the matki -->
  <path d='M100,31 V44' stroke-width='2'/>
  <path d='M92,44 h16' stroke-width='2'/>
  %s
  <!-- sparkles -->
  <g stroke-width='1.6'>
    <path d='%s' fill='#fff'/>
    <path d='%s' fill='#fff'/>
  </g>

  <!-- LITTLE KRISHNA, left, playing the flute -->
  <!-- peacock feather rising out of the crown -->
  %s
  <path d='M36,115 Q50,104 64,115 L62,119 Q50,110 38,119 Z' fill='#fff'/>
  <!-- head -->
  <circle cx='50' cy='125' r='13' fill='#fff'/>
  <path d='M38,121 q4,-6 12,-6 q8,0 12,6 q-6,-3 -12,-3 q-6,0 -12,3 Z' fill='#fff'/>
  <path d='M37,127 q-4,4 -1,8 M63,127 q4,4 1,8' stroke-width='1.6'/>
  <!-- face -->
  <circle cx='45' cy='124' r='1.8' fill='#111'/>
  <circle cx='55' cy='124' r='1.8' fill='#111'/>
  <path d='M46,130 q4,3 8,0' stroke-width='1.6'/>
  <!-- neck -->
  <path d='M45,137 v4 M55,137 v4'/>
  <!-- torso + necklace -->
  <path d='M39,143 Q50,137 61,143 L64,164 Q50,170 36,164 Z' fill='#fff'/>
  <path d='M42,144 q8,7 16,0' stroke-width='1.4'/>
  <!-- arms up to the flute -->
  <path d='M40,146 Q31,146 26,142 L29,137 Q34,141 44,142 Z' fill='#fff'/>
  <circle cx='25' cy='139' r='5' fill='#fff'/>
  <path d='M60,146 Q69,144 74,138 L70,134 Q65,139 56,142 Z' fill='#fff'/>
  <circle cx='75' cy='135' r='5' fill='#fff'/>
  <!-- the bansuri at his lips -->
  <g transform='rotate(-8 50 137)'>%s</g>
  <!-- dhoti + feet -->
  <path d='M36,163 Q50,169 64,163 L70,182 Q50,188 30,182 Z' fill='#fff'/>
  <path d='M44,165 v16 M56,165 v16' stroke-width='1.3'/>
  <ellipse cx='40' cy='186' rx='8' ry='4' fill='#fff'/>
  <ellipse cx='60' cy='186' rx='8' ry='4' fill='#fff'/>

  <!-- COW on the right -->
  %s

  <!-- ground -->
  <path d='M8,190 H192' stroke-width='2.6'/>
  <g stroke-width='1.4'><path d='M20,190 l6,-6 M180,190 l-6,-6'/></g>
</g>
""" % (
    _flower(28, 36, 7),
    _flower(52, 40, 7),
    _flower(148, 40, 7),
    _flower(172, 36, 7),
    _matki(66, 44, 68, sw=2.6),
    star_path(24, 70, 6, 2.4, n=4),
    star_path(176, 74, 6, 2.4, n=4),
    _feather(50, 64, 46, sw=2.0),
    _flute(22, 133, 56, sw=2.0, h=8),
    _cow(118, 128, 74, sw=2.2),
)

# ---------------------------------------------------------------------------
# COVER EMBLEM  (viewBox 0 0 200 200)
# Round badge: peacock feather + matki + a flute, ray burst, ribbon "KRISHNA!"
# ---------------------------------------------------------------------------
COVER = """
<g fill='none' stroke='#111' stroke-width='2.6' stroke-linejoin='round' stroke-linecap='round'>
  <circle cx='100' cy='100' r='86'/>
  <circle cx='100' cy='100' r='77'/>
  <g stroke-width='1.6'>%s</g>
  <!-- peacock feather standing behind the pot -->
  %s
  <!-- flute across, behind the pot -->
  <g transform='rotate(-16 100 124)'>%s</g>
  <!-- the matki -->
  %s
  <!-- little stars -->
  <g stroke-width='2'>
    <path d='%s' fill='#fff'/>
    <path d='%s' fill='#fff'/>
  </g>
  %s
</g>
""" % (
    rays(100, 100, 58, 72, 24, 1.6),
    _feather(100, 26, 62, sw=2.2),
    _flute(46, 118, 108, sw=2.2, h=11),
    _matki(66, 82, 68, sw=2.6),
    star_path(38, 96, 9, 3.6, n=5),
    star_path(162, 96, 9, 3.6, n=5),
    ribbon(100, 162, 124, "KRISHNA!"),
)

# ---------------------------------------------------------------------------
# CORNER ICON: a tiny peacock feather
# ---------------------------------------------------------------------------
CORNER = ("<svg viewBox='0 0 100 100' width='100%%' height='100%%'>"
          "<g fill='none' stroke='#111' stroke-linejoin='round' stroke-linecap='round'>"
          + _feather(50, 6, 88, sw=5) + "</g></svg>")

# ---------------------------------------------------------------------------
# MAZE ICONS  (0..100 box): start = peacock feather, end = matki
# ---------------------------------------------------------------------------
ICON_START = ("<g fill='none' stroke='#111' stroke-width='4' stroke-linejoin='round' "
              "stroke-linecap='round'>" + _feather(50, 4, 92, sw=4.5) + "</g>")
ICON_END = ("<g fill='none' stroke='#111' stroke-width='4' stroke-linejoin='round' "
            "stroke-linecap='round'>" + _matki(6, 4, 88, sw=4) + "</g>")

# ---------------------------------------------------------------------------
# THEME DICT
# ---------------------------------------------------------------------------
theme = {
  "key": "janmashtami",
  "title": "JANMASHTAMI",
  "subtitle": "Krishna's Birthday Festival",
  "seed": 501,
  "ws_dirs": WS_HARD,
  "words": ["KRISHNA", "MATKI", "FLUTE", "BUTTER", "PEACOCK",
            "GARLAND", "LADDOO", "SWING", "TEMPLE", "FESTIVAL"],
  "math": [
     # 1. groups-of / repeated addition -> 4 x 3 = 12
     ("4 friends stand in the pyramid. Each one eats 3 laddoos. How many laddoos in all?", "12"),
     # 2. missing addend
     ("7 pots hang on the rope. Fill the blank: 7 + ___ = 16 pots.", "9"),
     # 3. two-step (add then subtract)
     ("A tray has 14 laddoos. Amma adds 8 more, then 5 are eaten. How many laddoos now?", "17"),
     # 4. subtraction within ~30
     ("26 children come to the temple. 9 of them go home early. How many are left?", "17"),
     # 5. addition with bigger numbers
     ("Riya makes 13 flower garlands and Sam makes 9. How many garlands together?", "22"),
     # 6. equal groups
     ("Each of the 5 cows gives 2 pots of milk. How many pots of milk is that?", "10"),
  ],
  "count": {"q": "How many butter pots can you count?", "n": 9,
            "icon": "<g fill='none' stroke='#111' stroke-width='3' stroke-linejoin='round' "
                    "stroke-linecap='round'>" + _matki(6, 6, 88, sw=3) + "</g>"},
  "maze": {"cols": 15, "rows": 15,
           "instr": "Help Krishna tiptoe to the butter pot!",
           "sub": "Find the path from START to END."},
  "icon_start": ICON_START, "icon_end": ICON_END,
  "cbn": {
     "reveal": "a peacock feather",
     "legend": {"S": (1, "Sky Blue"), "G": (2, "Green"), "Y": (3, "Yellow"),
                "B": (4, "Blue"), "N": (5, "Brown")},
     "grid": [
        "SSSSSGGGSSSSS",
        "SSSSGGGGGSSSS",
        "SSSGGGGGGGSSS",
        "SSGGGGGGGGGSS",
        "SGGGGYYYGGGGS",
        "SGGGYYYYYGGGS",
        "SGGYBBBBBYGGS",
        "SGGYBBBBBYGGS",
        "SGGYYBBBYYGGS",
        "SGGGYYYYYGGGS",
        "SSGGGYYYGGGSS",
        "SSGGGGGGGGGSS",
        "SSSGGGGGGGSSS",
        "SSSSGGGGGSSSS",
        "SSSSSGNGSSSSS",
        "SSSSSSNSSSSSS",
        "SSSSSSNSSSSSS",
        "SSSSSSNSSSSSS",
     ]},
  "dots": {
     "reveal": "A Matki (butter pot)", "hint": "Teams build a pyramid to reach it!",
     "closed": True,
     "points": [
        (16, 10), (28, 6), (42, 4), (58, 4), (72, 6), (84, 10),   # wide flared rim
        (80, 17), (64, 19), (63, 29),                             # under the rim -> neck, right
        (74, 35), (82, 44), (87, 55), (88, 66),                   # belly, right
        (83, 77), (75, 86), (64, 93), (50, 96),                   # bottom, right
        (36, 93), (25, 86), (17, 77), (12, 66),                   # bottom, left
        (13, 55), (18, 44), (26, 35),                             # belly, left
        (37, 29), (36, 19), (20, 17),                             # neck -> under the rim, left
     ]},
  "design": {
     "title": "Decorate your own matki for the festival!",
     "prompts": [
        "Draw patterns on the pot — dots, flowers, zigzags, stripes.",
        "Add a garland of flowers and leaves around its neck.",
        "Draw what is peeping out of the top: butter, curd or laddoos!"]},
  "facts": [
     "Janmashtami is the birthday of Lord Krishna. It is also called Gokulashtami.",
     "Krishna loved butter so much that people call him Makhan Chor — the butter thief!",
     "In Dahi Handi, teams stand on each other's shoulders to break a pot hung up high.",
     "Krishna's flute is called a bansuri, and he wears a peacock feather in his crown."],
  "cover_svg": COVER,
  "coloring_svg": COLORING,
  "corner_svg": CORNER,
}

assert len(set(map(len, theme["cbn"]["grid"]))) == 1
