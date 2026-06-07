# -*- coding: utf-8 -*-
from engine import star_path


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


def _bow(cx, cy, s, sw=2.4):
    """A friendly hair bow centred at (cx,cy). s = half-width of one loop.
    Returns an SVG fragment (outlined, white fill)."""
    return (
      "<g stroke-width='%g'>"
      # left loop
      "<path d='M%g,%g C%g,%g %g,%g %g,%g C%g,%g %g,%g %g,%g Z' fill='#fff'/>"
      # right loop
      "<path d='M%g,%g C%g,%g %g,%g %g,%g C%g,%g %g,%g %g,%g Z' fill='#fff'/>"
      # centre knot
      "<rect x='%g' y='%g' width='%g' height='%g' rx='2.4' fill='#fff'/>"
      "</g>"
      % (
        sw,
        # left loop control points
        cx - 2, cy - 2,
        cx - s, cy - s * 0.95,  cx - s, cy + s * 0.95,  cx - 2, cy + 2,
        cx - s * 0.5, cy + s * 0.35,  cx - s * 0.5, cy - s * 0.35,  cx - 2, cy - 2,
        # right loop
        cx + 2, cy - 2,
        cx + s, cy - s * 0.95,  cx + s, cy + s * 0.95,  cx + 2, cy + 2,
        cx + s * 0.5, cy + s * 0.35,  cx + s * 0.5, cy - s * 0.35,  cx + 2, cy - 2,
        # knot
        cx - 3.4, cy - 4.6, 6.8, 9.2,
      )
    )


def _big_bow(cx, cy, sw=2.4):
    """A large, clearly-readable hair bow centred at (cx,cy) for the hero art.
    Two plump loops, a knot, and two ribbon tails. ~46 wide, ~30 tall."""
    return (
      "<g stroke-width='%g'>"
      # left loop
      "<path d='M%g,%g C%g,%g %g,%g %g,%g C%g,%g %g,%g %g,%g Z' fill='#fff'/>"
      # right loop
      "<path d='M%g,%g C%g,%g %g,%g %g,%g C%g,%g %g,%g %g,%g Z' fill='#fff'/>"
      # left ribbon tail
      "<path d='M%g,%g C%g,%g %g,%g %g,%g L%g,%g C%g,%g %g,%g %g,%g Z' fill='#fff'/>"
      # right ribbon tail
      "<path d='M%g,%g C%g,%g %g,%g %g,%g L%g,%g C%g,%g %g,%g %g,%g Z' fill='#fff'/>"
      # centre knot
      "<path d='M%g,%g q-7,-7 0,-13 q7,6 0,13 Z' fill='#fff'/>"
      "<path d='M%g,%g q7,-7 0,-13 q-7,6 0,13 Z' fill='#fff'/>"
      "<rect x='%g' y='%g' width='10' height='15' rx='3' fill='#fff'/>"
      "</g>"
      % (
        sw,
        # left loop: from knot-top out around to knot-bottom
        cx - 4, cy - 5,
        cx - 22, cy - 16,  cx - 24, cy + 14,  cx - 4, cy + 6,
        cx - 12, cy + 1,   cx - 12, cy - 1,   cx - 4, cy - 5,
        # right loop
        cx + 4, cy - 5,
        cx + 22, cy - 16,  cx + 24, cy + 14,  cx + 4, cy + 6,
        cx + 12, cy + 1,   cx + 12, cy - 1,   cx + 4, cy - 5,
        # left tail
        cx - 3, cy + 5,
        cx - 8, cy + 14,  cx - 14, cy + 18,  cx - 12, cy + 24,
        cx - 6, cy + 22,
        cx - 5, cy + 16,  cx - 2, cy + 12,   cx - 1, cy + 6,
        # right tail
        cx + 3, cy + 5,
        cx + 8, cy + 14,  cx + 14, cy + 18,  cx + 12, cy + 24,
        cx + 6, cy + 22,
        cx + 5, cy + 16,  cx + 2, cy + 12,   cx + 1, cy + 6,
        # knot halves + rect
        cx - 5, cy + 6,
        cx + 5, cy + 6,
        cx - 5, cy - 7,
      )
    )


# ---- big coloring page: girl with a fancy hairstyle, viewBox 0 0 200 200 ----
COLORING = """
<g fill='none' stroke='#111' stroke-width='2.4' stroke-linejoin='round' stroke-linecap='round'>
  <!-- little sparkle stars in the corners -->
  <path d='%s' fill='#fff' stroke-width='1.8'/>
  <path d='%s' fill='#fff' stroke-width='1.8'/>
  <!-- counter line -->
  <path d='M18,192 H182' stroke-width='2.2'/>
  <path d='M40,192 v-4 M100,192 v-4 M160,192 v-4' stroke-width='1.4'/>

  <!-- shoulders / top so the head sits on a body -->
  <path d='M56,192 C58,170 76,158 100,158 C124,158 142,170 144,192 Z' fill='#fff'/>
  <path d='M100,158 q-6,8 0,16 q6,-8 0,-16' fill='#fff'/>

  <!-- BACK hair mass behind the head (big and round, lots to color) -->
  <path d='M100,30
           C66,30 48,56 48,86
           C48,108 56,124 68,136
           C60,144 58,154 62,164 L74,152
           C82,158 90,160 100,160
           C110,160 118,158 126,152 L138,164
           C142,154 140,144 132,136
           C144,124 152,108 152,86
           C152,56 134,30 100,30 Z' fill='#fff'/>

  <!-- FACE -->
  <path d='M75,72
           C75,55 86,46 100,46
           C114,46 125,55 125,72
           C125,90 115,106 100,106
           C85,106 75,90 75,72 Z' fill='#fff'/>
  <!-- ears -->
  <circle cx='74' cy='82' r='5' fill='#fff'/>
  <circle cx='126' cy='82' r='5' fill='#fff'/>

  <!-- HAIR front: soft fringe framing the face -->
  <path d='M75,72 C71,52 82,36 100,35 C118,36 129,52 125,72
           C122,60 114,55 108,59 C106,49 94,49 92,59
           C86,55 78,60 75,72 Z' fill='#fff'/>

  <!-- face details -->
  <circle cx='90' cy='76' r='2.6' fill='#111'/>
  <circle cx='110' cy='76' r='2.6' fill='#111'/>
  <path d='M84,69 q6,-4 11,-1 M116,69 q-6,-4 -11,-1'/>
  <path d='M98,82 q2,3 4,0'/>
  <path d='M91,93 q9,7 18,0'/>
  <circle cx='82' cy='90' r='2.4' fill='#fff' stroke-width='1.4'/>
  <circle cx='118' cy='90' r='2.4' fill='#fff' stroke-width='1.4'/>

  <!-- BRAID over the right shoulder: a chain of plump segments -->
  <g stroke-width='2.2'>
    <path d='M134,120
             C150,128 150,142 138,148
             C150,154 150,168 138,174
             C148,180 146,190 136,192
             L120,192
             C116,182 122,176 128,172
             C116,166 116,152 128,146
             C116,140 116,126 128,120 Z' fill='#fff'/>
    <path d='M128,134 q12,2 12,-6 M126,160 q14,2 14,-7
             M128,186 q10,1 10,-5' stroke-width='1.8'/>
  </g>
  <!-- small bow tying the braid -->
  %s

  <!-- BIG statement BOW on top of the head -->
  <g transform='translate(100,32) scale(1.25) translate(-100,-32)'>%s</g>

  <!-- hair accessories: a flower clip and a round bead clip -->
  <g stroke-width='2'>
    <circle cx='62' cy='70' r='5.5' fill='#fff'/>
    <circle cx='62' cy='70' r='1.8' fill='#111' stroke='none'/>
    <g stroke-width='1.5'>%s</g>
    <circle cx='140' cy='62' r='4' fill='#fff'/>
    <circle cx='140' cy='72' r='4' fill='#fff'/>
  </g>
</g>
""" % (
    star_path(28, 30, 9, 4),
    star_path(174, 30, 8, 3.5),
    _bow(132, 117, 8, 2.0),
    _big_bow(100, 32, sw=2.0),
    _rays(62, 70, 6, 9.5, 6),
)


# ---- cover emblem: crossed brush & comb badge with bow + ribbon -------------
COVER = """
<g fill='none' stroke='#111' stroke-width='2.6' stroke-linejoin='round' stroke-linecap='round'>
  <circle cx='100' cy='100' r='86'/>
  <circle cx='100' cy='100' r='77'/>
  <g stroke-width='1.6'>%s</g>
  <!-- star at top -->
  <path d='%s' fill='#fff' stroke-width='2.4'/>

  <!-- crossed HAIRBRUSH (left, rotated) and COMB (right, rotated) -->
  <g transform='rotate(-26 100 104)'>
    <!-- brush handle -->
    <rect x='94' y='118' width='12' height='40' rx='5' fill='#fff'/>
    <!-- brush head (rounded paddle) -->
    <ellipse cx='100' cy='96' rx='22' ry='26' fill='#fff'/>
    <ellipse cx='100' cy='96' rx='15' ry='18' fill='#fff' stroke-width='1.6'/>
    <g stroke-width='1.4'>
      <path d='M100,86 v20 M91,90 v16 M109,90 v16 M84,98 h32'/>
    </g>
  </g>
  <g transform='rotate(26 100 104)'>
    <!-- comb spine -->
    <rect x='80' y='70' width='40' height='14' rx='5' fill='#fff'/>
    <!-- comb teeth -->
    <g stroke-width='1.8'>
      <path d='M84,84 v34 M91,84 v40 M98,84 v40 M105,84 v40 M112,84 v40 M116,84 v34'/>
    </g>
  </g>

  <!-- a sweet bow sitting at the crossing point -->
  %s

  <!-- ribbon label -->
  <rect x='34' y='150' width='132' height='22' rx='7' fill='#fff' stroke='none'/>
  <rect x='34' y='150' width='132' height='22' rx='7' fill='none' stroke-width='2'/>
  <text x='100' y='166' text-anchor='middle' font-family="'Nimbus Sans','DejaVu Sans',sans-serif"
        font-size='14' font-weight='800' letter-spacing='3' fill='#111' stroke='none'>HAIR SALON</text>
</g>
""" % (
    _rays(100, 100, 58, 72, 24),
    star_path(100, 30, 13, 5.6),
    _bow(100, 108, 14, 2.4),
)


CORNER = ("<svg viewBox='-12 -12 24 24' width='100%%' height='100%%'>"
          "<g transform='scale(0.62)'>%s</g></svg>" % _bow(0, 0, 12, 3.0))


# ---- maze icons (0..100 box): comb start, bow end --------------------------
ICON_START = """<g fill='#fff' stroke='#111' stroke-width='4' stroke-linejoin='round' stroke-linecap='round'>
  <rect x='18' y='22' width='64' height='18' rx='7'/>
  <path d='M24,40 V78 M34,40 V84 M44,40 V84 M54,40 V84 M64,40 V84 M76,40 V78'/></g>"""

ICON_END = """<g fill='#fff' stroke='#111' stroke-width='5' stroke-linejoin='round' stroke-linecap='round'>
  <path d='M46,50 C30,28 8,32 8,50 C8,68 30,72 46,52 Z'/>
  <path d='M54,50 C70,28 92,32 92,50 C92,68 70,72 54,52 Z'/>
  <rect x='40' y='38' width='20' height='26' rx='6'/></g>"""


theme = {
  "key": "hair",
  "title": "HAIR SALON",
  "subtitle": "Activity Book",
  "seed": 88,
  "words": ["BRAID", "PONYTAIL", "BUN", "CURL", "COMB", "BRUSH", "BOW", "CLIP"],
  "math": [
     ("Lily has 5 pink bows and 4 blue bows. How many bows in all?", "9"),
     ("A braid is made of 3 strands. Two braids use how many strands?", "6"),
     ("There are 15 hair clips in a jar. Mia uses 6. How many are left?", "9"),
     ("Ava ties 8 ponytails, then 8 more. How many ponytails altogether?", "16"),
     ("The salon has 12 ribbons. 4 are sold. How many ribbons are left?", "8"),
     ("Emma curls 9 curls and Zoe curls 5 curls. How many curls together?", "14"),
  ],
  "count": {"q": "How many hair bows can you count?", "n": 6,
            "icon": "<g fill='none' stroke='#111' stroke-width='5' stroke-linejoin='round' stroke-linecap='round'>"
                    "<path d='M48,50 C36,34 14,34 10,50 C6,66 30,72 48,52 Z'/>"
                    "<path d='M52,50 C64,34 86,34 90,50 C94,66 70,72 52,52 Z'/>"
                    "<rect x='42' y='40' width='16' height='20' rx='4'/>"
                    "<path d='M46,60 l-4,22 M54,60 l4,22'/></g>"},
  "maze": {"cols": 12, "rows": 12,
           "instr": "Help the comb reach the hair bow!",
           "sub": "Find the path from START to END."},
  "icon_start": ICON_START, "icon_end": ICON_END,
  "cbn": {
     "reveal": "a pretty hair bow",
     "legend": {"P": (1, "Pink"), "R": (2, "Red"), "B": (3, "Blue")},
     "grid": [
        "BBBBBBBBBBBBB",
        "BBPBBBBBBBPBB",
        "BPPPBBBBBPPPB",
        "BPPPPBBBPPPPB",
        "BPPPPPRPPPPPB",
        "BPPPPRRRPPPPB",
        "BPPPPPRPPPPPB",
        "BPPPPBBBPPPPB",
        "BPPPBBBBBPPPB",
        "BBPBBBBBBBPBB",
        "BBBBBBBBBBBBB",
     ]},
  "dots": {
     "reveal": "A Hair Bow", "hint": "You wear it in your hair!",
     "closed": True,
     "points": [(50, 34), (40, 26), (26, 20), (13, 25), (9, 40),
                (14, 54), (28, 60), (42, 55), (46, 58), (38, 74),
                (44, 90), (50, 80), (56, 90), (62, 74), (54, 58),
                (58, 55), (72, 60), (86, 54), (91, 40), (87, 25),
                (74, 20), (60, 26)],
  },
  "design": {
     "title": "Design a fabulous hairstyle for the salon!",
     "prompts": [
        "Draw long hair, a braid, or a high ponytail.",
        "Add bows, clips, flowers, and sparkly accessories.",
        "Give your salon a name and draw it on a sign!"]},
  "facts": [
     "Hair grows about half an inch every month - that is fast!",
     "Everyone has around 100,000 hairs on their head.",
     "Hair can be straight, wavy, curly, or coily - all are pretty.",
     "Brushing your hair helps keep it smooth and shiny."],
  "cover_svg": COVER,
  "coloring_svg": COLORING,
  "corner_svg": CORNER,
}

# guard: every cbn grid row must be the same length
assert len(set(map(len, theme["cbn"]["grid"]))) == 1
