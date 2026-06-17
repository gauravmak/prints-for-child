# -*- coding: utf-8 -*-
from engine import star_path, rays, ribbon, WS_HARD


# ---- reusable helpers -------------------------------------------------------
def _rays(cx, cy, r0, r1, n=12):
    import math
    out = []
    for i in range(n):
        a = math.radians(i * 360.0 / n)
        out.append("<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f'/>"
                   % (cx + r0 * math.cos(a), cy + r0 * math.sin(a),
                      cx + r1 * math.cos(a), cy + r1 * math.sin(a)))
    return "".join(out)


def _heart(cx, cy, s, sw=1.6):
    """A small heart centred horizontally at cx, top at ~cy. s = scale."""
    return ("<path d='M%g,%g C%g,%g %g,%g %g,%g C%g,%g %g,%g %g,%g Z' "
            "fill='#fff' stroke-width='%g'/>"
            % (cx, cy + 2.2 * s,
               cx - 1.2 * s, cy + 1.0 * s, cx - 2.6 * s, cy - 0.6 * s, cx, cy + 0.4 * s,
               cx + 2.6 * s, cy - 0.6 * s, cx + 1.2 * s, cy + 1.0 * s, cx, cy + 2.2 * s,
               sw))


def _flower(cx, cy, r, sw=1.4):
    """A simple 5-petal flower centred at (cx,cy)."""
    import math
    petals = []
    for i in range(5):
        a = math.radians(-90 + i * 72)
        px = cx + r * math.cos(a)
        py = cy + r * math.sin(a)
        petals.append("<circle cx='%.1f' cy='%.1f' r='%.1f' fill='#fff' stroke-width='%g'/>"
                      % (px, py, r * 0.62, sw))
    return ("<g>" + "".join(petals)
            + "<circle cx='%g' cy='%g' r='%g' fill='#fff' stroke-width='%g'/></g>"
            % (cx, cy, r * 0.5, sw))


def _bottle(scale_g):
    """A nail-polish bottle (cap + neck + body + brush hint), drawn in a 0..100
    style box. `scale_g` wraps the inner fragment so it can be reused at sizes."""
    return scale_g


# ---- big coloring page: a hand with 5 decorated nails, viewBox 0 0 200 200 --
COLORING = """
<g fill='none' stroke='#111' stroke-width='2.4' stroke-linejoin='round' stroke-linecap='round'>
  <!-- sparkle stars in the corners -->
  <path d='%s' fill='#fff' stroke-width='1.8'/>
  <path d='%s' fill='#fff' stroke-width='1.8'/>
  <path d='%s' fill='#fff' stroke-width='1.6'/>

  <!-- ===================== THE HAND (palm + 5 fingers) ===================== -->
  <!-- palm + wrist -->
  <path d='M58,196
           C50,176 50,150 54,128
           C56,116 64,108 76,106
           L120,106
           C132,108 140,116 142,128
           C146,150 146,176 138,196 Z' fill='#fff'/>
  <!-- thumb (out to the left, pointing up) -->
  <path d='M60,148
           C46,148 34,140 28,126
           C25,118 30,110 38,113
           C48,117 56,128 64,140 Z' fill='#fff'/>

  <!-- four fingers, spread -->
  <!-- index -->
  <path d='M66,108 C62,84 62,66 66,52 C68,44 78,44 80,52 C84,66 84,86 82,108 Z' fill='#fff'/>
  <!-- middle -->
  <path d='M86,108 C84,80 84,56 88,40 C90,32 100,32 102,40 C106,56 106,82 104,108 Z' fill='#fff'/>
  <!-- ring -->
  <path d='M108,108 C106,82 108,58 112,44 C114,36 124,36 126,44 C130,60 128,84 126,108 Z' fill='#fff'/>
  <!-- pinky -->
  <path d='M130,108 C130,90 132,72 136,60 C138,52 148,52 150,60 C153,72 152,90 150,108 Z' fill='#fff'/>

  <!-- ===================== THE 5 NAILS (one pattern each) ===================== -->
  <!-- thumb nail: a DOT -->
  <ellipse cx='34' cy='120' rx='7' ry='9' fill='#fff' transform='rotate(-48 34 120)'/>
  <circle cx='34' cy='120' r='2.8' fill='#fff' stroke-width='1.6'/>

  <!-- index nail: a HEART -->
  <ellipse cx='73' cy='56' rx='7' ry='9' fill='#fff'/>
  %s

  <!-- middle nail: a STAR -->
  <ellipse cx='95' cy='44' rx='7' ry='9' fill='#fff'/>
  <path d='%s' fill='#fff' stroke-width='1.4'/>

  <!-- ring nail: STRIPES -->
  <ellipse cx='119' cy='48' rx='7' ry='9' fill='#fff'/>
  <g stroke-width='1.4'><path d='M114,46 h10 M114,50 h10 M115,42 h8 M115,54 h8'/></g>

  <!-- pinky nail: a FLOWER -->
  <ellipse cx='143' cy='64' rx='6' ry='8' fill='#fff'/>
  <g transform='translate(143,64) scale(0.42) translate(-143,-64)'>%s</g>

  <!-- ===================== NAIL-POLISH BOTTLE (bottom-left) ===================== -->
  <g stroke-width='2.2'>
    <!-- brush stick coming out of the cap -->
    <rect x='22' y='150' width='4' height='14' rx='1.5' fill='#fff'/>
    <path d='M20,168 q4,8 8,0 q-2,-6 -4,-6 q-2,0 -4,6 Z' fill='#fff'/>
    <!-- cap -->
    <rect x='14' y='158' width='20' height='16' rx='3' fill='#fff'/>
    <!-- neck -->
    <rect x='17' y='174' width='14' height='5' fill='#fff'/>
    <!-- body -->
    <rect x='12' y='179' width='24' height='22' rx='5' fill='#fff'/>
    <!-- a little heart label on the bottle -->
    %s
  </g>

  <!-- ===================== LOOSE BRUSH (bottom-right) ===================== -->
  <g stroke-width='2.2'>
    <rect x='168' y='150' width='6' height='34' rx='3' fill='#fff'/>
    <path d='M168,184 q3,12 6,0 Z' fill='#fff'/>
  </g>
</g>
""" % (
    star_path(28, 30, 8, 3.5),
    star_path(176, 30, 9, 4),
    star_path(160, 110, 6, 2.6),
    _heart(73, 53, 2.0, 1.4),
    star_path(95, 44, 5.5, 2.4),
    _flower(143, 64, 7, 1.4),
    _heart(24, 187, 2.2, 1.4),
)


# ---- cover emblem: polish-bottle badge with sparkles, star, rays, ribbon ----
COVER = """
<g fill='none' stroke='#111' stroke-width='2.6' stroke-linejoin='round' stroke-linecap='round'>
  <circle cx='100' cy='100' r='86'/>
  <circle cx='100' cy='100' r='77'/>
  <g stroke-width='1.6'>%s</g>
  <!-- star at top -->
  <path d='%s' fill='#fff' stroke-width='2.4'/>

  <!-- nail-polish bottle in the centre -->
  <g stroke-width='2.4'>
    <!-- brush stick + tip rising out of the cap -->
    <rect x='96' y='52' width='8' height='18' rx='3' fill='#fff'/>
    <path d='M93,86 q7,14 14,0 q-3,-12 -7,-12 q-4,0 -7,12 Z' fill='#fff'/>
    <!-- cap -->
    <rect x='84' y='66' width='32' height='26' rx='5' fill='#fff'/>
    <!-- neck -->
    <rect x='90' y='92' width='20' height='8' fill='#fff'/>
    <!-- body -->
    <rect x='78' y='100' width='44' height='40' rx='9' fill='#fff'/>
    <!-- heart label -->
    %s
  </g>

  <!-- a couple of sparkles flanking the bottle -->
  <path d='%s' fill='#fff' stroke-width='1.8'/>
  <path d='%s' fill='#fff' stroke-width='1.8'/>

  <!-- ribbon label -->
  %s
</g>
""" % (
    rays(100, 100, 58, 72, 24, 1.6),
    star_path(100, 36, 13, 5.6),
    _heart(100, 112, 3.2, 2.0),
    star_path(60, 112, 7, 3),
    star_path(140, 112, 7, 3),
    ribbon(100, 158, 100, "NAIL ART"),
)


CORNER = ("<svg viewBox='-12 -12 24 24' width='100%%' height='100%%'>"
          "<g fill='#fff' stroke='#111' stroke-width='1.5' stroke-linejoin='round' "
          "stroke-linecap='round'>"
          "<rect x='-6' y='-8' width='12' height='9' rx='2'/>"
          "<rect x='-4' y='1' width='8' height='3'/>"
          "<rect x='-7' y='4' width='14' height='10' rx='3'/>"
          "</g></svg>")


# ---- maze icons (0..100 box): brush start, polish-bottle end ---------------
ICON_START = """<g fill='#fff' stroke='#111' stroke-width='4' stroke-linejoin='round' stroke-linecap='round'>
  <rect x='42' y='18' width='16' height='44' rx='7'/>
  <path d='M42,62 q8,28 16,0 Z'/></g>"""

ICON_END = """<g fill='#fff' stroke='#111' stroke-width='4' stroke-linejoin='round' stroke-linecap='round'>
  <rect x='40' y='12' width='20' height='20' rx='5'/>
  <rect x='44' y='32' width='12' height='6'/>
  <rect x='34' y='38' width='32' height='40' rx='8'/></g>"""


theme = {
  "key": "nail",
  "title": "NAIL ART",
  "subtitle": "Activity Book",
  "seed": 403,
  "ws_dirs": WS_HARD,
  "words": ["NAIL", "POLISH", "SPARKLE", "BRUSH", "COLOR",
            "GLITTER", "MANICURE", "STICKER", "SHINE", "DESIGN"],
  "math": [
     # two-step
     ("There are 6 polish bottles on the shelf and 8 in the box. You use 5. "
      "How many bottles are left?", "9"),
     # groups-of / repeated addition
     ("You paint 2 hands. Each hand has 5 nails. How many nails do you paint?", "10"),
     # missing addend
     ("You have painted 6 nails. How many more to paint all 14?  (6 + ___ = 14)", "8"),
     ("A bottle of glitter has 18 stars. 7 fall out. How many stars are left?", "11"),
     ("Mia adds 13 stickers, then 9 more stickers. How many stickers in all?", "22"),
     ("Each nail gets 3 dots. You decorate 4 nails. How many dots in all?", "12"),
  ],
  "count": {"q": "How many nail-polish bottles can you count?", "n": 9,
            "icon": "<g fill='none' stroke='#111' stroke-width='5' stroke-linejoin='round' stroke-linecap='round'>"
                    "<rect x='40' y='14' width='20' height='20' rx='5'/>"
                    "<rect x='44' y='34' width='12' height='6'/>"
                    "<rect x='34' y='40' width='32' height='42' rx='8'/></g>"},
  "maze": {"cols": 15, "rows": 15,
           "instr": "Help the brush reach the nail polish!",
           "sub": "Find the path from START to END."},
  "icon_start": ICON_START, "icon_end": ICON_END,
  "cbn": {
     "reveal": "a nail-polish bottle",
     "legend": {"Y": (1, "Yellow"), "C": (2, "Pink"), "B": (3, "Purple"),
                "N": (4, "Teal"), "S": (5, "Gray")},
     # 15 cols x 14 rows. Y=background, C=cap, B=body, N=brush stick, S=neck.
     "grid": [
        "YYYYYYYYYYYYYYY",
        "YYYYYYNNNYYYYYY",
        "YYYYYYNNNYYYYYY",
        "YYYYYYNNNYYYYYY",
        "YYYYYCCCCCYYYYY",
        "YYYYYCCCCCYYYYY",
        "YYYYYCCCCCYYYYY",
        "YYYYYYSSSYYYYYY",
        "YYYYBBBBBBBYYYY",
        "YYYBBBBBBBBBYYY",
        "YYYBBBBBBBBBYYY",
        "YYYBBBBBBBBBYYY",
        "YYYYBBBBBBBYYYY",
        "YYYYYYYYYYYYYYY",
     ]},
  "dots": {
     "reveal": "A Nail-Polish Bottle", "hint": "You paint your nails with it!",
     "closed": True,
     "points": [
        # brush stick (top), going clockwise from top-left
        (44, 6), (50, 6), (56, 6),
        # down right side of stick to cap top
        (56, 14), (56, 20),
        (62, 20), (68, 20),
        # cap right side down
        (68, 28), (68, 36),
        # neck right
        (60, 38), (60, 44),
        # body shoulder + right wall
        (72, 46), (80, 54),
        (82, 62), (82, 78), (82, 88),
        # bottom-right corner curve
        (78, 94), (70, 97),
        # bottom edge
        (58, 98), (42, 98), (30, 97),
        # bottom-left corner
        (22, 94), (18, 88),
        # body left wall up
        (18, 78), (18, 62), (20, 54), (28, 46),
        # neck left
        (40, 44), (40, 38),
        # cap left side up
        (32, 36), (32, 28), (32, 20),
        # cap top left to stick base
        (38, 20), (44, 20),
     ]},
  "design": {
     "title": "Design your dream nails!",
     "prompts": [
        "Pick a color for each nail and draw a pattern on every one.",
        "Add hearts, stars, stripes, dots, flowers, and lots of sparkles.",
        "Give your nail salon a fun name and draw it on a sign!"]},
  "facts": [
     "Your nails are made of a tough stuff called keratin - just like your hair!",
     "Fingernails grow faster than toenails, about as fast as the seasons change.",
     "Long ago, people painted their nails with crushed flowers and berries.",
     "Each nail has a little white half-moon shape near the bottom called the lunula."],
  "cover_svg": COVER,
  "coloring_svg": COLORING,
  "corner_svg": CORNER,
}

# guard: every cbn grid row must be the same length
assert len(set(map(len, theme["cbn"]["grid"]))) == 1
