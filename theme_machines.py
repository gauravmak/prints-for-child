# -*- coding: utf-8 -*-
"""
Machines activity book — the six simple machines and how they help us:
gears, pulleys, levers (see-saw), ramps, wheels & axles, wedges and screws.
(The mechanical-engineer book is about robots; this one is EVS-flavoured.)

Harder set: WS_HARD word search, 15x15 maze, two-step / groups-of / missing-addend
math, 4-colour color-by-number, 32-point dot-to-dot.
"""
import math
from engine import star_path, rays, ribbon, WS_HARD

# ---------------------------------------------------------------------------
# local helpers  (outlines only: fill '#fff', stroke '#111')
# ---------------------------------------------------------------------------
def _gear(cx, cy, r, n=8, sw=2.4):
    """A cog: n teeth around the rim, a white hub and four spokes.  The rim is
    drawn AFTER the teeth so it hides the part of each tooth that is inside."""
    out = []
    for i in range(n):
        out.append("<rect x='%g' y='%g' width='%g' height='%g' rx='%g' fill='#fff' "
                   "stroke-width='%g' transform='rotate(%g %g %g)'/>"
                   % (cx - r * 0.16, cy - r * 1.22, r * 0.32, r * 0.36, r * 0.06,
                      sw, i * 360.0 / n, cx, cy))
    out.append("<circle cx='%g' cy='%g' r='%g' fill='#fff' stroke-width='%g'/>" % (cx, cy, r, sw))
    for i in range(4):
        a = math.radians(45 + i * 90)
        out.append("<line x1='%g' y1='%g' x2='%g' y2='%g' stroke-width='%g'/>"
                   % (cx + r * 0.36 * math.cos(a), cy + r * 0.36 * math.sin(a),
                      cx + r * 0.82 * math.cos(a), cy + r * 0.82 * math.sin(a), sw * 0.6))
    out.append("<circle cx='%g' cy='%g' r='%g' fill='#fff' stroke-width='%g'/>"
               % (cx, cy, r * 0.30, sw))
    return "".join(out)


# The spanner outline lives here as points so the cover art and the dot-to-dot
# puzzle are literally the same shape.  Two open jaws + a straight handle.
SPANNER_PTS = [
    (6, 30), (6, 44), (22, 47), (22, 55), (6, 58), (6, 72),          # left jaw: lip, throat, lip
    (15, 77), (25, 72), (31, 61),                                    # left head, underside
    (40, 60), (50, 60), (60, 60),                                    # handle, underside
    (69, 61), (75, 72), (85, 77),                                    # right head, underside
    (94, 72), (94, 58), (78, 55), (78, 47), (94, 44), (94, 30),      # right jaw
    (85, 25), (75, 30), (69, 41),                                    # right head, top
    (60, 42), (50, 42), (40, 42),                                    # handle, top
    (31, 41), (25, 30), (15, 25),                                    # left head, top
]


def _spanner(x, y, s, sw=2.4):
    """The open-ended spanner, drawn in a local 100x100 box and scaled to s."""
    k = s / 100.0
    L = sw / k
    d = ("M%g,%g " % SPANNER_PTS[0]) + " ".join("L%g,%g" % p for p in SPANNER_PTS[1:]) + " Z"
    return ("<g transform='translate(%g,%g) scale(%g)' stroke-width='%g'>"
            "<path d='%s' fill='#fff'/></g>" % (x, y, k, L, d))


def _pulley(cx, cy, r, sw=2.4):
    """A pulley wheel hanging in its bracket — pull DOWN on one side of the rope
    and the load on the other side goes UP."""
    return ("<path d='M%g,%g V%g H%g V%g' fill='none' stroke-width='%g'/>"
            "<circle cx='%g' cy='%g' r='%g' fill='#fff' stroke-width='%g'/>"
            "<circle cx='%g' cy='%g' r='%g' fill='#fff' stroke-width='%g'/>"
            "<circle cx='%g' cy='%g' r='%g' fill='#fff' stroke-width='%g'/>"
            "<circle cx='%g' cy='%g' r='%g' fill='#fff' stroke-width='%g'/>"
            % (cx - r, cy + r * 0.1, cy - r * 1.5, cx + r, cy + r * 0.1, sw * 0.8,
               cx, cy - r * 1.5, r * 0.30, sw * 0.7,
               cx, cy, r, sw,
               cx, cy, r * 0.62, sw * 0.7,
               cx, cy, r * 0.18, sw * 0.8))


def _bucket(cx, ytop, w, sw=2.4):
    """A bucket with a swing handle."""
    h = w * 0.85
    return ("<path d='M%g,%g q%g,%g %g,0' fill='none' stroke-width='%g'/>"
            "<path d='M%g,%g H%g L%g,%g H%g Z' fill='#fff' stroke-width='%g'/>"
            "<path d='M%g,%g H%g' stroke-width='%g'/>"
            % (cx - w / 2, ytop, w / 2, -w * 0.55, w, sw * 0.8,
               cx - w / 2, ytop, cx + w / 2, cx + w * 0.34, ytop + h, cx - w * 0.34, sw,
               cx - w * 0.42, ytop + h * 0.34, cx + w * 0.42, sw * 0.6))


def _seesaw(cx, cy, w, sw=2.4, tilt=9):
    """A lever: a plank balancing on a triangular fulcrum, centred on (cx, cy)."""
    hw, dy, th = w / 2.0, tilt / 2.0, w * 0.055
    x0, y0, x1, y1 = cx - hw, cy - dy, cx + hw, cy + dy
    return ("<path d='M%g,%g L%g,%g L%g,%g L%g,%g Z' fill='#fff' stroke-width='%g'/>"
            "<path d='M%g,%g L%g,%g L%g,%g Z' fill='#fff' stroke-width='%g'/>"
            % (x0, y0 - th, x1, y1 - th, x1, y1 + th, x0, y0 + th, sw,
               cx, cy + th, cx - w * 0.17, cy + w * 0.30, cx + w * 0.17, cy + w * 0.30, sw))


def _crate(x, y, s, sw=2.4):
    """A wooden crate with cross braces."""
    return ("<path d='M%g,%g h%g v%g h%g Z' fill='#fff' stroke-width='%g'/>"
            "<path d='M%g,%g L%g,%g M%g,%g L%g,%g' stroke-width='%g'/>"
            % (x, y, s, s, -s, sw,
               x, y, x + s, y + s, x + s, y, x, y + s, sw * 0.6))


# ---------------------------------------------------------------------------
# COLORING PAGE  (viewBox 0 0 200 200)
# A machine playground: two meshing gears, a pulley lifting a bucket, and a
# see-saw (a lever) with a crate on the high end.
# ---------------------------------------------------------------------------
COLORING = """
<g fill='none' stroke='#111' stroke-width='2.4' stroke-linejoin='round' stroke-linecap='round'>
  <!-- two meshing gears, top left -->
  %s
  %s
  <!-- pulley on a beam, top right -->
  <path d='M116,20 H194' stroke-width='2.8'/>
  <path d='M122,20 v8 M188,20 v8' stroke-width='1.6'/>
  %s
  <!-- rope: down to the bucket on one side, hanging free on the other -->
  <path d='M142,40 V70 M168,40 V112' stroke-width='2'/>
  <path d='M164,112 q4,6 8,0' stroke-width='2'/>
  %s

  <!-- SEE-SAW (a lever) -->
  <!-- the plank -->
  <path d='M23.6,138 L175.6,154 L176.4,162 L24.4,146 Z' fill='#fff'/>
  <!-- the fulcrum it balances on -->
  <path d='M100,147 L84,179 L116,179 Z' fill='#fff'/>
  <!-- a crate riding the high end -->
  %s
  <!-- a heavy ball on the low end -->
  <circle cx='166' cy='145' r='11' fill='#fff'/>
  <path d='M160,141 q6,-4 12,2' stroke-width='1.4'/>
  <!-- ground -->
  <path d='M8,180 H192' stroke-width='2.6'/>
  <g stroke-width='1.4'><path d='M18,180 l6,-6 M182,180 l-6,-6'/></g>
</g>
""" % (
    _gear(48, 54, 26, 8, sw=2.4),
    _gear(88, 44, 17, 8, sw=2.4),
    _pulley(155, 40, 14, sw=2.4),
    _bucket(142, 70, 26, sw=2.4),
    _crate(24, 114, 26, sw=2.4),
)

# ---------------------------------------------------------------------------
# COVER EMBLEM  (viewBox 0 0 200 200)
# Round badge: a big cog with two crossed spanners behind it.
# ---------------------------------------------------------------------------
COVER = """
<g fill='none' stroke='#111' stroke-width='2.6' stroke-linejoin='round' stroke-linecap='round'>
  <circle cx='100' cy='100' r='86'/>
  <circle cx='100' cy='100' r='77'/>
  <g stroke-width='1.6'>%s</g>
  <path d='%s' fill='#fff' stroke-width='2.4'/>
  <!-- three simple machines: a pulley, a lever and a cog -->
  %s
  %s
  %s
  %s
</g>
""" % (
    rays(100, 100, 58, 72, 24, 1.6),
    star_path(100, 40, 13, 5.5),
    _pulley(52, 82, 13, sw=2.4),
    _seesaw(148, 80, 46, sw=2.4),
    _gear(100, 108, 30, 8, sw=2.6),
    ribbon(100, 162, 128, "LET'S BUILD!"),
)

# ---------------------------------------------------------------------------
# CORNER ICON: a tiny cog
# ---------------------------------------------------------------------------
CORNER = ("<svg viewBox='0 0 100 100' width='100%%' height='100%%'>"
          "<g fill='none' stroke='#111' stroke-linejoin='round' stroke-linecap='round'>"
          + _gear(50, 50, 36, 8, sw=5) + "</g></svg>")

# ---------------------------------------------------------------------------
# MAZE ICONS  (0..100 box): start = a cog, end = the spanner
# ---------------------------------------------------------------------------
ICON_START = ("<g fill='none' stroke='#111' stroke-linejoin='round' stroke-linecap='round'>"
              + _gear(50, 50, 36, 8, sw=4) + "</g>")
ICON_END = ("<g fill='none' stroke='#111' stroke-linejoin='round' stroke-linecap='round'>"
            + _spanner(2, 2, 96, sw=4.5) + "</g>")

# ---------------------------------------------------------------------------
# THEME DICT
# ---------------------------------------------------------------------------
theme = {
  "key": "machines",
  "title": "MACHINES",
  "subtitle": "Simple Machines Around Us · EVS",
  "seed": 503,
  "ws_dirs": WS_HARD,
  "words": ["MACHINE", "LEVER", "PULLEY", "WHEEL", "AXLE",
            "SCREW", "WEDGE", "RAMP", "GEARS", "LIFT"],
  "math": [
     # 1. groups-of / repeated addition -> 5 x 4 = 20
     ("A toy car has 4 wheels. How many wheels do 5 toy cars have?", "20"),
     # 2. missing addend
     ("The tin had 8 bolts. Fill the blank: 8 + ___ = 17 bolts.", "9"),
     # 3. two-step (add then subtract)
     ("There are 15 screws in a box. Dad adds 9 more, then uses 6. How many now?", "18"),
     # 4. subtraction within ~30
     ("A crane lifts 27 bricks. It drops off 8 at the top. How many bricks are left?", "19"),
     # 5. addition with bigger numbers
     ("The big gear has 14 teeth and the small gear has 8. How many teeth in all?", "22"),
     # 6. equal groups
     ("3 wheelbarrows each carry 6 stones. How many stones is that?", "18"),
  ],
  "count": {"q": "How many gears can you count?", "n": 7,
            "icon": "<g fill='none' stroke='#111' stroke-linejoin='round' "
                    "stroke-linecap='round'>" + _gear(50, 50, 33, 8, sw=4) + "</g>"},
  "maze": {"cols": 15, "rows": 15,
           "instr": "The spanner is lost in the workshop — find it!",
           "sub": "Find the path from START to END."},
  "icon_start": ICON_START, "icon_end": ICON_END,
  "cbn": {
     "reveal": "a cog wheel",
     "legend": {"S": (1, "Sky Blue"), "G": (2, "Gray"), "R": (3, "Red"), "T": (4, "Blue")},
     "grid": [
        "SSSSSSTTTTSSSSSS",
        "SSSSSSTTTTSSSSSS",
        "SSSGGGGGGGGGGSSS",
        "SSGGGGGGGGGGGGSS",
        "SGGGGGGGGGGGGGGS",
        "SGGGGGGGGGGGGGGS",
        "TTGGGGRRRRGGGGTT",
        "TTGGGGRRRRGGGGTT",
        "TTGGGGRRRRGGGGTT",
        "TTGGGGRRRRGGGGTT",
        "SGGGGGGGGGGGGGGS",
        "SGGGGGGGGGGGGGGS",
        "SSGGGGGGGGGGGGSS",
        "SSSGGGGGGGGGGSSS",
        "SSSSSSTTTTSSSSSS",
        "SSSSSSTTTTSSSSSS",
     ]},
  "dots": {
     "reveal": "A Spanner", "hint": "It is a lever — it helps you turn a bolt!",
     "closed": True,
     "points": SPANNER_PTS,
  },
  "design": {
     "title": "Invent a machine that does a job you don't like!",
     "prompts": [
        "Draw your machine — give it gears, wheels, levers and buttons.",
        "Draw an arrow to show where you push or pull to start it.",
        "What job does it do? Draw it working, and give it a name."]},
  "facts": [
     "A simple machine helps you do a job with less effort. There are six kinds.",
     "A see-saw is a lever. The point it balances on is called the fulcrum.",
     "A ramp is an inclined plane — pushing a load up one is easier than lifting it.",
     "A pulley is clever: you pull DOWN on the rope to lift the load UP."],
  "cover_svg": COVER,
  "coloring_svg": COLORING,
  "corner_svg": CORNER,
}

assert len(set(map(len, theme["cbn"]["grid"]))) == 1
