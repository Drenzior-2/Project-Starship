#!/usr/bin/env python3
"""Concept art: every playable race in every job (4 civilian trades, 6 Survey Service
divisions). Original designs; reuses the race drawings in ../races/make_race_art.py, which
take an outfit and drop their own props.

Writes sheet.svg (9 races x 10 jobs) and one row per race (<race>.svg) into this folder.
Render with render_png.js:

    python3 make_class_art.py && node render_png.js
"""
import os
import sys
from types import SimpleNamespace as NS

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "races"))
import make_race_art as R  # noqa: E402
from make_race_art import OL, circle, ellipse, g, path, poly, rect, svg_doc, text  # noqa: E402

OFFICER_PANTS = "#383349"
JOBS = [
    # key, label, group, tunic, pants, cuff, accessory, prop
    ("tailor", "Tailor", "civ", ("#6b4a6e", "#e0b84c"), "#3a3040", 0, "tape", "spool"),
    ("bartender", "Bartender", "civ", ("#2b2b33", "#f4f4f0"), "#22222a", 0, "bowtie", "glass"),
    ("barber", "Barber", "civ", ("#dfe8f0", "#c0392b"), "#3a4250", 0, "comb", "scissors"),
    ("chef", "Chef", "civ", ("#f6f6f2", "#bcbcb4"), "#5a5a60", 0, "chefhat", "ladle"),
    ("command", "Command", "off", R.COMMAND, OFFICER_PANTS, 1, None, "padd"),
    ("helm", "Helm", "off", R.HELM, OFFICER_PANTS, 1, None, "navpad"),
    ("engineering", "Engineering", "off", R.ENGINEERING, OFFICER_PANTS, 1, None, "wrench"),
    ("science", "Science", "off", R.SCIENCE, OFFICER_PANTS, 1, None, "scanner"),
    ("medical", "Medical", "off", R.MEDICAL, OFFICER_PANTS, 1, None, "medkit"),
    ("security", "Security", "off", R.SECURITY, OFFICER_PANTS, 1, None, "baton"),
]

# race: drawing, (hand x, hand y), neck y, head top y
RACES = [
    ("human", "Humans", R.human, (54, -194), -336, -428),
    ("space_elf", "Space Elves", R.space_elf, (45, -194), -336, -432),
    ("varn", "Varn", R.varn, (71, -194), -340, -420),
    ("thrumm", "Thrumm", R.thrumm, (67, -194), -344, -448),
    ("kett", "Kett", R.kett, (74, -82), -168, -232),
    ("oolani", "Oolani", R.oolani, (51, -194), -336, -428),
    ("vessari", "Vessari", R.vessari, (43, -194), -336, -456),
    ("gubbins", "Gubbins", R.gubbins, (92, -152), -150, -228),
    ("ploom", "Plooms", R.ploom, (78, -186), -236, -410),
]


# ------------------------------------------------------------ props (held at the hand)
def prop(kind, x, y):
    p = []
    if kind == "spool":          # thread spool and a needle
        p.append(rect(x - 10, y - 30, 20, 6, "#c9a66b", rx=2, sw=2))
        p.append(rect(x - 7, y - 24, 14, 18, "#e84a5f", sw=2))
        p.append(rect(x - 10, y - 6, 20, 6, "#c9a66b", rx=2, sw=2))
        p.append(path(f"M{x+12},{y-34} L{x+26},{y-6}", "none", stroke="#c4ccd6", sw=2.5))
    elif kind == "glass":        # cocktail glass with an olive
        p.append(path(f"M{x-16},{y-40} L{x+16},{y-40} L{x},{y-20} Z", "#bfe8f5"))
        p.append(path(f"M{x},{y-20} L{x},{y-4} M{x-9},{y-4} L{x+9},{y-4}", "none", sw=3))
        p.append(circle(x + 4, y - 32, 4, "#8bbf4a", sw=1.5))
    elif kind == "scissors":
        p.append(path(f"M{x-4},{y-6} L{x+14},{y-44} M{x+6},{y-6} L{x-8},{y-44}", "none",
                      stroke="#c4ccd6", sw=4))
        p.append(circle(x - 6, y - 2, 6, "none", stroke="#c0392b", sw=3))
        p.append(circle(x + 8, y - 2, 6, "none", stroke="#c0392b", sw=3))
    elif kind == "ladle":
        p.append(path(f"M{x},{y} L{x+6},{y-52}", "none", stroke="#9aa3ad", sw=4))
        p.append(path(f"M{x-6},{y-4} Q{x},{y+12} {x+10},{y-2} Z", "#9aa3ad", sw=2))
    elif kind == "padd":         # command tablet
        p.append(rect(x - 12, y - 40, 24, 34, "#2b3344", rx=3))
        p.append(rect(x - 8, y - 36, 16, 22, "#7fe0d6", sw=1.5))
    elif kind == "navpad":       # star chart with a compass star
        p.append(rect(x - 14, y - 40, 28, 34, "#2b3344", rx=3))
        p.append(poly([(x, y - 34), (x + 3, y - 25), (x + 10, y - 23), (x + 3, y - 20), (x, y - 12),
                       (x - 3, y - 20), (x - 10, y - 23), (x - 3, y - 25)], "#a9dcff", sw=1.5))
    elif kind == "wrench":
        p.append(rect(x - 4, y - 50, 8, 54, "#9aa3ad", rx=4, sw=2))
        p.append(path(f"M{x-10},{y-56} Q{x},{y-70} {x+10},{y-56} L{x+5},{y-48} L{x},{y-54} L{x-5},{y-48} Z",
                      "#9aa3ad", sw=2))
    elif kind == "scanner":
        p.append(rect(x - 10, y - 38, 20, 34, "#3a3157", rx=4))
        p.append(rect(x - 6, y - 34, 12, 12, "#c3b0f5", sw=1.5))
        p.append(path(f"M{x+6},{y-38} L{x+10},{y-52}", "none", sw=2.5))
        p.append(circle(x + 10, y - 54, 3, "#ff6fb5", sw=1.5))
    elif kind == "medkit":
        p.append(rect(x - 16, y - 30, 32, 26, "#eef2ec", rx=4))
        p.append(path(f"M{x-10},{y-17} l6,0 l3,-6 l4,12 l3,-6 l6,0", "none", stroke="#3fae6b", sw=2.5))
        p.append(path(f"M{x-6},{y-30} Q{x},{y-38} {x+6},{y-30}", "none", sw=2.5))
    elif kind == "baton":
        p.append(path(f"M{x},{y+4} L{x+4},{y-52}", "none", stroke="#56606e", sw=7))
        p.append(circle(x + 4, y - 56, 6, "#7fe0ff", sw=2))
        p.append(circle(x + 4, y - 56, 11, "#7fe0ff", stroke="none", opacity="0.3"))
    return p


def accessory(kind, neck, top):
    p = []
    if kind == "tape":           # tape measure over the shoulders
        for sx, ln in ((-1, 70), (1, 96)):
            p.append(path(f"M{sx*10},{neck} L{sx*16},{neck+ln}", "none", stroke="#ffd23f", sw=7))
            for i in range(5):
                y = neck + 10 + i * ln / 6
                p.append(path(f"M{sx*12 - 3},{y} L{sx*12 + 3},{y}", "none", stroke=OL, sw=1.2))
    elif kind == "bowtie":
        p.append(poly([(0, neck + 4), (-14, neck - 4), (-14, neck + 12)], "#c0392b", sw=2))
        p.append(poly([(0, neck + 4), (14, neck - 4), (14, neck + 12)], "#c0392b", sw=2))
        p.append(circle(0, neck + 4, 3.5, "#8a2a20", sw=1.5))
    elif kind == "comb":
        p.append(rect(-26, neck + 30, 18, 6, "#2b2233", rx=2, sw=1.5))
        for i in range(4):
            p.append(path(f"M{-24+i*4},{neck+36} l0,5", "none", sw=1.5))
    elif kind == "chefhat":
        p.append(rect(-20, top - 10, 40, 14, "#ffffff", rx=3))
        for dx, r in ((-14, 12), (0, 15), (14, 12)):
            p.append(circle(dx, top - 20, r, "#ffffff"))
        p.append(rect(-19, top - 14, 38, 8, "#ffffff", stroke="none"))
    return p


def figure(race, job):
    rkey, _, draw, (hx, hy), neck, top = race
    jkey, _, _, tunic, pants, cuff, acc, prp = job
    o = NS(tunic=tunic, pants=pants, cuff=cuff)
    p = [draw(o)]
    if rkey == "ploom":          # a tendril reaches out to hold the tool
        p.append(path(f"M40,-248 C70,-240 80,-220 {hx},{hy}", "none", stroke="#7a4fd6", sw=7))
        p.append(path(f"M40,-248 C60,-226 74,-210 {hx},{hy}", "none", stroke=tunic[0], sw=5))
    if acc:
        p += accessory(acc, neck, top)
    p += prop(prp, hx, hy)
    return g(p)


# ------------------------------------------------------------ layout
CW, CH, LW, TOP = 190, 270, 150, 120
SCALE = 0.5
GROUP_COL = {"civ": "#c9862f", "off": "#1f8a8a"}


def header(x0):
    p = []
    civ = [j for j in JOBS if j[2] == "civ"]
    p.append(rect(x0, 56, CW * len(civ) - 8, 24, GROUP_COL["civ"], rx=12, stroke="none"))
    p.append(text(x0 + (CW * len(civ) - 8) / 2, 73, "CIVILIAN TRADES", 14, "#ffffff", "bold"))
    xo = x0 + CW * len(civ)
    no = len(JOBS) - len(civ)
    p.append(rect(xo, 56, CW * no - 8, 24, GROUP_COL["off"], rx=12, stroke="none"))
    p.append(text(xo + (CW * no - 8) / 2, 73, "SURVEY SERVICE OFFICERS", 14, "#ffffff", "bold"))
    for i, j in enumerate(JOBS):
        p.append(text(x0 + i * CW + CW / 2 - 4, 106, j[1], 17, OL, "bold"))
    return p


def row(y, race):
    p = [text(20, y + CH / 2, race[1], 18, OL, "bold", "start")]
    for i, job in enumerate(JOBS):
        x = LW + i * CW
        p.append(rect(x, y + 4, CW - 8, CH - 8, "#f6efe2", rx=12, stroke="#e0d4bd", sw=1.5))
        p.append(ellipse(x + CW / 2 - 4, y + CH - 28, 44, 6, "#00000018", stroke="none"))
        p.append(g([figure(race, job)], transform=f"translate({x + CW/2 - 4},{y + CH - 28}) scale({SCALE})"))
    return p


def main():
    width = LW + CW * len(JOBS) + 12
    sheet = [rect(0, 0, width, TOP + CH * len(RACES) + 20, "#e9dfcc", stroke="none"),
             text(20, 40, "Project Starship: every race in every job (concept art, draft 1)", 30, OL, "bold", "start")]
    sheet += header(LW)
    for k, race in enumerate(RACES):
        sheet += row(TOP + k * CH, race)
    open(os.path.join(HERE, "sheet.svg"), "w").write(svg_doc(width, TOP + CH * len(RACES) + 20, sheet))
    for race in RACES:        # one strip per race
        strip = [rect(0, 0, width, TOP + CH + 20, "#e9dfcc", stroke="none"),
                 text(20, 40, f"{race[1]}: every job", 30, OL, "bold", "start")]
        strip += header(LW) + row(TOP, race)
        open(os.path.join(HERE, f"{race[0]}.svg"), "w").write(svg_doc(width, TOP + CH + 20, strip))
    print(len(RACES) * len(JOBS), "figures")


if __name__ == "__main__":
    main()
