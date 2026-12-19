#!/usr/bin/env python3
"""Concept art for the ships of Project Starship (all original designs).

Side views, bow to the right. One SVG card per ship plus a contact sheet,
written into the folder this script lives in. Shares the drawing helpers of
../races/make_race_art.py. Render to PNG with ../races/render_png.js:

    python3 make_ship_art.py && node render_png.js
"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "races"))
from make_race_art import (OL, circle, ellipse, g, path, poly, rect, sparkle,  # noqa: E402
                           svg_doc, text)

W, H = 560, 400
TEAL, TEAL_LT = "#1f8a8a", "#7fe0d6"
HULL, HULL_DK = "#d3d9e2", "#a9b3c2"
GLOW = "#7fe0ff"


def windows(x0, x1, y, step=10, r=2.2, col="#ffe9a0"):
    return [circle(x, y, r, col, stroke="none") for x in range(int(x0), int(x1), step)]


def engine_glow(x, y, rx=8, ry=10, col=GLOW):
    return [ellipse(x, y, rx + 6, ry + 6, col, stroke="none", opacity="0.25"),
            ellipse(x, y, rx, ry, col, stroke="none")]


def nacelle(x0, x1, y, r, body="#8fb3e0", cap=GLOW):
    p = [rect(x0, y - r, x1 - x0, 2 * r, body, rx=r)]
    p += engine_glow(x0, y, 4, r * 0.7)
    p.append(path(f"M{x1-r*1.5},{y-r} Q{x1+r},{y} {x1-r*1.5},{y+r}", cap, sw=2))
    return p


# ------------------------------------------------------------ Concord classes
def kestrel():
    """Top view (bow right), so the delta command hull reads at a glance."""
    p = []
    for y in (-50, 50):                                             # slung nacelles and struts
        p.append(poly([(-120, y * 0.2), (-96, y * 0.2), (-104, y), (-128, y)], HULL_DK))
        p += nacelle(-230, -40, y, 11)
    p.append(rect(-210, -14, 240, 28, HULL, rx=14))                 # spine
    p += engine_glow(-210, 0, 5, 9)
    p.append(path("M-200,0 L-140,0", "none", stroke=TEAL, sw=4))
    p.append(rect(-196, -3, 56, 6, "#c4ccd6", rx=3, sw=1.5))        # tail fin, seen from above
    p.append(path("M175,0 Q120,-14 -30,-92 Q-62,-98 -74,-80 Q-80,-40 -70,0 "
                  "Q-80,40 -74,80 Q-62,98 -30,92 Q120,14 175,0 Z", HULL))   # the delta
    p.append(path("M-60,-70 Q-66,0 -60,70", "none", stroke=TEAL, sw=3))
    p.append(path("M40,0 L165,0", "none", stroke="#e6ebf2", sw=4))  # dorsal ridge
    p.append(path("M40,0 L165,0", "none", stroke=OL, sw=1.5))
    p.append(circle(20, 0, 18, "#e6ebf2"))                          # bridge dome
    p.append(circle(20, 0, 7, "#bfe8ff", sw=2))
    for y in (-40, 40):
        p.append(ellipse(-30, y, 9, 5, "#e6ebf2", sw=2))            # sensor blisters
    for y in (-58, -30, 30, 58):
        p += windows(-50, 60 - abs(y), y, 12, 1.8)
    p.append(text(-120, 26, "WAYFARER", 10, "#3d4a5e", "bold"))
    return g(p)


def heron():
    p = []
    for x, h in ((-70, 120), (-10, 110)):                           # relief pods on crane lines
        p.append(path(f"M{x},34 L{x-6},{h-14}", "none", stroke=HULL_DK, sw=3))
        p.append(rect(x - 22, h - 14, 32, 22, "#e0a43c", rx=4))
        p.append(path(f"M{x-16},{h-3} L{x+4},{h-3}", "none", stroke="#fff3d0", sw=2))
    p += nacelle(-230, -130, 14, 13, "#e6ece4", "#8ef0b0")
    p.append(path("M-160,-10 Q-60,-40 60,-14 Q90,10 60,34 Q-60,52 -160,30 Z", "#eef2ec"))
    p.append(path("M-150,12 Q-40,20 70,10", "none", stroke="#3fae6b", sw=5))
    p += windows(-130, 50, -6, 12)
    p.append(path("M40,-12 C60,-70 70,-96 110,-104", "none", stroke="#eef2ec", sw=22))  # the neck
    p.append(path("M40,-12 C60,-70 70,-96 110,-104", "none", stroke=OL, sw=2, opacity="0.6"))
    p.append(path("M96,-122 Q150,-128 200,-104 Q150,-86 96,-88 Q84,-104 96,-122 Z", "#eef2ec"))  # med pod
    p.append(path("M108,-104 l12,0 l6,-10 l8,20 l6,-10 l20,0", "none", stroke="#3fae6b", sw=3))  # pulse line
    p += windows(104, 190, -116, 10, 1.8, "#bff7d6")
    return g(p)


def bastion():
    p = []
    p.append(poly([(200, 8), (130, -42), (-150, -54), (-210, -24), (-210, 40), (-150, 58), (130, 44)], "#56606e"))
    for x in (-110, -40, 30, 100):
        p.append(path(f"M{x},-48 L{x+12},48", "none", stroke="#454d59", sw=2.5))
    p.append(path("M-200,8 L196,8", "none", stroke=TEAL_LT, sw=4))
    p.append(poly([(-120, -54), (-70, -54), (-62, -76), (-112, -78)], "#6b7686"))      # bridge tower
    p += windows(-108, -70, -64, 9, 2, "#bfe8ff")
    for x in (-60, 40, 120):
        p.append(ellipse(x, -44, 12, 6, "#9fc6e8"))                  # shield emitters
    p.append(rect(-200, 40, 290, 14, "#2e3540", rx=7))               # flush nacelles
    p += engine_glow(-202, 47, 5, 7)
    p += engine_glow(-210, 8, 6, 22)
    p += windows(-150, 120, -24, 14, 2)
    return g(p)


def halcyon():
    p = []
    for y in (-46, 46):                                             # nacelles above and below
        p.append(path(f"M-150,{y*0.4} L-120,{y}", "none", stroke=HULL_DK, sw=6))
        p += nacelle(-230, -60, y, 9, "#a99adf")
    p.append(rect(-220, -8, 380, 16, HULL, rx=8))                    # thin spine
    p.append(path("M-210,0 L150,0", "none", stroke="#6f53b8", sw=3))
    for x in (-150, -90, 80, 120):
        p.append(circle(x, -12, 9, "#e6e0fb"))                       # lab pods
    p.append(ellipse(10, 0, 34, 88, "none", stroke="#6f53b8", sw=16))   # sensor ring
    p.append(ellipse(10, 0, 34, 88, "none", stroke=OL, sw=2))
    p.append(ellipse(10, 0, 26, 80, "none", stroke=OL, sw=2))
    for y in range(-70, 80, 20):
        p.append(circle(10 + 30 * math.cos(math.asin(min(1, abs(y) / 88))) * (1 if y % 40 else -1) * 0,
                        y, 2, "#e0d4ff", stroke="none"))
    p.append(path("M160,-34 Q196,0 160,34 Q178,0 160,-34 Z", "#e6e0fb"))  # forward dish
    p.append(path("M170,0 L200,0", "none", stroke=OL, sw=2.5))
    p.append(circle(204, 0, 4, GLOW))
    return g(p)


def meridian():
    p = []
    p += nacelle(-250, -110, 52, 12, "#d9c89a", "#ffe9a0")
    p.append(path("M-180,30 L-150,48", "none", stroke="#b89a4a", sw=6))
    p.append(path("M-240,-20 L180,-20 Q240,-10 250,14 Q200,44 -220,40 Q-250,20 -240,-20 Z", "#f4efe2"))
    p.append(path("M-230,18 Q0,26 240,14", "none", stroke="#c9a24a", sw=4))
    p.append(path("M-200,-20 L-190,-44 L130,-44 L160,-20 Z", "#f4efe2"))          # deck tiers
    p.append(path("M-160,-44 L-150,-64 L70,-64 L96,-44 Z", "#f4efe2"))
    p.append(path("M-110,-64 L-100,-80 L10,-80 L30,-64 Z", "#f4efe2"))
    p.append(path("M110,-44 Q140,-70 168,-44 Z", "#a8e6f0"))                     # observation dome
    for y, x0, x1 in ((-2, -220, 220), (8, -210, 200), (-32, -180, 140), (-54, -140, 80), (-72, -96, 14)):
        p += windows(x0, x1, y, 9, 1.8)
    p.append(path("M-190,-44 L130,-44 M-150,-64 L70,-64", "none", stroke="#c9a24a", sw=2))
    p += engine_glow(-244, 10, 6, 16, "#ffe9a0")
    return g(p)


def lantern():
    defs = ('<defs><radialGradient id="lanterncore"><stop offset="0%" stop-color="#ffffff"/>'
            '<stop offset="45%" stop-color="#ffd86b"/><stop offset="100%" stop-color="#ff9e3d" stop-opacity="0"/>'
            '</radialGradient></defs>')
    p = [defs]
    p.append(circle(0, 0, 90, "url(#lanterncore)", stroke="none"))
    for x in (-180, 180):                                           # docking arms
        p.append(path(f"M{x*0.3},0 L{x},0", "none", stroke=HULL_DK, sw=8))
        p.append(rect(x - 10 if x > 0 else x - 4, -16, 14, 32, HULL, rx=4))
    for sx, y in ((200, -30), (-212, 26)):                          # tiny docked ships
        p.append(poly([(sx, y - 6), (sx + (22 if sx > 0 else -22), y), (sx, y + 6)], "#cfd6e0", sw=1.5))
    p.append(poly([(-46, -100), (46, -100), (60, -120), (-60, -120)], "#8a6a3a"))   # roof
    p.append(poly([(-20, -120), (20, -120), (0, -150)], "#8a6a3a"))
    p.append(circle(0, -156, 7, "none", stroke="#c9a24a", sw=3))
    p.append(poly([(-50, 100), (50, 100), (64, 118), (-64, 118)], "#8a6a3a"))       # base
    for x in (-46, -16, 16, 46):                                    # cage bars
        p.append(path(f"M{x},-100 Q{x*1.25},0 {x},100", "none", stroke="#6b4f2a", sw=6))
    p.append(ellipse(0, 0, 70, 14, "none", stroke=HULL_DK, sw=8))   # habitat ring
    p += windows(-40, 44, 10, 10, 2.2)
    p.append(text(0, 160, "", 1))
    return g(p, transform="scale(0.95)")


# ------------------------------------------------------------ race ships
def seedwing():
    p = []
    # sails like a maple seed, billowing in a breeze that does not exist in space
    p.append(path("M-60,-6 C-120,-120 -20,-150 60,-120 C20,-90 0,-50 10,-6 Z", "#d9d0f5", opacity="0.85"))
    p.append(path("M-50,-8 C-80,-80 -30,-120 40,-118 M-30,-8 C-40,-70 0,-100 30,-108 "
                  "M-10,-8 C-10,-50 10,-80 20,-96", "none", stroke="#e0b84c", sw=2))
    p.append(path("M-90,8 C-180,40 -200,100 -140,110 C-140,80 -110,50 -60,24 Z", "#d9d0f5", opacity="0.85"))
    p.append(path("M-80,12 C-140,40 -170,80 -148,104", "none", stroke="#e0b84c", sw=2))
    p.append(path("M200,4 C120,-34 -60,-30 -170,4 C-60,36 120,40 200,4 Z", "#6f53b8"))   # seed hull
    p.append(path("M190,4 C100,-14 -40,-14 -150,4", "none", stroke="#e0b84c", sw=2.5))
    p.append(path("M150,4 c-10,8 -20,8 -30,0 c-10,-8 -20,-8 -30,0", "none", stroke="#e0b84c", sw=2))
    # the tea room, shaped like a teacup
    p.append(path("M60,-22 L100,-22 L94,-4 L66,-4 Z", "#ffffff"))
    p.append(path("M100,-18 Q112,-14 98,-8", "none", sw=2.5))
    for x in (74, 86):
        p.append(path(f"M{x},-28 q-4,-6 0,-12 q4,-6 0,-12", "none", stroke="#c4ccd6", sw=2))
    p += windows(-100, 160, 8, 14, 2, "#e9e0ff")
    for x, y, r in ((-200, -80, 8), (140, -90, 7), (220, 60, 6), (-30, 90, 6)):
        p.append(sparkle(x, y, r))
    return g(p)


def writ():
    p = []
    p.append(rect(-190, -64, 270, 128, "#7a4a2e", rx=6))            # the filing cabinet
    for i in range(3):
        y = -58 + i * 41
        p.append(rect(-182, y, 254, 36, "#9c6b3a", rx=3))
        p.append(rect(-70, y + 12, 36, 10, "#d9c08a", rx=5, sw=2))     # drawer handle
        p.append(rect(-150, y + 10, 44, 16, "#fbf7ea", sw=2))           # label slot
        p.append(path(f"M-146,{y+18} L-112,{y+18}", "none", stroke="#8a8a8a", sw=2))
    for x, y in ((20, -40), (40, 2), (10, 40)):                      # approval seals
        p.append(circle(x, y, 10, "none", stroke="#c0392b", sw=2.5))
        p.append(path(f"M{x-6},{y} L{x+6},{y}", "none", stroke="#c0392b", sw=2.5))
    # the bow: a giant rubber stamp
    p.append(rect(80, -22, 50, 44, "#4a2630", rx=6))
    p.append(rect(130, -50, 26, 100, "#6b4a2a", rx=4))
    p.append(rect(156, -56, 16, 112, "#c0392b", rx=3))
    p.append(text(194, 6, "APPROVED", 13, "#c0392b", "bold", transform="rotate(90 194 6)"))
    for s in (-1, 1):                                               # ram horns on the bow
        p.append(path(f"M110,{s*-22} C150,{s*-70} 190,{s*-60} 170,{s*-36} C162,{s*-28} 150,{s*-40} 160,{s*-48} "
                      f"C150,{s*-58} 130,{s*-46} 122,{s*-22} Z", "#e8dcc0"))
    for y in (-40, 0, 40):
        p += engine_glow(-194, y, 5, 10, "#ff9e3d")
    return g(p)


def quarry():
    p = []
    pts = [(-170, -20), (-130, -70), (-40, -90), (40, -80), (110, -50), (130, 0), (100, 60),
           (10, 80), (-90, 76), (-160, 40)]
    p.append(poly(pts, "#8d8a86"))
    p.append(poly([(-60, -40), (0, -60), (30, -20), (-20, 10), (-70, -10)], "#7a7773", sw=2))
    random.seed(7)
    for _ in range(18):
        x, y = random.uniform(-140, 100), random.uniform(-60, 60)
        p.append(circle(x, y, random.uniform(2.5, 4.5), random.choice(("#c9a24a", "#6fb0b8", "#a0628a")), sw=1.2))
    for x, y in ((40, -86), (60, -78), (-20, 76)):
        p.append(poly([(x - 8, y), (x, y - 26), (x + 8, y)], "#7fd4d0", sw=2))
    p.append(poly([(120, -28), (210, 0), (120, 28)], "#9aa3ad"))     # the drill
    for i in range(4):
        x = 132 + i * 18
        p.append(path(f"M{x},{-24+i*6} L{x+12},{24-i*6}", "none", sw=2))
    for y in (-30, 20):                                             # bolted-on engines
        p.append(rect(-220, y - 12, 70, 24, "#d9822b", rx=6))
        for x in (-210, -180):
            p.append(circle(x, y - 12, 3, "#5a4a3a", stroke="none"))
        p += engine_glow(-222, y, 5, 9, "#ffb84a")
    p += windows(-120, 80, 30, 16, 2.4, "#ffb84a")
    return g(p)


def dart():
    p = []
    for i in range(4):
        p.append(path(f"M{-200-i*10},{-20+i*14} l-50,0", "none", stroke="#9aa3b5", sw=3))
    for c, (y1, y2) in zip(("#e84a5f", "#ffd23f", "#2fb6a8"), ((-40, -10), (-18, 8), (4, 34))):
        p.append(path(f"M-120,0 C-170,{y1} -200,{y1} -210,{y1-6} C-190,{(y1+y2)/2} -170,{y2} -120,6 Z", c))
    p.append(path("M200,0 C140,-44 -60,-40 -130,0 C-60,40 140,44 200,0 Z", "#2fb6a8"))
    p.append(path("M200,0 C150,-20 60,-24 0,-20 L0,20 C60,24 150,20 200,0 Z", "#ff8a3d"))
    p.append(path("M40,-26 Q90,-52 130,-20 Z", "#bfe8ff"))           # cockpit bubble
    p.append(path("M-20,30 L-10,52", "none", stroke=OL, sw=2.5))
    p.append(rect(-40, 50, 44, 26, "#8a5a32", rx=5))                 # the mailbag pod
    p.append(rect(-34, 44, 14, 10, "#fffbea", sw=2))
    p.append(rect(-18, 40, 12, 14, "#fffbea", sw=2))
    p += engine_glow(-132, 2, 5, 9, "#ffd23f")
    return g(p)


def tidepool():
    p = []
    for s in (-1, 1):                                               # gill-frill fins
        p.append(path(f"M-70,{s*60} C-120,{s*120} -170,{s*110} -150,{s*60} C-130,{s*40} -100,{s*30} -80,{s*40} Z",
                      "#3d8f9e"))
        for i in range(4):
            p.append(path(f"M-84,{s*50} L{-150+i*14},{s*(96-i*8)}", "none", stroke="#f2a6b8", sw=2))
    p.append(path("M-120,0 C-170,-60 -230,-50 -230,-10 L-190,0 L-230,10 C-230,50 -170,60 -120,0 Z",
                  "#3d8f9e"))                                       # tail fin
    p.append(circle(0, 0, 100, "#7fd6e8", opacity="0.85"))           # the water bubble
    p.append(path("M-96,10 Q-60,-4 -24,10 T48,10 T98,8 Q96,60 0,98 Q-90,70 -96,10 Z", "#4fb2d1",
                  stroke="none", opacity="0.8"))
    for x, y in ((-40, 40), (30, 60)):                              # fish
        p.append(path(f"M{x},{y} q12,-8 22,0 q-10,8 -22,0 Z M{x},{y} l-8,-6 l0,12 Z", "#ffb84a", sw=1.5))
    for x, y, r in ((-30, -50, 8), (40, -30, 5), (10, -70, 4)):
        p.append(circle(x, y, r, "#e8fbff", stroke="#ffffff", sw=1.5, opacity="0.8"))
    p.append(ellipse(0, 0, 112, 26, "none", stroke="#2f5a5a", sw=10))   # frame ring
    p.append(ellipse(0, 0, 112, 26, "none", stroke=OL, sw=2))
    p.append(path("M100,-16 Q150,0 100,16", "#eef2ec"))              # helm pod
    p += engine_glow(-118, 0, 4, 8)
    return g(p)


def escalation():
    """Vessari: a yellow crystal ship shaped like their haircut seen from the side: a rounded
    stacked crown cut short at the back (dark underneath), and a long blade sweeping forward
    and down, curving in to a point under the bow."""
    gold, gold_lt, gold_dk, under = "#ffd23f", "#fff09a", "#e0a41c", "#8a6410"
    p = []
    p.append(path("M-160,4 C-100,-14 80,-12 150,10 C80,34 -100,34 -160,4 Z", "#e9e0f5"))   # core hull
    p += windows(-120, 40, 14, 14, 2, "#ffffff")
    p.append(poly([(-160, -8), (-112, -22), (-118, 22), (-162, 18)], under))              # short back
    p.append(path("M-150,-12 C-160,-60 -110,-104 -20,-106 C80,-108 150,-70 178,-14 "
                  "C192,18 186,44 168,70 C150,40 120,16 60,2 L-110,-6 Z", gold))
    for i in range(5):                                              # streaks toward the point
        x0 = -120 + i * 44
        col, w = (gold_dk, 2.5) if i % 2 else ("#ffffff", 1.5)
        p.append(path(f"M{x0},{-96+abs(i-2)*4} C{x0+80},{-80+i*4} {150-i*6},{-20+i*6} {166-i*4},{56-i*6}",
                      "none", stroke=col, sw=w))
    p.append(path("M-150,-12 C-148,-40 -132,-60 -110,-72", "none", stroke=gold_lt, sw=4))
    for x, y in ((-210, -80), (200, -90), (-60, 70)):
        p.append(text(x, y, "&#9834;", 28, "#d9a514"))
    p += engine_glow(-162, 4, 4, 8, "#fff09a")
    return g(p)


def patchwork():
    p = []
    for x, y, rr, col in ((-200, -40, 14, "#ff9e3d"), (-196, 0, 9, GLOW), (-210, 34, 18, "#ffd23f"),
                          (-160, 64, 7, "#ff6fb5")):
        p.append(rect(x - 10, y - rr, 60, 2 * rr, "#6b7a8a" if rr % 2 else "#7b6a58", rx=rr))
        p += engine_glow(x - 10, y, 4, rr * 0.7, col)
    p.append(rect(-160, -50, 120, 100, "#7b6a58", rx=10))            # old cargo box
    p.append(ellipse(10, 0, 70, 40, "#6b7a8a"))                     # a fuel tank from someone's ship
    p.append(rect(70, -36, 90, 66, "#c86a3a", rx=6))                 # a cockpit from another one
    p.append(path("M160,-30 L200,-10 L200,20 L160,26 Z", "#bfe8ff"))
    for x, y in ((-120, -20), (20, 10), (110, 14), (-60, 30)):       # duct-tape patches
        p.append(path(f"M{x-10},{y-10} L{x+10},{y+10} M{x+10},{y-10} L{x-10},{y+10}", "none",
                      stroke="#c4ccd6", sw=6))
    p.append(path("M-20,-40 L-30,-110", "none", sw=3))              # satellite dish, glued on
    p.append(path("M-60,-120 Q-30,-90 0,-124 Q-30,-104 -60,-120 Z", "#c4ccd6"))
    p.append(path("M-120,50 C-110,80 -90,70 -96,100 M40,38 C46,70 30,80 40,96", "none", stroke="#2b2233", sw=2.5))
    p.append(poly([(80, 30), (120, 30), (128, 70), (86, 64)], "#a35d3a"))   # a door, hanging open
    for dx, dy in ((140, 80), (150, 64), (130, 92)):
        p.append(path(f"M126,70 L{dx},{dy}", "none", stroke="#ffd23f", sw=2.5))
    p.append(text(-100, 4, "WE UPGRADED IT", 10, "#fbf7ea", "bold"))
    return g(p)


def drift():
    """Plooms: a living float-colony in their sea-float colours."""
    defs = ('<defs><linearGradient id="driftfloat" x1="0" y1="0" x2="0" y2="1">'
            '<stop offset="0%" stop-color="#c9a8ff"/><stop offset="55%" stop-color="#8fb8ff"/>'
            '<stop offset="100%" stop-color="#7fd6ff"/></linearGradient></defs>')
    p = [defs]
    for i, (x, c) in enumerate(zip(range(-120, 121, 40), ("#2f5bd6", "#7a4fd6", "#3d7bf0", "#7a4fd6",
                                                           "#2f5bd6", "#7a4fd6", "#3d7bf0"))):
        d = f"M{x},20 C{x-30},60 {x+10},80 {x-30},110 C{x-50},124 {x-44},132 {x-64},140"
        p.append(path(d, "none", stroke=c, sw=7))
        for t in (0.25, 0.5, 0.75):
            p.append(circle(x - 34 * t - 8, 20 + 112 * t, 4, "#ff6fb5", sw=1.5))
    p.append(path("M-170,20 C-170,-70 -60,-100 40,-90 C140,-80 190,-30 180,20 C100,8 -100,8 -170,20 Z",
                  "url(#driftfloat)"))                              # the float
    p.append(path("M-130,-56 Q-110,-96 -90,-80 Q-70,-120 -40,-96 Q-10,-130 20,-100 Q50,-126 70,-94 "
                  "Q100,-110 110,-80 Q130,-84 140,-60 Q20,-100 -130,-56 Z", "#ff6fb5"))   # crest sail
    for x, y, rx, ry in ((-100, -10, 26, 10), (60, -24, 18, 7)):
        p.append(ellipse(x, y, rx, ry, "#ffffff", stroke="none", opacity="0.45"))
    random.seed(9)
    for _ in range(14):                                             # spore-light windows
        x, y = random.uniform(-150, 160), random.uniform(-60, 10)
        p.append(circle(x, y, 5, "#bff4ff", stroke="none", opacity="0.4"))
        p.append(circle(x, y, 2, "#e8fbff", stroke="none"))
    return g(p, transform="translate(0,-30)")


def luminous_ship():
    defs = ('<defs><radialGradient id="lumship"><stop offset="0%" stop-color="#ffffff"/>'
            '<stop offset="50%" stop-color="#fff2b0"/><stop offset="100%" stop-color="#ffc94d" stop-opacity="0"/>'
            '</radialGradient></defs>')
    p = [defs, ellipse(0, 0, 250, 150, "url(#lumship)", stroke="none")]
    glow = dict(stroke="#ffd25a", sw=4)
    # its idea of a starship, drawn from a description it half heard
    p.append(path("M-160,0 C-80,-40 100,-40 170,0 C100,40 -80,40 -160,0 Z", "#fff7d6", **glow))
    for (x0, y0, x1, y1) in ((-120, -20, -170, -110), (-60, 20, -44, 70), (40, -20, 130, -100)):
        p.append(path(f"M{x0},{y0} L{x1},{y1}", "none", stroke="#ffe48a", sw=6))
        p.append(ellipse(x1, y1, 34, 10, "#fff7d6", transform=f"rotate({math.degrees(math.atan2(y1-y0, x1-x0))} {x1} {y1})", **glow))
    for x in (40, 90):                                              # windows, which are eyes
        p.append(ellipse(x, -6, 10, 13, "#7a5cff", stroke="none"))
    p.append(ellipse(130, 14, 12, 8, "#7a5cff", stroke="none"))
    for x, y, r in ((-220, -110, 9), (210, -100, 8), (220, 90, 7), (-200, 100, 8)):
        p.append(sparkle(x, y, r, "#fff2b0"))
    return g(p)


def monolith_travel():
    p = []
    for pts, c in (([(-120, 120), (-80, -110), (-20, -150), (0, -40), (-30, 120)], "#1a1428"),
                   ([(-30, 120), (0, -40), (-20, -150), (40, -120), (80, -20), (60, 120)], "#231b35"),
                   ([(60, 120), (80, -20), (40, -120), (110, -40), (120, 120)], "#2f2547")):
        p.append(poly(pts, c, stroke="#4a3d6e", sw=2))
    for i in range(3):
        for cx in (-30, 40):
            p.append(ellipse(cx, -40, 14 + i * 12, 6 + i * 4, "none", stroke="#a98bff", sw=2,
                             opacity=f"{0.8 - i*0.22:.2f}"))
    for i in range(5):                                              # the speed lines: barely
        p.append(path(f"M{-140-i*4},{-20+i*24} l-6,0", "none", stroke="#9aa3b5", sw=2))
    for x, y in ((170, -60), (190, -40), (160, 20)):                # Gubbins salvage skiffs
        p.append(rect(x, y, 18, 10, "#7b6a58", rx=3, sw=1.5))
        p.append(path(f"M{x},{y+5} L{x-30},{y+5}", "none", stroke="#ffd23f", sw=1, stroke_dasharray="3 3"))
    p.append(text(180, 70, "top speed:", 12, "#c4ccd6"))
    p.append(text(180, 86, "1 km per century", 12, "#c4ccd6"))
    return g(p)


# ------------------------------------------------------------ cards
SHIPS = [
    # key, name, owner, role, art, scale, notes
    ("kestrel", "Kestrel class", "Concord", "small explorer (your first ship)", kestrel, 1.0,
     ["Length 220 m, crew 300 + 150 civilians.", "Delta command hull, nacelles slung low."]),
    ("heron", "Heron class", "Concord", "medical and relief ship", heron, 1.0,
     ["A hospital on a long neck; relief pods", "hang from cranes like fish from a beak."]),
    ("bastion", "Bastion class", "Concord", "frontier patrol cruiser", bastion, 1.0,
     ["Chunky, armoured, shields everywhere.", "Patrols the Varn border."]),
    ("halcyon", "Halcyon class", "Concord", "science vessel", halcyon, 1.0,
     ["A thin spine through a giant sensor ring.", "Labs, dishes and escaped specimens."]),
    ("meridian", "Meridian class", "Concord", "diplomatic flagship", meridian, 0.95,
     ["A space liner: banquet decks, ballroom,", "observation dome, gold trim everywhere."]),
    ("lantern", "Starbase Lantern", "Concord", "starbase", lantern, 1.0,
     ["A lantern the size of a city. The", "busiest shops in Concord space."]),
    ("seedwing", "Seedwing", "Space Elves", "Space Elf cruiser", seedwing, 1.0,
     ["Sails billow in a breeze that cannot", "exist in space. The tea room is a teacup."]),
    ("writ", "Writ-class battle barge", "Varn", "Varn warship", writ, 1.0,
     ["A filing cabinet with engines and", "a rubber-stamp ram. Every drawer is full."]),
    ("quarry", "Quarry hauler", "Thrumm", "Thrumm mining ship", quarry, 1.0,
     ["A hollowed asteroid with engines bolted", "on. Held together right, they insist."]),
    ("dart", "Dart courier", "Kett", "Kett courier", dart, 1.0,
     ["Tiny and absurdly fast. Fits in a", "shuttle bay; delivers before you ask."]),
    ("tidepool", "Tidepool", "Oolani", "Oolani transport", tidepool, 1.0,
     ["A bubble of sea with fins. Passengers", "swim to their cabins."]),
    ("escalation", "Escalation class", "Vessari", "Vessari yacht", escalation, 1.0,
     ["Yellow crystal, cut like their hair.", "It would like to speak to your captain."]),
    ("patchwork", "Patchwork", "Gubbins", "Gubbins salvage ship", patchwork, 1.0,
     ["Five other ships, glued. Four engines,", "none matching. The door is optional."]),
    ("drift", "Drift colony", "Plooms", "Ploom living float", drift, 0.9,
     ["A living float with a pink crest sail.", "Tendrils trail for kilometres."]),
    ("luminous_ship", "\u201cShip\u201d", "Luminous", "a Luminous pretending", luminous_ship, 1.0,
     ["They need no ship. This one is trying", "to fit in. Nacelles: three, roughly."]),
    ("monolith_travel", "Monolith King, travelling", "Monolith Kings", "its own ship", monolith_travel, 0.8,
     ["They are their own ships. Gubbins", "skiffs follow them for the debris."]),
]

OWNER_COL = {"Concord": "#1f8a8a", "Space Elves": "#6f53b8", "Varn": "#c0392b", "Thrumm": "#d9822b",
             "Kett": "#2fb6a8", "Oolani": "#3d8f9e", "Vessari": "#d9a514", "Gubbins": "#7b6a58",
             "Plooms": "#ff6fb5", "Luminous": "#b35cff", "Monolith Kings": "#b35cff"}


def card(key, name, owner, role, art, scale, notes):
    p = [rect(0, 0, W, H, "#121a2e", rx=18, stroke="#00000033", sw=2)]
    random.seed(sum(map(ord, key)))
    for _ in range(80):
        p.append(circle(random.uniform(10, W - 10), random.uniform(80, 330), random.choice((0.8, 1.2, 1.8)),
                        "#ffffff", stroke="none", opacity=f"{random.uniform(0.25, 0.85):.2f}"))
    p.append(text(24, 44, name, 26, "#e9e4ff", "bold", "start"))
    wchip = 14 + 8.2 * len(owner)
    p.append(rect(24, 56, wchip, 22, OWNER_COL[owner], rx=11, stroke="none"))
    p.append(text(24 + wchip / 2, 72, owner.upper(), 12, "#ffffff", "bold"))
    p.append(text(34 + wchip, 72, role, 14, "#a9a2d6", anchor="start", font_style="italic"))
    p.append(g([art()], transform=f"translate({W/2},{215}) scale({scale})"))
    for i, line in enumerate(notes):
        p.append(text(W / 2, 356 + i * 20, line, 14, "#a9a2d6"))
    return p


def main():
    for s in SHIPS:
        open(os.path.join(HERE, f"{s[0]}.svg"), "w").write(svg_doc(W, H, card(*s)))
    cols, gap = 4, 24
    rows = math.ceil(len(SHIPS) / cols)
    sw_, sh_ = cols * W + (cols + 1) * gap, rows * H + (rows + 1) * gap + 70
    sheet = [rect(0, 0, sw_, sh_, "#0b1020", stroke="none"),
             text(gap, 50, "Project Starship: the ships (concept art, draft 1)", 34, "#e9e4ff", "bold", "start")]
    for i, s in enumerate(SHIPS):
        x = gap + (i % cols) * (W + gap)
        y = 70 + gap + (i // cols) * (H + gap)
        sheet.append(g(card(*s), transform=f"translate({x},{y})"))
    open(os.path.join(HERE, "sheet.svg"), "w").write(svg_doc(sw_, sh_, sheet))
    print(len(SHIPS), "ships")


if __name__ == "__main__":
    main()
