# -*- coding: utf-8 -*-
"""
Environment activity book (EVS) — trees, clean water, the three R's and
looking after our planet.

Harder set: WS_HARD word search, 15x15 maze, two-step / groups-of / missing-addend
math, 5-colour color-by-number, 30-point dot-to-dot.
"""
import math
from engine import star_path, rays, ribbon, WS_HARD

# ---------------------------------------------------------------------------
# local helpers  (outlines only: fill '#fff', stroke '#111')
# ---------------------------------------------------------------------------
def _leaf(cx, cy, L, rot=0, sw=2.2):
    """A pointed leaf with a midrib and side veins, centred on (cx, cy)."""
    w = L * 0.38
    d = ("M%g,%g C%g,%g %g,%g %g,%g C%g,%g %g,%g %g,%g Z"
         % (cx - L / 2, cy,
            cx - L * 0.22, cy - w, cx + L * 0.22, cy - w, cx + L / 2, cy,
            cx + L * 0.22, cy + w, cx - L * 0.22, cy + w, cx - L / 2, cy))
    veins = []
    for f in (-0.22, 0.0, 0.22):
        veins.append("<path d='M%g,%g L%g,%g'/>"
                     % (cx + L * f - L * 0.10, cy, cx + L * f + L * 0.06, cy - w * 0.62))
        veins.append("<path d='M%g,%g L%g,%g'/>"
                     % (cx + L * f - L * 0.10, cy, cx + L * f + L * 0.06, cy + w * 0.62))
    return ("<g transform='rotate(%g %g %g)'>"
            "<path d='%s' fill='#fff' stroke-width='%g'/>"
            "<path d='M%g,%g H%g' stroke-width='%g'/>"
            "<g stroke-width='%g'>%s</g></g>"
            % (rot, cx, cy, d, sw, cx - L / 2, cy, cx + L / 2, sw * 0.7,
               sw * 0.5, "".join(veins)))


def _globe(cx, cy, r, sw=2.6):
    """The Earth: a circle with an equator and meridians, plus three land blobs
    (kept well inside the rim so nothing gets clipped)."""
    lands = []
    for dx, dy, rx, ry, rot in ((-0.34, -0.18, 0.30, 0.22, -20),
                                (0.28, 0.30, 0.24, 0.16, 15),
                                (0.30, -0.34, 0.16, 0.12, 10)):
        lands.append("<ellipse cx='%g' cy='%g' rx='%g' ry='%g' fill='#fff' "
                     "transform='rotate(%g %g %g)'/>"
                     % (cx + r * dx, cy + r * dy, r * rx, r * ry, rot,
                        cx + r * dx, cy + r * dy))
    return ("<circle cx='%g' cy='%g' r='%g' fill='#fff' stroke-width='%g'/>"
            "<g stroke-width='%g' fill='none'>"
            "<path d='M%g,%g H%g'/>"
            "<ellipse cx='%g' cy='%g' rx='%g' ry='%g'/>"
            "<ellipse cx='%g' cy='%g' rx='%g' ry='%g'/>"
            "</g>"
            "<g stroke-width='%g'>%s</g>"
            % (cx, cy, r, sw,
               sw * 0.6,
               cx - r, cy, cx + r,
               cx, cy, r * 0.45, r,
               cx, cy, r * 0.85, r * 0.5,
               sw * 0.8, "".join(lands)))


def _recycle(cx, cy, r, sw=2.2):
    """The three-arrow recycling mark: one chasing arrow along each edge of a
    triangle (three arrows drawn through the centre just turn into a tangle)."""
    V = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
         for a in (-90, 30, 150)]
    w = r * 0.13
    out = []
    for i in range(3):
        ax, ay = V[i]
        bx, by = V[(i + 1) % 3]
        dx, dy = bx - ax, by - ay
        ln = math.hypot(dx, dy)
        nx, ny = -dy / ln, dx / ln
        P = lambda t, k: (ax + dx * t + nx * k, ay + dy * t + ny * k)
        pts = [P(0.10, w), P(0.64, w), P(0.64, 2.2 * w), P(0.96, 0),
               P(0.64, -2.2 * w), P(0.64, -w), P(0.10, -w)]
        d = ("M%.1f,%.1f " % pts[0]) + " ".join("L%.1f,%.1f" % q for q in pts[1:]) + " Z"
        out.append("<path d='%s' fill='#fff' stroke-width='%g'/>" % (d, sw))
    return "".join(out)


def _bin(x, ytop, w, sw=2.4):
    """A recycling bin: a tapered body, a flat lid with a handle, and the
    recycling mark on the front."""
    h = w * 1.15
    return ("<path d='M%g,%g L%g,%g L%g,%g L%g,%g Z' fill='#fff' stroke-width='%g'/>"
            "<path d='M%g,%g h%g v%g h%g Z' fill='#fff' stroke-width='%g'/>"
            "<path d='M%g,%g h%g v%g h%g Z' fill='#fff' stroke-width='%g'/>"
            "%s"
            % (x + w * 0.06, ytop, x + w * 0.94, ytop,
               x + w * 0.84, ytop + h, x + w * 0.16, ytop + h, sw,
               x, ytop - h * 0.13, w, h * 0.13, -w, sw,
               x + w * 0.38, ytop - h * 0.23, w * 0.24, h * 0.10, -w * 0.24, sw * 0.8,
               _recycle(x + w * 0.5, ytop + h * 0.50, w * 0.24, sw * 0.9)))


def _bigtree(cx, ybase, h, sw=2.6):
    """A big leafy tree: a trunk with roots and five overlapping canopy blobs."""
    tw = h * 0.10
    out = ["<path d='M%g,%g q%g,%g %g,%g L%g,%g q%g,%g %g,%g Z' fill='#fff' stroke-width='%g'/>"
           % (cx - tw * 1.7, ybase,
              tw * 0.9, -h * 0.10, tw * 0.9, -h * 0.42,
              cx + tw * 0.8, ybase - h * 0.42,
              0, h * 0.32, tw * 0.9, h * 0.42, sw)]
    blobs = ((0.0, -0.72, 0.30), (-0.28, -0.58, 0.22), (0.28, -0.58, 0.22),
             (-0.17, -0.86, 0.20), (0.17, -0.86, 0.20))
    for dx, dy, rr in blobs:
        out.append("<circle cx='%g' cy='%g' r='%g' fill='#fff' stroke-width='%g'/>"
                   % (cx + h * dx, ybase + h * dy, h * rr, sw))
    for dx, dy in ((-0.20, -0.70), (0.14, -0.80), (0.24, -0.60)):
        out.append("<circle cx='%g' cy='%g' r='%g' fill='#fff' stroke-width='%g'/>"
                   % (cx + h * dx, ybase + h * dy, h * 0.045, sw * 0.8))
    return "".join(out)


def _sapling(cx, ybase, h, sw=2.2):
    """A little new plant: a stem with two leaves, in a small mound of soil."""
    return ("<path d='M%g,%g V%g' stroke-width='%g'/>"
            "%s%s"
            "<path d='M%g,%g q%g,%g %g,0' fill='#fff' stroke-width='%g'/>"
            % (cx, ybase, ybase - h, sw,
               _leaf(cx - h * 0.30, ybase - h * 0.62, h * 0.62, -24, sw * 0.8),
               _leaf(cx + h * 0.30, ybase - h * 0.86, h * 0.62, 24, sw * 0.8),
               cx - h * 0.42, ybase, h * 0.42, -h * 0.22, h * 0.84, sw))


# The watering-can outline lives here as points so the cover/maze art and the
# dot-to-dot puzzle are literally the same shape.
CAN_PTS = [
    (40, 40), (52, 40), (56, 28), (66, 24), (76, 30), (78, 40),      # body top + handle
    (88, 40), (90, 54), (89, 70), (86, 84),                          # right side
    (80, 91), (66, 94), (52, 94), (44, 90),                          # bottom
    (41, 80), (39, 72),                                              # left side
    (30, 64), (22, 54), (14, 44), (8, 36), (0, 28),                  # the long spout, underside
    (2, 18), (11, 13), (17, 20), (16, 30),                           # the sprinkler rose
    (22, 40), (30, 48), (36, 56), (39, 62),                          # the spout, top side
]


def _can(x, y, s, sw=2.4):
    """The watering can, drawn in a local 100x100 box and scaled to s."""
    k = s / 100.0
    L = sw / k
    d = ("M%g,%g " % CAN_PTS[0]) + " ".join("L%g,%g" % p for p in CAN_PTS[1:]) + " Z"
    return ("<g transform='translate(%g,%g) scale(%g)' stroke-width='%g'>"
            "<path d='%s' fill='#fff'/>"
            "<path d='M41,56 H89' fill='none' stroke-width='%g'/>"
            "<g stroke-width='%g'><path d='M4,22 h9 M6,27 h8'/></g>"
            "</g>" % (x, y, k, L, d, L * 0.6, L * 0.5))


# ---------------------------------------------------------------------------
# COLORING PAGE  (viewBox 0 0 200 200)
# A big tree with birds, a child's new sapling being watered, and a recycling bin.
# ---------------------------------------------------------------------------
COLORING = """
<g fill='none' stroke='#111' stroke-width='2.4' stroke-linejoin='round' stroke-linecap='round'>
  <!-- sun -->
  <g stroke-width='1.8'>%s</g>
  <circle cx='24' cy='24' r='11' fill='#fff'/>
  <!-- birds -->
  <g stroke-width='1.8'>
    <path d='M52,30 q6,-6 12,0 q6,-6 12,0'/>
    <path d='M78,18 q5,-5 10,0 q5,-5 10,0'/>
  </g>
  <!-- cloud -->
  <path d='M150,32 q4,-11 15,-7 q6,-9 15,-2 q11,-1 9,10 q-20,3 -39,-1 Z' fill='#fff'/>

  <!-- the big tree -->
  %s

  <!-- a new sapling and the watering can standing beside it -->
  %s
  %s

  <!-- the recycling bin -->
  %s

  <!-- ground + grass tufts -->
  <path d='M6,184 H194' stroke-width='2.6'/>
  <g stroke-width='1.6'>
    <path d='M18,184 q3,-8 6,-1 M26,184 q3,-9 6,-1'/>
    <path d='M96,184 q3,-8 6,-1 M104,184 q3,-9 6,-1'/>
    <path d='M182,184 q3,-8 6,-1'/>
  </g>
</g>
""" % (
    rays(24, 24, 14, 21, 12),
    _bigtree(126, 184, 114, sw=2.6),
    _sapling(20, 184, 32, sw=2.2),
    _can(38, 132, 52, sw=2.2),
    _bin(160, 146, 32, sw=2.4),
)

# ---------------------------------------------------------------------------
# COVER EMBLEM  (viewBox 0 0 200 200)
# Round badge: the Earth with a leaf on each side and the recycling mark above.
# ---------------------------------------------------------------------------
COVER = """
<g fill='none' stroke='#111' stroke-width='2.6' stroke-linejoin='round' stroke-linecap='round'>
  <circle cx='100' cy='100' r='86'/>
  <circle cx='100' cy='100' r='77'/>
  <g stroke-width='1.6'>%s</g>
  <!-- the recycling mark on top -->
  %s
  <!-- the Earth -->
  %s
  <!-- a leaf on each side -->
  %s
  %s
  %s
</g>
""" % (
    rays(100, 100, 58, 72, 24, 1.6),
    _recycle(100, 48, 19, 2.4),
    _globe(100, 106, 36, sw=2.6),
    _leaf(40, 92, 34, -32, sw=2.2),
    _leaf(160, 92, 34, 32, sw=2.2),
    ribbon(100, 164, 122, "GO GREEN!"),
)

# ---------------------------------------------------------------------------
# CORNER ICON: a tiny leaf
# ---------------------------------------------------------------------------
CORNER = ("<svg viewBox='0 0 100 100' width='100%%' height='100%%'>"
          "<g fill='none' stroke='#111' stroke-linejoin='round' stroke-linecap='round'>"
          + _leaf(50, 50, 92, -35, sw=5) + "</g></svg>")

# ---------------------------------------------------------------------------
# MAZE ICONS  (0..100 box): start = the watering can, end = a young tree
# ---------------------------------------------------------------------------
ICON_START = ("<g fill='none' stroke='#111' stroke-linejoin='round' stroke-linecap='round'>"
              + _can(2, 4, 96, sw=5) + "</g>")
ICON_END = ("<g fill='none' stroke='#111' stroke-linejoin='round' stroke-linecap='round'>"
            + _bigtree(50, 98, 96, sw=5) + "</g>")

# ---------------------------------------------------------------------------
# THEME DICT
# ---------------------------------------------------------------------------
theme = {
  "key": "environment",
  "title": "ENVIRONMENT",
  "subtitle": "Save Our Earth · EVS",
  "seed": 504,
  "ws_dirs": WS_HARD,
  "words": ["RECYCLE", "PLANET", "FOREST", "WATER", "TREES",
            "CLEAN", "REUSE", "GARDEN", "RIVER", "GREEN"],
  "math": [
     # 1. groups-of / repeated addition -> 5 x 4 = 20
     ("Our class plants 5 rows of saplings with 4 in each row. How many saplings?", "20"),
     # 2. missing addend
     ("You collect 8 bottles to recycle. Fill the blank: 8 + ___ = 15 bottles.", "7"),
     # 3. two-step (add then subtract)
     ("A bin has 13 cans. Riya adds 9 more, then 4 are taken away. How many now?", "18"),
     # 4. subtraction within ~30
     ("25 birds are sitting in a tree. 8 of them fly away. How many birds are left?", "17"),
     # 5. addition with bigger numbers
     ("Our class saves 14 litres of water and Class 3 saves 9. How many litres in all?", "23"),
     # 6. equal groups
     ("6 children each plant 3 seeds. How many seeds are planted in all?", "18"),
  ],
  "count": {"q": "How many leaves can you count?", "n": 8,
            "icon": "<g fill='none' stroke='#111' stroke-linejoin='round' "
                    "stroke-linecap='round'>" + _leaf(50, 50, 88, -30, sw=4) + "</g>"},
  "maze": {"cols": 15, "rows": 15,
           "instr": "Carry the water through the garden to the little tree!",
           "sub": "Find the path from START to END."},
  "icon_start": ICON_START, "icon_end": ICON_END,
  "cbn": {
     "reveal": "a fruit tree",
     "legend": {"S": (1, "Sky Blue"), "G": (2, "Green"), "N": (3, "Brown"),
                "R": (4, "Red"), "B": (5, "Dark Green")},
     "grid": [
        "SSSSSSSSSSSSSSSS",
        "SSSSSGGGGGGSSSSS",
        "SSSGGGGGGGGGGSSS",
        "SSGGGGGRGGGGGGSS",
        "SGGGGGGGGGGGGGGS",
        "SGGGRGGGGGGRGGGS",
        "SGGGGGGGGGGGGGGS",
        "SSGGGGGGRGGGGGSS",
        "SSSGGGGGGGGGGSSS",
        "SSSSSGGGGGGSSSSS",
        "SSSSSSSNNSSSSSSS",
        "SSSSSSSNNSSSSSSS",
        "SSSSSSNNNNSSSSSS",
        "SSSSSNNNNNNSSSSS",
        "BBBBBBBBBBBBBBBB",
        "BBBBBBBBBBBBBBBB",
     ]},
  "dots": {
     "reveal": "A Watering Can", "hint": "It gives a thirsty new plant a drink!",
     "closed": True,
     "points": CAN_PTS,
  },
  "design": {
     "title": "Make a poster to save our Earth!",
     "prompts": [
        "Draw the Earth with a big happy smile.",
        "Write a slogan on your poster, like SAVE WATER or PLANT A TREE.",
        "Draw ONE thing you promise to do — and colour it in bright colours."]},
  "facts": [
     "Trees breathe in the gas we breathe out, and give us fresh oxygen in return.",
     "Reduce, Reuse, Recycle — the three R's that keep our planet clean.",
     "Turning off the tap while you brush your teeth saves litres of water every day.",
     "Paper is made from trees, so using both sides of a page helps save a forest."],
  "cover_svg": COVER,
  "coloring_svg": COLORING,
  "corner_svg": CORNER,
}

assert len(set(map(len, theme["cbn"]["grid"]))) == 1
