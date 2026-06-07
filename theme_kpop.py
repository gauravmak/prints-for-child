# -*- coding: utf-8 -*-
from engine import star_path

# ---- reusable helpers -------------------------------------------------------
def _rays(cx, cy, r0, r1, n=12):
    import math
    out = []
    for i in range(n):
        a = math.radians(i*360.0/n)
        out.append("<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f'/>"
                   % (cx+r0*math.cos(a), cy+r0*math.sin(a),
                      cx+r1*math.cos(a), cy+r1*math.sin(a)))
    return "".join(out)

def _sparkle(cx, cy, r):
    # tiny four-point sparkle (diamond star) as an outlined white shape
    k = r*0.2
    d = ("M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f Q%.1f,%.1f %.1f,%.1f "
         "Q%.1f,%.1f %.1f,%.1f Q%.1f,%.1f %.1f,%.1f Z" % (
        cx,     cy-r,   cx+k, cy-k,  cx+r, cy,
        cx+k,   cy+k,   cx,   cy+r,
        cx-k,   cy+k,   cx-r, cy,
        cx-k,   cy-k,   cx,   cy-r))
    return "<path d='%s' fill='#fff' stroke-width='1.6'/>" % d

def _note(x, y, s):
    # a single eighth note: head (ellipse) + stem + flag, all outlined white
    return ("<g transform='translate(%.1f,%.1f) scale(%.3f)'>"
            "<ellipse cx='0' cy='14' rx='6.4' ry='4.6' fill='#fff' "
            "transform='rotate(-20 0 14)'/>"
            "<path d='M6,12 L6,-14' fill='none'/>"
            "<path d='M6,-14 q11,3 9,16 q-2,-9 -9,-9 Z' fill='#fff'/>"
            "</g>" % (x, y, s))

# ---- COLORING PAGE: pop idol singing into a mic on a stage ------------------
# viewBox 0 0 200 200.  Outlined white shapes so a child can color inside.
COLORING = """
<g fill='none' stroke='#111' stroke-width='2.4' stroke-linejoin='round' stroke-linecap='round'>
  <!-- big spotlight starburst behind the star (top-left) -->
  <g stroke-width='1.6'>%s</g>
  <!-- floating music notes -->
  %s
  %s
  %s
  <!-- sparkles -->
  %s
  %s
  %s
  <!-- ground / stage line -->
  <path d='M12,182 H188' stroke-width='2.6'/>
  <!-- stage platform front edge -->
  <path d='M40,182 v8 H160 v-8' stroke-width='1.8'/>
  <path d='M40,190 H160' stroke-width='1.8'/>
  <path d='M70,182 v8 M100,182 v8 M130,182 v8' stroke-width='1.2'/>

  <!-- back leg -->
  <path d='M92,150 C88,162 85,172 83,181 L94,181 C96,172 98,162 100,152 Z' fill='#fff'/>
  <!-- front leg -->
  <path d='M108,150 C110,162 112,172 114,181 L125,181 C124,172 122,162 118,152 Z' fill='#fff'/>
  <!-- boots -->
  <path d='M80,181 h17 v5 h-19 q-1,-3 2,-5 Z' fill='#fff'/>
  <path d='M111,181 h17 q3,2 2,5 h-19 Z' fill='#fff'/>

  <!-- dress / sparkly tunic -->
  <path d='M82,104 Q100,96 118,104 L126,150 Q100,142 74,150 Z' fill='#fff'/>
  <!-- little star decoration on the dress -->
  <path d='%s' fill='#fff' stroke-width='1.6'/>

  <!-- left arm raised up cheering (outlined) -->
  <path d='M84,108 Q70,98 64,82 Q62,76 68,74 Q74,73 76,80 Q82,96 92,104 Z' fill='#fff'/>
  <circle cx='65' cy='75' r='6.5' fill='#fff'/>

  <!-- right arm holding the microphone, bent toward mouth -->
  <path d='M118,108 Q132,104 138,92 Q140,86 134,84 Q128,83 126,90 Q122,100 112,104 Z' fill='#fff'/>
  <circle cx='133' cy='84' r='6.5' fill='#fff'/>

  <!-- microphone: head + body, tilted toward the face -->
  <g transform='rotate(-28 130 78)'>
    <ellipse cx='130' cy='72' rx='10' ry='11' fill='#fff'/>
    <path d='M122,72 h16 M122,67 h16 M122,77 h16' stroke-width='1.3'/>
    <path d='M126,82 q4,5 8,0' fill='#fff'/>
    <rect x='128' y='84' width='4' height='20' rx='2' fill='#fff'/>
  </g>

  <!-- head -->
  <circle cx='100' cy='72' r='22' fill='#fff'/>
  <!-- hair: bangs + side -->
  <path d='M78,70 Q76,46 100,44 Q124,46 122,70 Q118,58 108,56 Q104,62 100,56 Q96,62 92,56 Q82,58 78,70 Z' fill='#fff'/>
  <!-- two little ponytails / buns -->
  <circle cx='76' cy='54' r='7' fill='#fff'/>
  <circle cx='124' cy='54' r='7' fill='#fff'/>
  <!-- hair star clip -->
  <path d='%s' fill='#fff' stroke-width='1.3'/>
  <!-- face -->
  <circle cx='92' cy='73' r='2.4' fill='#111'/>
  <circle cx='108' cy='73' r='2.4' fill='#111'/>
  <path d='M86,67 q4,-3 8,-1 M114,67 q-4,-3 -8,-1' stroke-width='1.6'/>
  <!-- open singing mouth -->
  <ellipse cx='100' cy='84' rx='4.5' ry='5.5' fill='#fff'/>
  <!-- cheeks -->
  <circle cx='84' cy='80' r='2.4' fill='none' stroke-width='1.4'/>
  <circle cx='116' cy='80' r='2.4' fill='none' stroke-width='1.4'/>

  <!-- cute roly-poly tiger sidekick, bottom-right -->
  <g stroke-width='2'>
    <ellipse cx='162' cy='168' rx='17' ry='14' fill='#fff'/>
    <circle cx='162' cy='150' r='12' fill='#fff'/>
    <path d='M153,140 l-3,-7 6,3 Z' fill='#fff'/>
    <path d='M171,140 l3,-7 -6,3 Z' fill='#fff'/>
    <circle cx='158' cy='150' r='1.8' fill='#111'/>
    <circle cx='166' cy='150' r='1.8' fill='#111'/>
    <path d='M160,154 q2,2 4,0' fill='none'/>
    <path d='M150,150 h-5 M150,153 h-5 M174,150 h5 M174,153 h5' stroke-width='1'/>
    <path d='M156,165 v8 M168,165 v8' stroke-width='1'/>
  </g>
</g>
""" % (
    _rays(40, 40, 12, 22, 12),
    _note(150, 36, 0.9), _note(170, 56, 0.7), _note(48, 96, 0.75),
    _sparkle(176, 96, 6), _sparkle(28, 130, 5.5), _sparkle(184, 142, 5),
    star_path(100, 124, 9, 4),
    star_path(124, 50, 5, 2.2),
)

# ---- COVER: big star badge with microphone + notes + ribbon -----------------
COVER = """
<g fill='none' stroke='#111' stroke-width='2.6' stroke-linejoin='round' stroke-linecap='round'>
  <!-- outer sparkle rays -->
  <g stroke-width='1.6'>%s</g>
  <!-- big star badge outline -->
  <path d='%s' fill='#fff' stroke-width='2.8'/>
  <path d='%s' fill='#fff' stroke-width='1.4'/>
  <!-- microphone in the centre of the star -->
  <g transform='translate(0,-6)'>
    <ellipse cx='100' cy='86' rx='15' ry='17' fill='#fff'/>
    <path d='M88,80 h24 M88,86 h24 M88,92 h24' stroke-width='1.4'/>
    <path d='M92,100 q8,8 16,0' fill='#fff'/>
    <rect x='95' y='103' width='10' height='26' rx='4' fill='#fff'/>
    <path d='M90,131 q10,5 20,0' fill='#fff'/>
  </g>
  <!-- little notes flanking the mic -->
  %s
  %s
  <!-- ribbon label banner -->
  <path d='M40,150 L160,150 L160,172 L100,164 L40,172 Z' fill='#fff' stroke-width='2.4'/>
  <path d='M30,154 L40,150 L40,172 L30,176 L36,165 Z' fill='#fff'/>
  <path d='M170,154 L160,150 L160,172 L170,176 L164,165 Z' fill='#fff'/>
  <text x='100' y='165' text-anchor='middle' font-family="'Nimbus Sans','DejaVu Sans',sans-serif"
        font-size='13' font-weight='800' letter-spacing='2.5' fill='#111' stroke='none'>SUPERSTAR</text>
  <!-- corner sparkles -->
  %s
  %s
</g>
""" % (
    _rays(100, 96, 78, 92, 24),
    star_path(100, 92, 80, 34),
    star_path(100, 92, 66, 28),
    _note(60, 78, 0.85),
    _note(132, 78, 0.85),
    _sparkle(36, 40, 7),
    _sparkle(166, 44, 6),
)

CORNER = ("<svg viewBox='-12 -12 24 24' width='100%%' height='100%%'>"
          "<path d='%s' fill='#fff' stroke='#111' stroke-width='1.6' "
          "stroke-linejoin='round'/></svg>" % star_path(0, 0, 11, 4.6))

# ---- maze icons (0..100 box) ------------------------------------------------
# START = a microphone
ICON_START = """<g fill='#fff' stroke='#111' stroke-width='4' stroke-linejoin='round' stroke-linecap='round'>
  <ellipse cx='50' cy='34' rx='18' ry='20'/>
  <path d='M36,28 h28 M36,34 h28 M36,40 h28' stroke-width='2.5'/>
  <path d='M40,52 q10,9 20,0' fill='#fff'/>
  <rect x='44' y='54' width='12' height='30' rx='5'/>
  <path d='M38,84 q12,6 24,0' fill='#fff'/></g>"""
# END = a glowing star on the stage spotlight
ICON_END = """<g fill='#fff' stroke='#111' stroke-width='4' stroke-linejoin='round' stroke-linecap='round'>
  <path d='%s'/></g>""" % star_path(50, 46, 38, 16)

# ---- count icon: a gold star (0..100 box) -----------------------------------
COUNT_ICON = ("<g fill='#fff' stroke='#111' stroke-width='5' stroke-linejoin='round'>"
              "<path d='%s'/></g>" % star_path(50, 52, 40, 17))

theme = {
  "key": "kpop",
  "title": "GOLDEN",
  "subtitle": "K-Pop Star Activity Book",
  "seed": 105,
  "words": ["GOLDEN", "STAGE", "SONG", "STAR", "SHINE", "MUSIC", "IDOL", "HERO"],
  "math": [
     ("The band sings 6 songs, then 5 more for an encore. How many songs in all?", "11"),
     ("There are 8 gold stars on the stage. 3 more light up. How many stars now?", "11"),
     ("A dancer does 9 dance moves and then 7 more. How many moves in all?", "16"),
     ("12 stage lights are shining. 4 switch off. How many lights still shine?", "8"),
     ("The hero trio has 3 singers. Each one waves to fans. How many waves?", "3"),
     ("15 fans cheer. 6 of them sit down to rest. How many fans are still cheering?", "9"),
  ],
  "count": {"q": "How many gold stars are shining on the stage?", "n": 6,
            "icon": COUNT_ICON},
  "maze": {"cols": 12, "rows": 12,
           "instr": "Help the singer reach the stage spotlight!",
           "sub": "Find the path from the mic to the star."},
  "icon_start": ICON_START, "icon_end": ICON_END,
  "cbn": {
     "reveal": "a gold star",
     "legend": {"Y": (1, "Gold"), "B": (3, "Blue")},
     "grid": [
        "BBBBBBYBBBBBB",
        "BBBBBBYBBBBBB",
        "BBBBBYYYBBBBB",
        "BBBBBYYYBBBBB",
        "YYYYYYYYYYYYY",
        "BYYYYYYYYYYYB",
        "BBYYYYYYYYYBB",
        "BBBYYYYYYYBBB",
        "BBBYYYYYYYBBB",
        "BBYYYYYYYYYBB",
        "BBYYYBBBYYYBB",
        "BYYYBBBBBYYYB",
        "BBBBBBBBBBBBB",
     ]},
  "dots": {
     "reveal": "A Microphone", "hint": "You sing into it on stage!",
     "closed": True,
     # classic hand mic: round head (top) -> short neck -> straight handle (down)
     "points": [(50, 10), (61, 13), (69, 22), (71, 34), (66, 44), (58, 50),
                (57, 56), (60, 58),
                (60, 84), (57, 90), (43, 90), (40, 84),
                (40, 58), (43, 56), (42, 50),
                (34, 44), (29, 34), (31, 22), (39, 13)]},
  "design": {
     "title": "Design your own K-pop STAGE outfit and dazzling microphone!",
     "prompts": [
        "Draw a sparkly costume and a cool hairstyle for your pop hero.",
        "Decorate a microphone with stars, glitter, and your band's name.",
        "Add stage lights, music notes, and your cute animal sidekick!"]},
  "facts": [
     "K-pop singers practice singing AND dancing at the same time for hours.",
     "Groups have a name for their fans, who cheer with bright light sticks.",
     "The song \"Golden\" is about shining bright and being brave as a team.",
     "Real heroes use teamwork - sharing the spotlight makes everyone shine!"],
  "cover_svg": COVER,
  "coloring_svg": COLORING,
  "corner_svg": CORNER,
}

assert len(set(map(len, theme["cbn"]["grid"]))) == 1
