# -*- coding: utf-8 -*-
from engine import star_path, rays, ribbon, WS_HARD


# ---- reusable local helpers -------------------------------------------------
def _sparkle(cx, cy, r, sw=1.6):
    """A tiny 4-point sparkle (diamond star) centred at (cx,cy)."""
    return ("<path d='%s' fill='#fff' stroke='#111' stroke-width='%g'/>"
            % (star_path(cx, cy, r, r * 0.32, n=4, rot=-90), sw))


def _bow(cx, cy, s, sw=2.2):
    """A friendly hair bow centred at (cx,cy). s = half-width of one loop."""
    return (
      "<g stroke-width='%g'>"
      "<path d='M%g,%g C%g,%g %g,%g %g,%g C%g,%g %g,%g %g,%g Z' fill='#fff'/>"
      "<path d='M%g,%g C%g,%g %g,%g %g,%g C%g,%g %g,%g %g,%g Z' fill='#fff'/>"
      "<rect x='%g' y='%g' width='%g' height='%g' rx='2.4' fill='#fff'/>"
      "</g>"
      % (
        sw,
        cx - 2, cy - 2,
        cx - s, cy - s * 0.95,  cx - s, cy + s * 0.95,  cx - 2, cy + 2,
        cx - s * 0.5, cy + s * 0.35,  cx - s * 0.5, cy - s * 0.35,  cx - 2, cy - 2,
        cx + 2, cy - 2,
        cx + s, cy - s * 0.95,  cx + s, cy + s * 0.95,  cx + 2, cy + 2,
        cx + s * 0.5, cy + s * 0.35,  cx + s * 0.5, cy - s * 0.35,  cx + 2, cy - 2,
        cx - 3.4, cy - 4.6, 6.8, 9.2,
      )
    )


def _bottle(cx, cy, scale=1.0, sw=4):
    """A hair-color spray bottle in a 0..100 box, centred near (cx,cy).
    Drawn as outlined white shapes — nozzle, neck, body."""
    return (
      "<g transform='translate(%g,%g) scale(%g) translate(-50,-50)' "
      "fill='#fff' stroke='#111' stroke-width='%g' stroke-linejoin='round' stroke-linecap='round'>"
      # spray trigger / nozzle block at top
      "<rect x='34' y='14' width='20' height='12' rx='3'/>"
      "<path d='M54,16 h12 v6 h-12'/>"        # spray spout
      "<path d='M58,16 l8,-5 M58,22 l8,3'/>"  # spray mist lines
      # neck
      "<rect x='40' y='26' width='14' height='8'/>"
      # body
      "<path d='M32,34 h30 a8,8 0 0 1 8,8 v40 a6,6 0 0 1 -6,6 h-34 a6,6 0 0 1 -6,-6 v-40 a8,8 0 0 1 8,-8 Z'/>"
      # label band
      "<rect x='30' y='52' width='40' height='20' rx='2'/>"
      "</g>"
      % (cx, cy, scale, sw)
    )


def _brush(box_sw=4):
    """A round hairbrush (paddle) in a 0..100 box, handle pointing down."""
    return (
      "<g fill='#fff' stroke='#111' stroke-width='%g' stroke-linejoin='round' stroke-linecap='round'>"
      "<rect x='44' y='52' width='12' height='40' rx='6'/>"   # handle
      "<ellipse cx='50' cy='36' rx='24' ry='28'/>"            # paddle
      "<ellipse cx='50' cy='36' rx='15' ry='18' stroke-width='%g'/>"  # inner pad
      "<g stroke-width='%g'>"
      "<path d='M50,22 v28 M40,26 v22 M60,26 v22 M30,36 h40 M34,28 h32 M34,44 h32'/>"  # bristles
      "</g></g>"
      % (box_sw, max(box_sw - 2, 1.6), max(box_sw - 2.4, 1.4))
    )


# ---- big coloring page: glam doll with flowing fancy hair, viewBox 0 0 200 200
COLORING = """
<g fill='none' stroke='#111' stroke-width='2.4' stroke-linejoin='round' stroke-linecap='round'>
  <!-- corner sparkles -->
  %s %s %s %s

  <!-- ===== LONG FLOWING HAIR drawn in big sections (each can be a colour) ===== -->
  <!-- back hair mass, far behind -->
  <path d='M100,18 C62,18 40,46 40,84 C40,120 50,150 60,178
           C70,168 74,150 72,134 C82,150 86,166 86,182
           C100,176 114,182 114,182 C112,166 118,150 128,134
           C126,150 130,168 140,178 C150,150 160,120 160,84
           C160,46 138,18 100,18 Z' fill='#fff'/>

  <!-- LEFT flowing hair: wave divider lines that split the side mass into
       big sections, each can be coloured differently -->
  <g stroke-width='2.2'>
    <path d='M62,72 C50,92 46,118 50,146 C56,128 62,118 70,112'/>
    <path d='M52,108 C44,128 44,150 54,172 C58,156 64,148 70,142'/>
  </g>
  <!-- LEFT bottom wave tips -->
  <path d='M50,146 C46,160 50,172 60,176 C56,166 58,158 64,152
           C58,153 54,150 50,146 Z' fill='#fff' stroke-width='2.2'/>

  <!-- RIGHT flowing hair: matching wave dividers -->
  <g stroke-width='2.2'>
    <path d='M138,72 C150,92 154,118 150,146 C144,128 138,118 130,112'/>
    <path d='M148,108 C156,128 156,150 146,172 C142,156 136,148 130,142'/>
  </g>
  <!-- RIGHT bottom wave tips -->
  <path d='M150,146 C154,160 150,172 140,176 C144,166 142,158 136,152
           C142,153 146,150 150,146 Z' fill='#fff' stroke-width='2.2'/>

  <!-- centre/front hair parting & top wave -->
  <path d='M100,22 C84,24 74,38 74,56 C82,46 92,42 100,42
           C108,42 118,46 126,56 C126,38 116,24 100,22 Z' fill='#fff'/>
  <path d='M100,42 C96,52 96,58 100,64 C104,58 104,52 100,42 Z' stroke-width='1.8'/>

  <!-- ===== FACE ===== -->
  <path d='M78,72 C78,56 88,48 100,48 C112,48 122,56 122,72
           C122,92 112,108 100,108 C88,108 78,92 78,72 Z' fill='#fff'/>
  <!-- ears -->
  <circle cx='77' cy='80' r='4.5' fill='#fff'/>
  <circle cx='123' cy='80' r='4.5' fill='#fff'/>
  <!-- earrings (little stars) -->
  %s %s

  <!-- face details -->
  <path d='M86,69 q5,-3 10,0 M104,69 q5,-3 10,0' stroke-width='1.4'/>
  <ellipse cx='91' cy='76' rx='3' ry='3.6' fill='#fff'/>
  <ellipse cx='109' cy='76' rx='3' ry='3.6' fill='#fff'/>
  <circle cx='91' cy='76' r='1.4' fill='#111' stroke='none'/>
  <circle cx='109' cy='76' r='1.4' fill='#111' stroke='none'/>
  <path d='M99,81 q1,4 2,0' stroke-width='1.4'/>
  <path d='M92,93 q8,5 16,0' stroke-width='2'/>
  <!-- rosy cheeks -->
  <circle cx='86' cy='90' r='2.4' fill='#fff' stroke-width='1.4'/>
  <circle cx='114' cy='90' r='2.4' fill='#fff' stroke-width='1.4'/>

  <!-- star hair clip on the hair (left of parting) -->
  <g transform='translate(74,40)'>%s</g>

  <!-- statement BOW on top of the head -->
  <g transform='translate(122,40)'>%s</g>

  <!-- ===== a hair-colour SPRAY BOTTLE, bottom-left ===== -->
  <g transform='translate(8,128)'>%s</g>

  <!-- ===== a COMB, bottom-right ===== -->
  <g transform='translate(150,140)' fill='#fff' stroke='#111' stroke-width='2' stroke-linejoin='round'>
    <rect x='0' y='0' width='40' height='12' rx='4'/>
    <path d='M3,12 V40 M9,12 V46 M15,12 V46 M21,12 V46 M27,12 V46 M33,12 V46 M37,12 V40' stroke-width='1.6'/>
  </g>
</g>
""" % (
    _sparkle(24, 24, 8), _sparkle(178, 28, 7),
    _sparkle(20, 104, 6, 1.4), _sparkle(184, 150, 6, 1.4),
    _sparkle(73, 86, 3.2, 1.2), _sparkle(127, 86, 3.2, 1.2),
    "<path d='%s' fill='#fff' stroke='#111' stroke-width='2'/>" % star_path(0, 0, 9, 3.8),
    _bow(0, 0, 9, 2.0),
    _bottle(50, 50, scale=0.46, sw=4),
)


# ---- cover emblem: glam doll head badge + star + rays + ribbon --------------
COVER = """
<g fill='none' stroke='#111' stroke-width='2.6' stroke-linejoin='round' stroke-linecap='round'>
  <circle cx='100' cy='100' r='86'/>
  <circle cx='100' cy='100' r='77'/>
  <g stroke-width='1.6'>%s</g>
  <!-- star at top -->
  <path d='%s' fill='#fff' stroke-width='2.4'/>

  <!-- glam doll head with fabulous flowing hair -->
  <g transform='translate(0,-6)'>
    <!-- back hair -->
    <path d='M100,46 C74,46 60,66 60,90 C60,108 66,122 72,132
             C68,120 70,108 74,100 C72,114 76,126 82,134
             C100,130 118,134 118,134 C124,126 128,114 126,100
             C130,108 132,120 128,132 C134,122 140,108 140,90
             C140,66 126,46 100,46 Z' fill='#fff'/>
    <!-- face -->
    <path d='M84,86 C84,72 91,64 100,64 C109,64 116,72 116,86
             C116,100 108,112 100,112 C92,112 84,100 84,86 Z' fill='#fff'/>
    <!-- top wave / fringe -->
    <path d='M100,50 C88,52 80,62 80,76 C87,68 94,65 100,65
             C106,65 113,68 120,76 C120,62 112,52 100,50 Z' fill='#fff'/>
    <!-- face dots -->
    <circle cx='94' cy='86' r='2' fill='#111' stroke='none'/>
    <circle cx='106' cy='86' r='2' fill='#111' stroke='none'/>
    <path d='M95,98 q5,4 10,0' stroke-width='1.6'/>
    <!-- little star hair clip -->
    <path d='%s' fill='#fff' stroke-width='1.8'/>
  </g>

  <!-- ribbon label -->
  %s
</g>
""" % (
    rays(100, 100, 58, 72, 24, 1.6),
    star_path(100, 30, 13, 5.6),
    star_path(118, 64, 7, 3),
    ribbon(100, 156, 110, "GLAM HAIR"),
)


# ---- tiny corner motif: a sparkle bow --------------------------------------
CORNER = ("<svg viewBox='-12 -12 24 24' width='100%%' height='100%%'>"
          "<g transform='scale(0.66)'>%s</g></svg>" % _bow(0, 0, 12, 3.0))


# ---- maze icons (0..100 box): comb start, hair-colour bottle end -----------
ICON_START = """<g fill='#fff' stroke='#111' stroke-width='4' stroke-linejoin='round' stroke-linecap='round'>
  <rect x='16' y='20' width='68' height='18' rx='7'/>
  <path d='M22,38 V76 M32,38 V82 M42,38 V82 M52,38 V82 M62,38 V82 M72,38 V82 M78,38 V76'/></g>"""

ICON_END = _bottle(50, 50, scale=0.9, sw=4)


theme = {
  "key": "barbie",
  "title": "HAIR COLOR",
  "subtitle": "Doll Glam Salon",
  "seed": 404,
  "words": ["BARBIE", "HAIR", "COLOR", "BRUSH", "STYLE",
            "CURLS", "BRAID", "SHINE", "SALON", "GLAM"],
  "math": [
     # two-step problem
     ("Maya styles 8 dolls in the morning and 7 more after lunch. Then 4 dolls go home. "
      "How many dolls are still at the salon?", "11"),
     # groups-of / repeated addition
     ("3 dolls each get 4 hair clips. How many hair clips is that in all?", "12"),
     # missing-addend
     ("9 dolls already have curls. How many MORE dolls need curls to make 16 in all?", "7"),
     # subtraction within 20+
     ("The salon has 18 color bottles. 9 of them are used up. How many bottles are left?", "9"),
     # addition
     ("Pink hair takes 6 sprays and blue hair takes 8 sprays. How many sprays in all?", "14"),
     # second groups-of, numbers up to ~30
     ("5 dolls each get 5 sparkle stars in their hair. How many stars in all?", "25"),
  ],
  "count": {"q": "How many hair-color bottles can you count?", "n": 9,
            "icon": _bottle(50, 50, scale=0.9, sw=5)},
  "maze": {"cols": 15, "rows": 15,
           "instr": "Help the comb reach the hair-color bottle!",
           "sub": "Find the path from START to END."},
  "icon_start": ICON_START, "icon_end": ICON_END,
  "cbn": {
     "reveal": "a hair-color spray bottle",
     # 5 colours with clear grayscale separation; B is the light background that
     # fills the whole box. Bottle parts are darker so the shape pops.
     "legend": {"B": (1, "Skin"), "P": (2, "Pink"),
                "L": (4, "Purple"), "T": (3, "Teal"), "S": (5, "Blue")},
     # 16 columns x 16 rows, every cell filled.
     # T=cap/spout, P=body, L=label band, S=spray mist, B=background.
     "grid": [
        "BBBBTTTBBBBBBBBB",
        "BBBTTTTTBBSBBSBB",
        "BBBTTTTTBBBSBBBB",
        "BBBBTTTBBSBBSBBB",
        "BBBBPPPBBBBBBBBB",
        "BBBPPPPPBBBBBBBB",
        "BBPPPPPPPBBBBBBB",
        "BBPPPPPPPBBBBBBB",
        "BBPLLLLLPBBBBBBB",
        "BBPLLLLLPBBBBBBB",
        "BBPLLLLLPBBBBBBB",
        "BBPPPPPPPBBBBBBB",
        "BBPPPPPPPBBBBBBB",
        "BBPPPPPPPBBBBBBB",
        "BBBPPPPPBBBBBBBB",
        "BBBBBBBBBBBBBBBB",
     ]},
  "dots": {
     "reveal": "A Hair-Color Bottle", "hint": "You spray it to color the hair!",
     "closed": True,
     # 30 well-spaced points tracing a single clean (non-crossing) spray-bottle
     # outline in a 0..100 box. Start at the cap's top-left and go CLOCKWISE:
     # cap top -> spray spout (juts up-right) -> down right body -> base ->
     # up left body -> back to cap.
     "points": [
        (38, 12), (52, 12),                       # 1-2   cap top
        (52, 16), (62, 14),                       # 3-4   over toward spray nozzle
        (74, 11), (82, 14),                       # 5-6   spout tip
        (76, 20), (64, 22),                       # 7-8   underside of spout back to neck
        (52, 22), (52, 30),                       # 9-10  neck right
        (60, 35), (65, 44),                       # 11-12 right shoulder
        (66, 56), (66, 68),                       # 13-14 right body
        (64, 80), (58, 88),                       # 15-16 lower-right body
        (48, 90), (40, 90),                       # 17-18 base
        (30, 88), (26, 80),                       # 19-20 bottom-left
        (24, 68), (24, 56),                       # 21-22 left body
        (25, 44), (30, 35),                       # 23-24 left shoulder
        (38, 30), (38, 22),                       # 25-26 left neck
        (33, 22), (33, 16),                       # 27-28 left side of cap
        (38, 16)],                                # 29    up to close at the cap
  },
  "design": {
     "title": "Design a GLAM doll hairstyle!",
     "prompts": [
        "Draw long flowing hair — add waves, curls, or a fancy braid.",
        "Color each section a different bright color (pink, purple, teal!).",
        "Add bows, star clips, gems, and lots of sparkles."]},
  "facts": [
     "Hair color comes from a tiny thing called melanin — more of it means darker hair.",
     "People have dyed and styled their hair for thousands of years!",
     "Hairspray helps a fancy hairstyle stay put all day long.",
     "Brushing from the bottom up helps untangle hair without pulling."],
  "cover_svg": COVER,
  "coloring_svg": COLORING,
  "corner_svg": CORNER,
  "ws_dirs": WS_HARD,
}

# guard: every cbn grid row must be the same length
assert len(set(map(len, theme["cbn"]["grid"]))) == 1
