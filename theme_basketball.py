# -*- coding: utf-8 -*-
import math
from engine import star_path, rays, ribbon, WS_HARD

# ---------------------------------------------------------------------------
# small local helpers
# ---------------------------------------------------------------------------
def _ball_seams(cx, cy, r):
    """The curved seam lines of a basketball (outlines only, no fill)."""
    # vertical centre seam, horizontal centre seam, two bowed side seams
    k = r * 0.45
    return (
        "<line x1='%g' y1='%g' x2='%g' y2='%g'/>"  % (cx, cy-r, cx, cy+r) +
        "<line x1='%g' y1='%g' x2='%g' y2='%g'/>"  % (cx-r, cy, cx+r, cy) +
        "<path d='M%g,%g Q%g,%g %g,%g'/>"          % (cx-k, cy-r*0.9, cx-k*0.05, cy, cx-k, cy+r*0.9) +
        "<path d='M%g,%g Q%g,%g %g,%g'/>"          % (cx+k, cy-r*0.9, cx+k*0.05, cy, cx+k, cy+r*0.9)
    )

# ---- big basketball scene (coloring page), viewBox 0 0 200 200 -------------
# A player leaping to shoot at a hoop with a backboard, ball mid-air, court hint.
COLORING = """
<g fill='none' stroke='#111' stroke-width='2.4' stroke-linejoin='round' stroke-linecap='round'>
  <!-- little sparkle stars in the sky -->
  <path d='%s' fill='#fff' stroke-width='1.6'/>
  <path d='%s' fill='#fff' stroke-width='1.6'/>
  <!-- backboard + hoop + net (top right) -->
  <rect x='150' y='28' width='40' height='30' rx='3' fill='#fff'/>
  <rect x='162' y='40' width='16' height='12' rx='2' fill='#fff'/>
  <path d='M150,46 H140' stroke-width='3'/>
  <path d='M122,52 H150' stroke-width='3.4'/>
  <!-- net -->
  <path d='M124,53 L128,72 M132,53 L134,72 M140,53 L140,72 M148,53 L146,72'/>
  <path d='M126,60 H146 M127,66 H145 M129,72 H143'/>
  <!-- court floor + key/lines (centre line + half-circle on the open right side) -->
  <path d='M10,186 H190' stroke-width='2.6'/>
  <path d='M120,186 V170 M120,170 a26,16 0 0 1 52,0' stroke-width='1.2'/>
  <!-- BALL: flying toward the hoop, upper-left of hoop -->
  <circle cx='104' cy='40' r='15' fill='#fff'/>
  <g stroke-width='1.6'>%s</g>
  <!-- ===== player (jumping to shoot) ===== -->
  <!-- back leg (bent, trailing) -->
  <path d='M70,150 C60,160 54,168 50,180 L62,180 C66,170 74,162 82,154 Z' fill='#fff'/>
  <!-- front leg (kicked up) -->
  <path d='M92,150 C98,160 100,168 96,178 L84,176 C86,166 84,158 80,152 Z' fill='#fff'/>
  <!-- shoes -->
  <ellipse cx='54' cy='181' rx='9' ry='4' fill='#fff'/>
  <ellipse cx='90' cy='178' rx='9' ry='4' fill='#fff' transform='rotate(20 90 178)'/>
  <!-- shorts -->
  <path d='M64,118 Q84,112 100,118 L96,152 L86,150 L82,150 L70,152 Z' fill='#fff'/>
  <path d='M83,124 V150' stroke-width='1.6'/>
  <!-- jersey torso -->
  <path d='M66,90 Q84,82 102,90 L100,122 Q84,128 66,122 Z' fill='#fff'/>
  <!-- jersey number panel -->
  <circle cx='84' cy='104' r='7' fill='#fff'/>
  <!-- non-shooting (left) arm, reaching up balance -->
  <path d='M68,94 Q54,88 48,74 Q46,68 52,68 Q60,82 74,92 Z' fill='#fff'/>
  <circle cx='49' cy='70' r='6' fill='#fff'/>
  <!-- shooting (right) arm reaching up to the ball -->
  <path d='M100,92 Q110,76 108,58 Q108,52 102,53 Q98,72 90,90 Z' fill='#fff'/>
  <circle cx='105' cy='52' r='7' fill='#fff'/>
  <path d='M101,49 q5,3 0,7'/>
  <!-- head -->
  <circle cx='84' cy='74' r='14' fill='#fff'/>
  <circle cx='79' cy='73' r='1.9' fill='#111'/>
  <circle cx='89' cy='73' r='1.9' fill='#111'/>
  <path d='M79,80 q5,4 10,0'/>
  <!-- motion swooshes near the ball -->
  <g stroke-width='1.6'><path d='M122,30 q6,2 9,8 M120,48 q7,1 10,7'/></g>
</g>
""" % (star_path(28, 36, 6, 2.6), star_path(176, 78, 5, 2.2), _ball_seams(104, 40, 15))

# ---- cover emblem: basketball badge with hoop, star, rays, ribbon ----------
COVER = """
<g fill='none' stroke='#111' stroke-width='2.6' stroke-linejoin='round' stroke-linecap='round'>
  <circle cx='100' cy='100' r='86'/>
  <circle cx='100' cy='100' r='77'/>
  <g stroke-width='1.6'>%s</g>
  <!-- star at top -->
  <path d='%s' fill='#fff' stroke-width='2.4'/>
  <!-- hoop + backboard behind the ball -->
  <rect x='118' y='66' width='30' height='22' rx='3' fill='#fff'/>
  <rect x='126' y='75' width='14' height='11' rx='2' fill='#fff'/>
  <path d='M88,92 H118' stroke-width='3'/>
  <path d='M90,93 L94,108 M98,93 L100,108 M108,93 L106,108 M116,93 L112,108'/>
  <!-- basketball -->
  <circle cx='96' cy='112' r='28' fill='#fff'/>
  <g stroke-width='1.8'>%s</g>
  <!-- ribbon label -->
  %s
</g>
""" % (rays(100, 100, 58, 72, 24, 1.6), star_path(100, 70, 16, 7),
       _ball_seams(96, 112, 28), ribbon(100, 162, 104, "SLAM DUNK"))

# ---- tiny corner basketball -------------------------------------------------
CORNER = ("<svg viewBox='-12 -12 24 24' width='100%%' height='100%%'>"
          "<g fill='#fff' stroke='#111' stroke-width='1.4' stroke-linejoin='round' stroke-linecap='round'>"
          "<circle cx='0' cy='0' r='10'/>"
          "<g stroke-width='1'>" + _ball_seams(0, 0, 10) + "</g></g></svg>")

# ---- maze icons: basketball (start) -> hoop (end), 0..100 box --------------
ICON_START = ("<g fill='#fff' stroke='#111' stroke-width='4' stroke-linejoin='round' stroke-linecap='round'>"
              "<circle cx='50' cy='50' r='30'/>"
              "<g stroke-width='3'>" + _ball_seams(50, 50, 30) + "</g></g>")
ICON_END = """<g fill='#fff' stroke='#111' stroke-width='4' stroke-linejoin='round' stroke-linecap='round'>
  <rect x='24' y='18' width='52' height='34' rx='4'/>
  <rect x='38' y='30' width='24' height='16' rx='2'/>
  <path d='M30,58 H70' stroke-width='5'/>
  <path d='M32,59 L38,84 M44,59 L46,84 M56,59 L54,84 M68,59 L62,84'/>
  <path d='M36,70 H64 M40,80 H60'/></g>"""

theme = {
  "key": "basketball",
  "title": "BASKETBALL",
  "subtitle": "Activity Book",
  "seed": 402,
  "ws_dirs": WS_HARD,
  "words": ["BASKET", "HOOP", "DRIBBLE", "DUNK", "COURT",
            "PASS", "SHOOT", "TEAM", "SCORE", "BOUNCE"],
  "math": [
     # groups-of / repeated addition: 3 baskets worth 2 points each
     ("You score 3 baskets worth 2 points each. How many points in all?", "6"),
     # two-step
     ("There are 12 players. 4 go to rest, then 3 come back. How many are on the court now?", "11"),
     # missing addend
     ("Your team has 8 points. You need 20 to win. 8 + ___ = 20. How many more points?", "12"),
     # subtraction
     ("A pack has 24 basketballs. The team uses 9. How many are left?", "15"),
     # groups-of again, larger
     ("Each player drinks 2 cups of water. There are 5 players. How many cups?", "10"),
     # addition to ~30
     ("Red team scores 16 points and Blue team scores 14. How many points together?", "30"),
  ],
  "count": {"q": "How many basketballs can you count?", "n": 9,
            "icon": "<g fill='none' stroke='#111' stroke-width='5' stroke-linejoin='round' stroke-linecap='round'>"
                    "<circle cx='50' cy='50' r='32'/>"
                    "<g stroke-width='4'>" + _ball_seams(50, 50, 32) + "</g></g>"},
  "maze": {"cols": 15, "rows": 15,
           "instr": "Bounce the basketball to the hoop!",
           "sub": "Find the path from START to END."},
  "icon_start": ICON_START, "icon_end": ICON_END,
  "cbn": {
     "reveal": "a basketball",
     "legend": {".": (0, "White"), "L": (1, "Light Orange"),
                "O": (2, "Orange"), "D": (3, "Dark Orange"),
                "K": (4, "Black")},
     "grid": [
        "...............",
        ".....LLKLL.....",
        "...LLLKKKOOO...",
        "..LLLKLKOKOOO..",
        "..LLKLLKOOKOO..",
        ".LLLKLOKOOKOOO.",
        ".LLLKOOKOOKOOD.",
        ".KKKKKKKKKKKKK.",
        ".LLOKOOKOOKDDD.",
        ".LOOKOOKOOKDDD.",
        "..OOKOOKODKDD..",
        "..OOOKOKDKDDD..",
        "...OOOKKKDDD...",
        ".....ODKDD.....",
        "...............",
     ]},
  "dots": {
     "reveal": "A Basketball", "hint": "It bounces and you shoot it through a hoop!",
     "closed": True,
     "points": [(50, 12), (57, 13), (65, 15), (71, 18), (77, 23), (82, 29),
                (85, 35), (87, 43), (88, 50), (87, 57), (85, 65), (82, 71),
                (77, 77), (71, 82), (65, 85), (57, 87), (50, 88), (43, 87),
                (35, 85), (29, 82), (23, 77), (18, 71), (15, 65), (13, 57),
                (12, 50), (13, 43), (15, 35), (18, 29), (23, 23), (29, 18),
                (35, 15), (43, 13)]},
  "design": {
     "title": "Design your own basketball jersey and team logo!",
     "prompts": [
        "Draw your team name and a cool number on the jersey.",
        "Make a team logo or mascot in the big space below.",
        "Pick your team colors and design your own sneakers!"]},
  "facts": [
     "A basketball hoop is exactly 10 feet high — taller than two grown-ups!",
     "A slam dunk is when a player jumps and pushes the ball down through the hoop.",
     "Dribbling means bouncing the ball with one hand as you run.",
     "A basketball team has 5 players on the court at the same time."],
  "cover_svg": COVER,
  "coloring_svg": COLORING,
  "corner_svg": CORNER,
}

assert len(set(map(len, theme["cbn"]["grid"]))) == 1
