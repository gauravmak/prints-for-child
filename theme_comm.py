# -*- coding: utf-8 -*-
from engine import star_path, rays, ribbon, FONT

def _heart(cx, cy, s):
    return ("M%g,%g c%g,%g %g,%g 0,%g c%g,%g %g,%g 0,%g Z"
            % (cx, cy-0.15*s, -0.7*s,-0.8*s, -0.7*s,0.55*s, 0.85*s,
                0.7*s,-0.8*s, 0.7*s,0.55*s, -0.85*s))

BUBBLE = ("<rect x='106' y='40' width='84' height='50' rx='15' fill='#fff'/>"
          "<path d='M126,86 L100,102 L142,86 Z' fill='#fff'/>"
          "<text x='148' y='71' text-anchor='middle' font-family=%r font-size='21' "
          "font-weight='800' fill='#111' stroke='none'>HELLO!</text>" % FONT)

# ---- coloring page: a kid greeting, viewBox 0 0 200 200 --------------------
COLORING = """
<g fill='none' stroke='#111' stroke-width='2.4' stroke-linejoin='round' stroke-linecap='round'>
  <path d='M18,188 H182' stroke-width='2.2'/>
  <path d='%s' fill='#fff' stroke-width='1.6'/>
  <path d='%s' fill='#fff' stroke-width='1.6'/>
  <!-- legs + shoes -->
  <rect x='54' y='138' width='12' height='42' rx='6' fill='#fff'/>
  <rect x='70' y='138' width='12' height='42' rx='6' fill='#fff'/>
  <rect x='48' y='176' width='21' height='9' rx='4' fill='#fff'/>
  <rect x='67' y='176' width='21' height='9' rx='4' fill='#fff'/>
  <!-- left arm down -->
  <rect x='39' y='98' width='12' height='34' rx='6' fill='#fff' transform='rotate(12 45 115)'/>
  <!-- body -->
  <path d='M46,96 Q68,86 90,96 L84,144 L52,144 Z' fill='#fff'/>
  <!-- right arm raised holding a phone -->
  <rect x='84' y='66' width='12' height='34' rx='6' fill='#fff' transform='rotate(-26 90 83)'/>
  <rect x='82' y='50' width='16' height='25' rx='4' fill='#fff' transform='rotate(-14 90 62)'/>
  <line x1='86' y1='56' x2='97' y2='53' stroke-width='1.4'/>
  <!-- head + hair + face -->
  <circle cx='66' cy='70' r='20' fill='#fff'/>
  <path d='M47,68 Q49,50 64,50 Q70,44 78,50 Q86,52 85,66'/>
  <circle cx='60' cy='70' r='2.3' fill='#111'/><circle cx='73' cy='70' r='2.3' fill='#111'/>
  <path d='M60,78 q6,6 13,0'/>
  <!-- speech bubble -->
  %s
  <!-- envelope being sent, bottom-right -->
  <rect x='138' y='150' width='46' height='30' rx='3' fill='#fff'/>
  <path d='M138,153 L161,168 L184,153'/>
  <path d='%s' fill='#fff' stroke-width='1.4'/>
  <g stroke-width='1.6'><line x1='118' y1='158' x2='131' y2='158'/>
    <line x1='113' y1='166' x2='129' y2='166'/><line x1='120' y1='174' x2='131' y2='174'/></g>
</g>
""" % (star_path(176,60,7,3), star_path(150,118,6,2.6), BUBBLE, _heart(161,162,11))

# ---- cover emblem ----------------------------------------------------------
COVER = """
<g fill='none' stroke='#111' stroke-width='2.6' stroke-linejoin='round' stroke-linecap='round'>
  <circle cx='100' cy='100' r='86'/>
  <circle cx='100' cy='100' r='77'/>
  %s
  <path d='%s' fill='#fff' stroke-width='2.4'/>
  <!-- envelope behind -->
  <g transform='rotate(-8 84 112)'>
    <rect x='58' y='98' width='52' height='34' rx='3' fill='#fff'/>
    <path d='M58,101 L84,119 L110,101'/>
  </g>
  <!-- speech bubble in front -->
  <rect x='96' y='86' width='56' height='38' rx='12' fill='#fff'/>
  <path d='M112,122 L104,138 L126,122 Z' fill='#fff'/>
  <path d='%s' fill='#fff' stroke-width='1.6'/>
  %s
</g>
""" % (rays(100,100,58,72,24,1.6), star_path(100,70,16,7),
       _heart(124,103,15), ribbon(100,160,108,"LET'S TALK"))

CORNER = ("<svg viewBox='-12 -12 24 24' width='100%%' height='100%%'>"
          "<g fill='#fff' stroke='#111' stroke-width='1.4' stroke-linejoin='round'>"
          "<rect x='-9' y='-7' width='18' height='13' rx='3'/><path d='M-9,-5 L0,2 L9,-5'/></g></svg>")

ICON_START = """<g fill='#fff' stroke='#111' stroke-width='4' stroke-linejoin='round'>
  <rect x='20' y='34' width='44' height='30' rx='4'/><path d='M20,37 L42,53 L64,37'/></g>"""  # envelope
ICON_END = """<g fill='#fff' stroke='#111' stroke-width='4' stroke-linejoin='round' stroke-linecap='round'>
  <path d='M30,40 a14,14 0 0 1 28,0 L58,72 L30,72 Z'/>
  <line x1='44' y1='72' x2='44' y2='84'/>
  <rect x='36' y='48' width='16' height='4' rx='2'/></g>"""  # mailbox

theme = {
  "key": "comm",
  "title": "COMMUNICATION",
  "subtitle": "Ways We Talk & Share · EVS",
  "seed": 256,
  "words": ["TALK","LISTEN","PHONE","LETTER","HELLO","SHARE","SMILE","PLEASE"],
  "math": [
     ("You say hello to 5 friends, then 4 more. How many hellos in all?", "9"),
     ("There are 12 letters in the post box. 5 are taken out. How many are left?", "7"),
     ("You make 3 phone calls in the morning and 3 at night. How many calls?", "6"),
     ("You send 8 messages and get 7 back. How many messages altogether?", "15"),
     ("A class has 14 children. 6 are talking. How many are listening?", "8"),
     ("You write 9 postcards, then 2 more. How many postcards in all?", "11"),
  ],
  "count": {"q":"How many letters can you count?", "n":6,
            "icon":"<g fill='none' stroke='#111' stroke-width='6' stroke-linejoin='round'>"
                   "<rect x='14' y='30' width='72' height='44' rx='5'/>"
                   "<path d='M14,34 L50,60 L86,34'/></g>"},
  "maze": {"cols":12, "rows":12,
           "instr":"Help the letter reach the mailbox!",
           "sub":"Find the path from START to END."},
  "icon_start": ICON_START, "icon_end": ICON_END,
  "cbn": {
     "reveal":"a letter (envelope)",
     "legend":{"E":(1,"Yellow"), "F":(2,"Orange"), "B":(3,"Blue")},
     "grid":[
        "BBBBBBBBBBBBB",
        "BBBBBBBBBBBBB",
        "BBBBBBBBBBBBB",
        "BBFFFFFFFFFBB",
        "BBEFFFFFFFEBB",
        "BBEEFFFFFEEBB",
        "BBEEEFFFEEEBB",
        "BBEEEEEEEEEBB",
        "BBEEEEEEEEEBB",
        "BBEEEEEEEEEBB",
        "BBBBBBBBBBBBB",
        "BBBBBBBBBBBBB",
     ]},
  "dots": {
     "reveal":"A Speech Bubble", "hint":"It is what you say — say hello!",
     "closed":True,
     "points":[(32,20),(68,20),(78,24),(84,34),(84,46),(78,56),(68,60),(52,60),
               (46,73),(44,60),(32,60),(22,56),(16,46),(16,34),(22,24)]},
  "design": {
     "title":"Write a letter or draw a postcard for someone you love!",
     "prompts":[
        "Draw a stamp in the top corner.",
        "Write a kind 'hello' message inside.",
        "Draw who you will send it to and how it will travel!"]},
  "facts":[
     "We communicate by talking, listening, writing, and even with our faces!",
     "Long ago, people sent letters by post — some were even carried by pigeons.",
     "'Please', 'thank you' and 'sorry' are magic words that show good manners.",
     "Good listening is just as important as good talking."],
  "cover_svg": COVER,
  "coloring_svg": COLORING,
  "corner_svg": CORNER,
}
