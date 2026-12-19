#!/usr/bin/env python3
"""Concept art for the races of Project Starship (all original designs).

Writes one SVG card per race, a lineup of the playable races to scale and a
contact sheet into the folder this script lives in. Render the SVGs to PNG
with render_png.js (Chromium via Playwright).

    python3 make_race_art.py && node render_png.js
"""
import math
import os
import random

OUT = os.path.dirname(os.path.abspath(__file__))
OL = "#2b2233"          # outline
SW = 3                  # outline width
FONT = "DejaVu Sans, Verdana, Arial, sans-serif"

# Division colours from the GDD (tunic, shoulder stripe)
COMMAND = ("#1f8a8a", "#7fe0d6")
HELM = ("#3b86c6", "#a9dcff")
ENGINEERING = ("#d9822b", "#ffd08a")
SCIENCE = ("#6f53b8", "#c3b0f5")
MEDICAL = ("#eef2ec", "#3fae6b")
SECURITY = ("#56606e", "#c4ccd6")


def attrs(kw):
    out = []
    for k, v in kw.items():
        if v is None:
            continue
        k = k.rstrip("_").replace("_", "-")
        out.append(f'{k}="{v}"')
    return " ".join(out)


def el(tag, **kw):
    return f"<{tag} {attrs(kw)}/>"


def path(d, fill, stroke=OL, sw=SW, **kw):
    return el("path", d=d, fill=fill, stroke=stroke, stroke_width=sw,
              stroke_linejoin="round", stroke_linecap="round", **kw)


def circle(cx, cy, r, fill, stroke=OL, sw=SW, **kw):
    return el("circle", cx=cx, cy=cy, r=r, fill=fill, stroke=stroke, stroke_width=sw, **kw)


def ellipse(cx, cy, rx, ry, fill, stroke=OL, sw=SW, **kw):
    return el("ellipse", cx=cx, cy=cy, rx=rx, ry=ry, fill=fill, stroke=stroke,
              stroke_width=sw, **kw)


def rect(x, y, w, h, fill, rx=0, stroke=OL, sw=SW, **kw):
    return el("rect", x=x, y=y, width=w, height=h, rx=rx, fill=fill, stroke=stroke,
              stroke_width=sw, **kw)


def poly(points, fill, stroke=OL, sw=SW, **kw):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return el("polygon", points=pts, fill=fill, stroke=stroke, stroke_width=sw,
              stroke_linejoin="round", **kw)


def text(x, y, s, size=16, fill=OL, weight="normal", anchor="middle", **kw):
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {attrs(kw)}>{s}</text>')


def g(children, transform=None, **kw):
    t = f' transform="{transform}"' if transform else ""
    a = attrs(kw)
    return f"<g{t} {a}>" + "".join(children) + "</g>"


def sparkle(x, y, r, fill="#fff6c8"):
    return path(f"M{x},{y-r} Q{x+r*0.2},{y-r*0.2} {x+r},{y} Q{x+r*0.2},{y+r*0.2} {x},{y+r} "
                f"Q{x-r*0.2},{y+r*0.2} {x-r},{y} Q{x-r*0.2},{y-r*0.2} {x},{y-r} Z",
                fill, stroke="none")


# --------------------------------------------------------------------- body
def body(w=45, skin="#e9b98f", tunic=COMMAND, pants="#383349", boots="#2b2233",
         hand_r=11, cuff_rank=1):
    """A standard crew body, feet at (0, 0), shoulders at y = -330."""
    t, stripe = tunic
    p = []
    # legs and boots
    p.append(rect(-(w - 10), -180, w - 12, 152, pants, rx=6))
    p.append(rect(2, -180, w - 12, 152, pants, rx=6))
    p.append(rect(-(w - 7), -36, w - 4, 36, boots, rx=8))
    p.append(rect(-3, -36, w - 4, 36, boots, rx=8))
    # arms (behind the torso edge)
    for s in (-1, 1):
        x = -w - 19 if s < 0 else w - 1
        p.append(rect(x, -326, 20, 128, t, rx=10))
        p.append(rect(x, -214, 20, 10, stripe, rx=2, sw=2))           # cuff
        for i in range(cuff_rank):                                       # rank chevrons
            cx = x + 10
            cy = -222 - i * 7
            p.append(path(f"M{cx-7},{cy} L{cx},{cy-5} L{cx+7},{cy}", "none", stroke=stripe, sw=2.5))
        p.append(circle(x + 10, -194, hand_r, skin))
    # neck and torso
    p.append(rect(-10, -360, 20, 34, skin))
    p.append(path(f"M{-w},-330 Q{-w-4},-312 {-w+4},-290 L{-(w-8)},-176 L{w-8},-176 "
                  f"L{w-4},-290 Q{w+4},-312 {w},-330 Z", t))
    p.append(rect(-w + 2, -324, 2 * w - 4, 10, stripe, sw=2))          # shoulder stripe
    p.append(rect(-(w - 8), -196, 2 * (w - 8), 12, "#00000033", stroke="none"))  # belt shade
    p.append(path("M-16,-346 L16,-346 L18,-326 L-18,-326 Z", t))        # high collar
    return p


def face(cy=-385, eye_dx=11, eye="#2b2233", mood="neutral", sx=0):
    p = []
    if mood == "smug":           # half-closed lids, little smile
        for s in (-1, 1):
            x = sx + s * eye_dx
            p.append(path(f"M{x-7},{cy} Q{x},{cy-5} {x+7},{cy}", "none", sw=2.5))
            p.append(path(f"M{x-6},{cy+1} Q{x},{cy+5} {x+6},{cy+1}", eye, stroke="none"))
        p.append(path(f"M{sx-7},{cy+20} Q{sx+2},{cy+25} {sx+10},{cy+18}", "none", sw=2.5))
    elif mood == "fierce":
        for s in (-1, 1):
            x = sx + s * eye_dx
            p.append(ellipse(x, cy, 6, 4.5, "#ffd23f", sw=2))
            p.append(circle(x, cy, 2, OL, stroke="none"))
            p.append(path(f"M{x-10*s},{cy-12} L{x+8*s},{cy-6}", "none", sw=5))
    elif mood == "calm":
        for s in (-1, 1):
            x = sx + s * eye_dx
            p.append(ellipse(x, cy, 9, 11, "#1d2433", sw=2))
            p.append(circle(x - 3, cy - 4, 3, "#ffffff", stroke="none"))
            p.append(path(f"M{x-9},{cy-3} Q{x},{cy-13} {x+9},{cy-3}", "#5fb3a6", sw=2))
        p.append(path(f"M{sx-8},{cy+22} Q{sx},{cy+26} {sx+8},{cy+22}", "none", sw=2.5))
    elif mood == "critic":
        p.append(ellipse(sx - eye_dx, cy, 4, 5, eye, stroke="none"))
        p.append(ellipse(sx + eye_dx, cy, 4, 5, eye, stroke="none"))
        p.append(path(f"M{sx-eye_dx-7},{cy-10} L{sx-eye_dx+6},{cy-9}", "none", sw=2.5))
        p.append(path(f"M{sx+eye_dx-6},{cy-11} Q{sx+eye_dx},{cy-19} {sx+eye_dx+7},{cy-13}", "none", sw=2.5))
        p.append(path(f"M{sx-6},{cy+21} L{sx+7},{cy+19}", "none", sw=2.5))
    else:
        p.append(ellipse(sx - eye_dx, cy, 4, 5, eye, stroke="none"))
        p.append(ellipse(sx + eye_dx, cy, 4, 5, eye, stroke="none"))
        p.append(path(f"M{sx-8},{cy+19} Q{sx},{cy+25} {sx+8},{cy+19}", "none", sw=2.5))
    return p


def dress(o, tunic, pants, cuff):
    """Body colours: the race's own look, or an outfit's (o) for the job art."""
    if o is None:
        return dict(tunic=tunic, pants=pants, cuff_rank=cuff)
    return dict(tunic=o.tunic, pants=o.pants, cuff_rank=o.cuff)


# --------------------------------------------------------------------- races
def human(o=None):
    skin = "#d9a074"
    p = body(skin=skin, **dress(o, COMMAND, "#383349", 1))
    p.append(ellipse(0, -385, 32, 38, skin))
    p.append(path("M-33,-392 Q-34,-430 0,-428 Q34,-430 33,-392 Q22,-410 4,-404 Q-14,-414 -33,-392 Z",
                  "#4a2e22"))
    p += face()
    return g(p)


def space_elf(o=None):
    skin = "#f1e4cf"
    hair = "#dcd3f2"
    hair_dk = "#b6a8de"
    p = []
    # flowing cape behind, caught in a breeze that should not exist indoors
    p.append(path("M-38,-332 C-90,-250 -70,-120 -40,-2 L70,-2 C110,-60 150,-120 120,-200 "
                  "C150,-230 170,-260 150,-300 C120,-270 90,-300 38,-332 Z", "#4b3a7a"))
    p.append(path("M-40,-2 L70,-2", "none", stroke="#e0b84c", sw=6))
    # long hair behind the shoulders, drifting right
    p.append(path("M-30,-410 C-60,-340 -52,-260 -40,-200 C-20,-230 0,-250 10,-280 "
                  "C40,-250 80,-240 110,-215 C90,-270 60,-330 30,-410 Z", hair_dk))
    p += body(w=36, skin=skin, hand_r=10, **dress(o, SCIENCE, "#3a3157", 2))
    # ears: long, swept up and back
    for s in (-1, 1):
        p.append(poly([(s * 26, -398), (s * 70, -452), (s * 30, -372)], skin))
        p.append(path(f"M{s*32},-392 L{s*58},-436", "none", stroke="#d8b7a0", sw=2))
    p.append(ellipse(0, -385, 29, 40, skin))
    # hair front: middle part, long locks down both sides
    p.append(path("M-30,-395 Q-32,-432 0,-430 Q32,-432 30,-395 L28,-340 Q20,-370 16,-400 "
                  "Q0,-412 -16,-400 Q-20,-370 -28,-340 Z", hair))
    # gold circlet with a gem
    p.append(path("M-29,-404 Q0,-394 29,-404", "none", stroke="#e0b84c", sw=4))
    p.append(poly([(0, -406), (5, -399), (0, -392), (-5, -399)], "#8fe3ff", sw=2))
    p += face(mood="smug", eye_dx=10)
    if o is None:
        # the teacup (chosen after four hours of deliberation)
        p.append(path("M54,-202 L80,-202 L76,-184 L58,-184 Z", "#ffffff"))
        p.append(path("M80,-198 Q90,-195 79,-188", "none", sw=2.5))
        p.append(ellipse(67, -180, 16, 3.5, "#ffffff", sw=2))
        for i, x in enumerate((62, 70)):
            p.append(path(f"M{x},-208 q-5,-8 0,-14 q5,-6 0,-14", "none", stroke="#9aa3b5", sw=2))
    # shimmer
    for x, y, r in ((-70, -420, 9), (85, -380, 7), (-95, -260, 6), (120, -150, 8), (60, -460, 6)):
        p.append(sparkle(x, y, r))
    return g(p)


def varn(o=None):
    skin = "#8b7b55"
    p = body(w=62, skin=skin, hand_r=14, **dress(o, ("#4a2630", "#e0b84c"), "#2e2a2a", 3))
    # pauldrons covered in approval stamps
    for s in (-1, 1):
        p.append(path(f"M{s*20},-344 Q{s*95},-356 {s*92},-300 Q{s*70},-290 {s*28},-306 Z", "#9c6b3a"))
        for i, (dx, dy) in enumerate(((52, -325), (75, -318), (40, -312))):
            x = s * dx
            p.append(circle(x, dy, 7, "none", stroke="#c0392b", sw=2))
            p.append(path(f"M{x-4},{dy} L{x+4},{dy}", "none", stroke="#c0392b", sw=2))
    if o is None:
        # chest plate with an official seal
        p.append(path("M-40,-300 L40,-300 L32,-215 L-32,-215 Z", "#b07a40"))
        p.append(circle(0, -262, 18, "#e8d9b0"))
        p.append(text(0, -257, "OK", 14, "#c0392b", "bold"))
    # head: broad jaw, ram horns, tusks
    for s in (-1, 1):
        p.append(path(f"M{s*24},-418 C{s*70},-450 {s*95},-400 {s*70},-372 C{s*58},-360 "
                      f"{s*48},-380 {s*60},-392 C{s*70},-402 {s*55},-420 {s*30},-400 Z", "#e8dcc0"))
    p.append(path("M-36,-410 Q0,-438 36,-410 L40,-360 Q0,-340 -40,-360 Z", skin))
    p.append(path("M-36,-398 Q0,-410 36,-398", "none", sw=6))           # heavy brow
    p += face(cy=-388, mood="fierce", eye_dx=14)
    for s in (-1, 1):
        p.append(poly([(s * 16, -356), (s * 22, -378), (s * 26, -354)], "#f4efe2", sw=2))
    if o is None:
        # clipboard (left) and rubber stamp (right)
        p.append(rect(-122, -250, 46, 60, "#c9a66b", rx=3))
        p.append(rect(-116, -238, 34, 44, "#fbf7ea", sw=2))
        for i in range(4):
            p.append(path(f"M-111,{-228+i*9} L-88,{-228+i*9}", "none", stroke="#8a8a8a", sw=2))
        p.append(rect(80, -232, 18, 26, "#6b4a2a", rx=4))
        p.append(rect(74, -208, 30, 10, "#c0392b", rx=2))
    return g(p)


def thrumm(o=None):
    skin = "#8d8a86"
    p = body(w=58, skin=skin, hand_r=16, **dress(o, ENGINEERING, "#4a4038", 2))
    # square stone head with a heavy brow and crystal nubs
    p.append(rect(-40, -432, 80, 82, skin, rx=16))
    p.append(rect(-42, -410, 84, 14, "#6f6c68", rx=6))
    for x, y, c in ((-24, -424, "#c9a24a"), (10, -428, "#6fb0b8"), (28, -372, "#a0628a"),
                    (-30, -366, "#c9a24a"), (20, -418, "#a0628a")):
        p.append(circle(x, y, 3.2, c, sw=1.5))
    for x in (-18, 2, 20):
        p.append(poly([(x - 6, -432), (x, -448), (x + 6, -432)], "#7fd4d0", sw=2))
    for s in (-1, 1):
        p.append(ellipse(s * 15, -392, 5, 3.5, "#ffb84a", sw=2))
    p.append(path("M-14,-366 L14,-366", "none", sw=3))
    for i in range(3):   # the rumble
        p.append(path(f"M{46+i*10},{-372+i*2} q4,-5 8,0 q4,5 8,0", "none", stroke="#6f6c68", sw=2))
    if o is None:
        # a wrench that is mostly an opinion
        p.append(rect(62, -300, 14, 110, "#9aa3ad", rx=6))
        p.append(path("M54,-318 Q69,-340 84,-318 L78,-306 L70,-316 L62,-306 Z", "#9aa3ad"))
    return g(p)


def kett(o=None):
    p = []
    p.append(path("M-14,-60 L-18,-4 M14,-60 L18,-4", "none", stroke="#f08a2c", sw=6))
    for s in (-1, 1):
        x = s * 18
        p.append(path(f"M{x},-4 l-12,4 M{x},-4 l12,4 M{x},-4 l0,6", "none", stroke="#f08a2c", sw=4))
    # wings with little hands of feathers
    for s in (-1, 1):
        p.append(path(f"M{s*40},-150 C{s*95},-160 {s*100},-90 {s*70},-80 C{s*60},-100 {s*50},-110 {s*40},-110 Z",
                      "#1f9d91"))
        for i in range(3):
            p.append(path(f"M{s*(70+i*8)},{-84+i*4} l{s*10},6", "none", sw=3))
    p.append(ellipse(0, -112, 50, 62, "#2fb6a8"))
    p.append(ellipse(0, -100, 30, 42, "#ffe08a", sw=2))
    # helm-blue sash and a satchel stuffed with messages
    p.append(path("M-38,-150 L36,-70", "none", stroke=(o.tunic[0] if o else HELM[0]), sw=10))
    if o is None:
        p.append(rect(26, -90, 34, 28, "#8a5a32", rx=4))
        p.append(rect(30, -100, 14, 12, "#fffbea", sw=2))
        p.append(rect(42, -104, 12, 14, "#fffbea", sw=2))
    # head, crest, beak
    for i, (dx, c) in enumerate(((-16, "#e84a5f"), (-4, "#ffd23f"), (8, "#2fb6a8"), (18, "#e84a5f"))):
        p.append(path(f"M{dx},-224 C{dx-8},-262 {dx+12},-270 {dx+10},-232 Z", c))
    p.append(circle(0, -198, 36, "#ff8a3d"))
    p.append(poly([(26, -206), (66, -196), (26, -186)], "#ffd23f"))
    p.append(path("M28,-196 L60,-196", "none", sw=2))
    p.append(circle(8, -208, 10, "#ffffff"))
    p.append(circle(11, -208, 5, OL, stroke="none"))
    p.append(circle(13, -211, 1.8, "#ffffff", stroke="none"))
    # motion lines and the speech bubble that never ends
    for i in range(3):
        p.append(path(f"M{-70-i*6},{-170+i*30} l-30,0", "none", stroke="#9aa3b5", sw=3))
    if o is None:
        p.append(path("M40,-370 Q40,-400 70,-400 L160,-400 Q186,-400 186,-370 L186,-330 Q186,-304 160,-304 "
                      "L80,-304 L52,-280 L62,-304 Q40,-308 40,-330 Z", "#ffffff"))
        for i in range(4):
            p.append(path(f"M56,{-382+i*18} q10,-6 20,0 t20,0 t20,0 t20,0 t20,0 t20,0",
                          "none", stroke="#6b6f80", sw=2.2))
    return g(p)


def oolani(o=None):
    skin = "#5fb3a6"
    p = body(w=42, skin=skin, hand_r=12, **dress(o, MEDICAL, "#2f5a5a", 1))
    # webbed fingers
    for x in (-51, 51):
        p.append(path(f"M{x-10},-188 l-4,10 M{x},-184 l0,12 M{x+10},-188 l4,10", "none", stroke=skin, sw=4))
    # gill frills
    for s in (-1, 1):
        p.append(path(f"M{s*28},-410 C{s*80},-440 {s*92},-380 {s*86},-350 C{s*70},-360 {s*50},-360 {s*30},-366 Z",
                      "#3d8f9e"))
        for i in range(4):
            a = -420 + i * 18
            p.append(path(f"M{s*32},{-388+i*4} L{s*(80-i*2)},{a+i*6}", "none", stroke="#f2a6b8", sw=2))
    p.append(ellipse(0, -385, 34, 42, skin))
    p.append(ellipse(0, -368, 20, 14, "#8fd0c4", stroke="none"))
    p += face(mood="calm", eye_dx=14, cy=-392)
    # water flask and droplets
    if o is None:
        p.append(rect(40, -238, 22, 36, "#bfe8f5", rx=6))
        p.append(rect(45, -246, 12, 8, "#2f5a5a", rx=2, sw=2))
    for x, y in ((-90, -300), (80, -330), (-70, -420), (95, -250)):
        p.append(path(f"M{x},{y-10} Q{x+7},{y} {x},{y+5} Q{x-7},{y} {x},{y-10} Z", "#8fd8f0", sw=2))
    p.append(ellipse(-12, 2, 40, 5, "#8fd8f0", stroke="none", opacity="0.7"))
    return g(p)


def vessari(o=None):
    skin = "#e9e0f5"
    gold, gold_lt, gold_dk = "#ffd23f", "#fff09a", "#e0a41c"
    p = []
    # yellow crystal hair in the "can I speak to the manager" cut: a short stacked bob that
    # hugs the head, sides angled longer to the front and reaching the jaw on both sides,
    # a side-swept fringe and a small piecey tuft on the crown
    # short at the back: the stacked crown stops at about ear level, darker underneath
    p.append(path("M-36,-384 Q-48,-414 -34,-438 Q-14,-456 10,-454 Q34,-448 44,-424 Q50,-402 38,-384 "
                  "Q0,-394 -36,-384 Z", gold))
    p.append(path("M-38,-392 Q0,-402 40,-392", "none", stroke=gold_dk, sw=3))
    # piecey tuft: a few thin, uneven strands leaning back
    for bx, tx, ty in ((-4, -8, -466), (4, 6, -474), (12, 22, -468), (20, 36, -458)):
        p.append(poly([(bx - 4, -448), (tx, ty), (bx + 5, -449)], gold_lt, sw=2))
    # a civilian designer's coat: asymmetrical, with a long scarf
    p += body(w=34, skin=skin, hand_r=10, **dress(o, ("#24364a", "#ffd23f"), "#2c3e52", 0))
    if o is None:
        p.append(path("M-30,-330 L34,-330 L60,-120 L-6,-150 Z", "#2e4560"))
        p.append(path("M-14,-340 C-40,-300 -10,-260 -30,-200 L-18,-196 C0,-250 -20,-300 8,-336 Z", "#ff7a59"))
    p.append(ellipse(0, -385, 28, 40, skin, opacity="0.95"))
    p.append(path("M-20,-372 Q-10,-366 0,-370", "none", stroke="#c7bde0", sw=2))   # translucent shading
    # front: the long pieces, curving in under the cheeks to a point at the jaw
    for x in (-1, 1):
        p.append(path(f"M{x*31},-420 Q{x*21},-410 {x*20},-386 Q{x*19},-362 {x*13},-343 "
                      f"Q{x*33},-350 {x*39},-376 Q{x*43},-402 {x*31},-420 Z", gold))
        p.append(path(f"M{x*31},-406 Q{x*32},-370 {x*20},-350", "none", stroke=gold_dk, sw=2))
        p.append(path(f"M{x*37},-396 Q{x*36},-374 {x*30},-360", "none", stroke="#ffffff", sw=1.5))
    # side-swept fringe from a part on the right
    p.append(poly([(26, -432), (16, -448), (-8, -450), (-28, -440), (-34, -420), (-31, -404),
                   (-18, -414), (-2, -424), (14, -430)], gold))
    for d, col, w in (("M16,-444 L-26,-416", gold_dk, 2.5), ("M8,-447 L-28,-426", "#ffffff", 1.5),
                      ("M22,-436 L-8,-422", "#ffffff", 1.5)):
        p.append(path(d, "none", stroke=col, sw=w))
    p += face(mood="critic", eye_dx=10)
    # music notes: the hair chimes
    for x, y in (((-80, -470), (80, -510), (-95, -410)) if o is None else ()):
        p.append(text(x, y, "&#9834;", 30, "#d9a514"))
    if o is None:
        # the review tablet
        p.append(rect(36, -244, 56, 70, "#fbf7ff", rx=6))
        p.append(text(64, -216, "&#9733;&#9733;&#9734;&#9734;&#9734;", 12, "#e0a92b"))
        for i in range(3):
            p.append(path(f"M44,{-204+i*9} L84,{-204+i*9}", "none", stroke="#a9a2c4", sw=2))
    return g(p)


def gubbins(o=None):
    skin = "#c98a5a"
    p = []
    # junk backpack and antenna
    p.append(rect(-56, -200, 112, 90, "#7b6a58", rx=10))
    p.append(rect(-70, -238, 40, 40, "#a35d3a", rx=4))
    p.append(circle(46, -224, 22, "#6b7a8a"))
    p.append(path("M20,-200 L30,-290", "none", sw=3))
    p.append(circle(30, -294, 6, "#ff4d4d"))
    p.append(path("M-50,-205 Q-60,-260 -30,-262", "none", stroke="#8f9aa6", sw=6))
    # feet, legs, overalls
    for s in (-1, 1):
        p.append(ellipse(s * 22, -8, 22, 10, "#3a2f28"))
        p.append(rect(s * 22 - 8, -44, 16, 36, skin, rx=6))
    p.append(ellipse(0, -100, 52, 62, o.tunic[0] if o else "#6b7a3a"))
    if o:
        p.append(path("M-50,-112 Q0,-122 50,-112", "none", stroke=o.tunic[1], sw=6))
    p.append(rect(-20, -120, 16, 16, "#c9a24a", sw=2))
    p.append(rect(12, -90, 18, 14, "#a35d3a", sw=2))
    # four arms, four tools
    arms = [(-48, -130, -92, -150), (48, -130, 92, -152), (-46, -90, -88, -62), (46, -90, 90, -64)]
    for x1, y1, x2, y2 in arms:
        p.append(path(f"M{x1},{y1} Q{(x1+x2)/2},{y1-12} {x2},{y2}", "none", stroke=skin, sw=12))
        p.append(path(f"M{x1},{y1} Q{(x1+x2)/2},{y1-12} {x2},{y2}", "none", stroke=OL, sw=2,
                      stroke_dasharray="0"))
        p.append(circle(x2, y2, 9, skin))
    if o is None:
        p.append(path("M-92,-150 L-110,-196", "none", stroke="#9aa3ad", sw=7))            # wrench
        p.append(path("M-118,-206 q8,-10 16,0", "none", stroke="#9aa3ad", sw=7))
        p.append(path("M92,-152 L108,-200", "none", stroke="#e0b84c", sw=5))              # screwdriver
        p.append(path("M-88,-62 c-10,-6 -10,-14 0,-18 c10,-4 10,-12 0,-18", "none", stroke="#c4ccd6", sw=4))  # spring
        p.append(rect(84, -66, 26, 18, "#56606e", rx=3))                                  # sparking gadget
        for dx, dy in ((118, -74), (114, -50), (124, -60)):
            p.append(path(f"M110,-58 L{dx},{dy}", "none", stroke="#ffd23f", sw=2.5))
    # big head with huge goggles
    p.append(ellipse(0, -186, 46, 40, skin))
    p.append(path("M-46,-196 L46,-196", "none", stroke="#3a2f28", sw=6))
    for s in (-1, 1):
        p.append(circle(s * 20, -196, 19, "#4b5560", sw=3))
        p.append(circle(s * 20, -196, 13, "#9fe0ff", sw=2))
        p.append(circle(s * 20 - 4, -201, 4, "#ffffff", stroke="none"))
    p.append(path("M-12,-166 Q0,-158 14,-168", "none", sw=2.5))
    return g(p)


def ploom(o=None):
    """Colours of a sea float-colony: a translucent blue-violet float with a pink crest,
    long deep-blue tendrils with beaded stinging clusters."""
    defs = ('<defs><linearGradient id="float" x1="0" y1="0" x2="0" y2="1">'
            '<stop offset="0%" stop-color="#c9a8ff"/><stop offset="55%" stop-color="#8fb8ff"/>'
            '<stop offset="100%" stop-color="#7fd6ff"/></linearGradient></defs>')
    p = [defs]
    # trailing tendrils with beads
    cols = ("#2f5bd6", "#7a4fd6", "#3d7bf0", "#7a4fd6", "#2f5bd6")
    for i, (x, c) in enumerate(zip((-50, -25, 0, 25, 50), cols)):
        d = f"M{x},-250 C{x-20},-210 {x+20},-180 {x},-140 C{x-15},-120 {x+10},-110 {x+4},-96"
        p.append(path(d, "none", stroke=c, sw=8))
        p.append(path(d, "none", stroke=OL, sw=1.5, opacity="0.5"))
        for j, y in enumerate((-224, -190, -156, -122)):
            bx = x + (6 if j % 2 else -6)
            p.append(circle(bx, y, 4.5, "#ff6fb5", sw=1.5))
    # soft bell body with a happy face
    p.append(path("M-66,-322 L-66,-300 C-70,-250 -50,-235 0,-232 C50,-235 70,-250 66,-300 L66,-322 Z",
                  "#e3e9ff"))
    for s in (-1, 1):
        p.append(path(f"M{s*20-8},-272 Q{s*20},-282 {s*20+8},-272", "none", sw=3))
        p.append(ellipse(s * 34, -262, 8, 5, "#c9a8ff", stroke="none"))
    p.append(path("M-10,-258 Q0,-248 10,-258", "none", sw=3))
    if o is not None:
        p.append(path("M-70,-304 Q0,-286 70,-304 L68,-290 Q0,-272 -68,-290 Z", o.tunic[0], sw=2))
        p.append(path("M-68,-294 Q0,-277 68,-294", "none", stroke=o.tunic[1], sw=3))
    # translucent float with a crinkled pink crest along the top
    p.append(path("M-100,-296 C-100,-380 -40,-410 0,-410 C40,-410 100,-380 100,-296 "
                  "C60,-308 -60,-308 -100,-296 Z", "url(#float)"))
    p.append(path("M-74,-372 Q-60,-392 -46,-384 Q-34,-410 -18,-398 Q-4,-422 10,-404 Q26,-420 36,-396 "
                  "Q54,-404 62,-382 Q72,-384 80,-366 Q40,-396 -74,-372 Z", "#ff6fb5"))
    for x, y, rx, ry in ((-55, -335, 18, 8), (40, -345, 12, 6), (-10, -320, 10, 4)):
        p.append(ellipse(x, y, rx, ry, "#ffffff", stroke="none", opacity="0.45"))
    # glowing spores
    random.seed(4)
    for _ in range(16):
        x = random.uniform(-140, 140)
        y = random.uniform(-460, -120)
        p.append(circle(x, y, 7, "#bff4ff", stroke="none", opacity="0.35"))
        p.append(circle(x, y, 2.5, "#e8fbff", stroke="none"))
    return g(p)


def luminous():
    defs = ('<defs><radialGradient id="lum" cx="50%" cy="45%" r="55%">'
            '<stop offset="0%" stop-color="#ffffff"/><stop offset="40%" stop-color="#fff2b0"/>'
            '<stop offset="100%" stop-color="#ffc94d" stop-opacity="0"/></radialGradient></defs>')
    p = [defs]
    for i in range(18):   # rays
        a = math.radians(i * 20)
        p.append(path(f"M{math.cos(a)*90},{-300+math.sin(a)*90} L{math.cos(a)*210},{-300+math.sin(a)*210}",
                      "none", stroke="#ffe48a", sw=3, opacity="0.35"))
    p.append(circle(0, -300, 200, "url(#lum)", stroke="none"))
    p.append(path("M-70,-330 C-90,-420 0,-450 30,-400 C80,-440 120,-360 80,-320 C110,-270 40,-220 0,-250 "
                  "C-40,-210 -110,-260 -70,-330 Z", "#fff7d6", stroke="#ffd25a", sw=4))
    # a face, approximately
    p.append(ellipse(-24, -335, 10, 14, "#7a5cff", stroke="none"))
    p.append(ellipse(26, -335, 10, 14, "#7a5cff", stroke="none"))
    p.append(ellipse(2, -290, 14, 18, "#7a5cff", stroke="none"))
    # its best guess at a human arm: three elbows
    pts = [(70, -300), (120, -260), (100, -200), (150, -170), (130, -110)]
    d = "M" + " L".join(f"{x},{y}" for x, y in pts)
    p.append(path(d, "none", stroke="#ffe48a", sw=16))
    p.append(path(d, "none", stroke="#fff7d6", sw=8))
    for x, y in pts[1:4]:
        p.append(circle(x, y, 9, "#fff7d6", stroke="#ffd25a", sw=3))
    p.append(circle(130, -108, 14, "#fff7d6", stroke="#ffd25a", sw=3))
    p.append(text(178, -76, "elbow", 13, "#ffe48a", anchor="end"))
    p.append(text(178, -60, "elbow", 13, "#ffe48a", anchor="end"))
    p.append(text(178, -44, "elbow (?)", 13, "#ffe48a", anchor="end"))
    for x, y, r in ((-150, -440, 10), (150, -470, 8), (-170, -200, 7), (180, -320, 9)):
        p.append(sparkle(x, y, r, "#fff2b0"))
    return g(p)


def monolith():
    p = []
    faces = [
        ([(-140, 0), (-90, -380), (-20, -470), (10, -330), (-40, 0)], "#1a1428"),
        ([(-40, 0), (10, -330), (-20, -470), (60, -420), (110, -250), (80, 0)], "#231b35"),
        ([(80, 0), (110, -250), (60, -420), (150, -300), (170, 0)], "#2f2547"),
    ]
    for pts, c in faces:
        p.append(poly(pts, c, stroke="#4a3d6e", sw=2))
    # slow ripples of light: the closest thing to a face
    for i in range(4):
        p.append(ellipse(-20, -300, 20 + i * 18, 8 + i * 6, "none", stroke="#a98bff", sw=2,
                         opacity=f"{0.8 - i*0.18:.2f}"))
        p.append(ellipse(70, -300, 20 + i * 18, 8 + i * 6, "none", stroke="#a98bff", sw=2,
                         opacity=f"{0.8 - i*0.18:.2f}"))
    p.append(path("M-30,-200 Q25,-180 80,-200", "none", stroke="#a98bff", sw=2, opacity="0.6"))
    # a Kestrel-class ship for scale (top view)
    k = [poly([(0, -9), (20, 0), (0, 9), (-4, 0)], "#cfd6e0", stroke="#ffffff", sw=1),
         rect(-28, -1.5, 28, 3, "#cfd6e0", stroke="none"),
         rect(-34, -9, 22, 3, "#8fb3e0", stroke="none"), rect(-34, 6, 22, 3, "#8fb3e0", stroke="none")]
    p.append(g(k, transform="translate(-140,-120) rotate(-10)"))
    p.append(path("M-146,-106 L-160,-72", "none", stroke="#9aa3b5", sw=1.5))
    p.append(text(-182, -58, "a Kestrel, for scale", 12, "#c4ccd6", anchor="start"))
    return g(p)


# --------------------------------------------------------------------- cards
RACES = [
    # key, name, tier, called, art, scale, dark, notes
    ("human", "Humans", "Equal", "for scale", human, 1.0, False,
     ["Command teal, one chevron: an ensign.", "The balanced default."]),
    ("space_elf", "Space Elves", "Equal", "they hate the name", space_elf, 1.0, False,
     ["3,000-year lives, a breeze indoors,", "and a teacup chosen over four hours."]),
    ("varn", "Varn Hegemony", "Equal", "the Varn", varn, 1.0, False,
     ["Warrior honour, written by bureaucrats.", "Every battle needs a permit."]),
    ("thrumm", "Thrumm", "Equal", "they rumble", thrumm, 1.0, False,
     ["Stone engineers. The ship is", "held together wrong, they say."]),
    ("kett", "Kett", "Minor", "fast talkers", kett, 1.0, False,
     ["Thirty-year lives, talking at", "triple speed. Big tippers."]),
    ("oolani", "Oolani", "Minor", "water mystics", oolani, 1.0, False,
     ["Ancient wisdom, mostly about humidity.", "Seats wet, drinks wetter."]),
    ("vessari", "Vessari", "Minor", "everyone's a critic", vessari, 0.86, False,
     ["Crystal hair chimes at praise", "and cracks at criticism."]),
    ("gubbins", "Gubbins", "Minor", "junk tinkerers", gubbins, 1.0, False,
     ["Four arms, all holding tools", "that almost work."]),
    ("ploom", "Plooms", "Minor", "contagious feelings", ploom, 1.0, False,
     ["Floating empaths: one happy Ploom", "cheers up the whole room."]),
    ("luminous", "The Luminous", "Superior", "the Glowy Ones", luminous, 1.0, True,
     ["Pure light, enormous ego. Its guess", "at a human arm has three elbows."]),
    ("monolith", "The Monolith Kings", "Superior", "the Rocks", monolith, 1.0, True,
     ["One thought per century. Still deciding", "if a 40,000-year-old joke was rude."]),
]

W, H = 400, 640


def card_body(key, name, tier, called, art, scale, dark, notes):
    bg = "#14112a" if dark else "#efe6d6"
    ink = "#e9e4ff" if dark else OL
    sub = "#a9a2d6" if dark else "#6b6480"
    tier_col = {"Minor": "#3fae6b", "Equal": "#1f8a8a", "Superior": "#b35cff"}[tier]
    p = [rect(0, 0, W, H, bg, rx=18, stroke="#00000022", sw=2)]
    if dark:
        random.seed(sum(map(ord, key)))
        for _ in range(60):
            p.append(circle(random.uniform(10, W - 10), random.uniform(80, 570),
                            random.choice((0.8, 1.2, 1.8)), "#ffffff", stroke="none",
                            opacity=f"{random.uniform(0.3, 0.9):.2f}"))
    else:
        for y in range(100, 560, 46):   # bulkhead panel lines
            p.append(path(f"M20,{y} L{W-20},{y}", "none", stroke="#e2d6c0", sw=2))
    p.append(text(24, 44, name, 26, ink, "bold", "start"))
    p.append(rect(24, 56, 86, 22, tier_col, rx=11, stroke="none"))
    p.append(text(67, 72, tier.upper(), 12, "#ffffff", "bold"))
    p.append(text(120, 72, called, 14, sub, anchor="start", font_style="italic"))
    if not dark:
        p.append(ellipse(W / 2, 560, 90, 12, "#00000022", stroke="none"))
    p.append(g([art()], transform=f"translate({W/2},560) scale({scale})"))
    for i, line in enumerate(notes):
        p.append(text(W / 2, 596 + i * 20, line, 14, sub))
    return p


def svg_doc(w, h, children):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            + "".join(children) + "</svg>\n")


def main():
    written = []
    for r in RACES:
        fn = os.path.join(OUT, f"{r[0]}.svg")
        open(fn, "w").write(svg_doc(W, H, card_body(*r)))
        written.append(fn)

    # contact sheet: every card, 4 across
    cols = 4
    gap = 24
    rows = math.ceil(len(RACES) / cols)
    sw_, sh_ = cols * W + (cols + 1) * gap, rows * H + (rows + 1) * gap + 70
    sheet = [rect(0, 0, sw_, sh_, "#d8cdb8", stroke="none"),
             text(gap, 50, "Project Starship: the races (concept art, draft 1)", 34, OL, "bold", "start")]
    for i, r in enumerate(RACES):
        x = gap + (i % cols) * (W + gap)
        y = 70 + gap + (i // cols) * (H + gap)
        sheet.append(g(card_body(*r), transform=f"translate({x},{y})"))
    open(os.path.join(OUT, "sheet.svg"), "w").write(svg_doc(sw_, sh_, sheet))

    # lineup: the nine playable races side by side, to scale
    playable = [r for r in RACES if r[2] != "Superior"]
    step = 240
    lw, lh = step * len(playable) + 80, 640
    lp = [rect(0, 0, lw, lh, "#efe6d6", stroke="none"),
          text(40, 50, "Playable races to scale (a human is about 1.8 m)", 28, OL, "bold", "start")]
    for m, label in ((0, "0 m"), (1, "1 m"), (2, "2 m")):
        y = 560 - m * 228
        lp.append(path(f"M30,{y} L{lw-30},{y}", "none", stroke="#c9bca3", sw=2, stroke_dasharray="8 8"))
        lp.append(text(lw - 34, y - 6, label, 14, "#8a7f6a", anchor="end"))
    for i, r in enumerate(playable):
        x = 40 + step / 2 + i * step
        lp.append(ellipse(x, 560, 60, 9, "#00000022", stroke="none"))
        lp.append(g([r[4]()], transform=f"translate({x},560) scale(0.95)"))
        lp.append(text(x, 600, r[1], 17, OL, "bold"))
    open(os.path.join(OUT, "lineup.svg"), "w").write(svg_doc(lw, lh, lp))
    print("\n".join(written + ["sheet.svg", "lineup.svg"]))


if __name__ == "__main__":
    main()
