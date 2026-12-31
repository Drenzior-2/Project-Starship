#!/usr/bin/env python3
"""Game sprites for the Deck Shift prototype, cut from the concept art.

Reuses the figure drawings in ideas/art (races/make_race_art.py and classes/make_class_art.py)
and writes one transparent SVG per figure into ../sprites/:
  <race>_bar.svg   in the bartender's outfit (bowtie, cocktail glass)
  <race>_eng.svg   in the engineering uniform (wrench)
  <race>_civ.svg   in a casual outfit, for customers (no props)
  varn_insp.svg    Assessor Vrask, the Varn inspector, with a tablet
Every file shares one viewBox with the feet at y = 0, so all figures are drawn to the same scale.

    python3 make_sprites.py
"""
import os
import sys
from types import SimpleNamespace as NS

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(HERE, "..", "..", "..", "ideas", "art")
sys.path.insert(0, os.path.join(ART, "races"))
sys.path.insert(0, os.path.join(ART, "classes"))
import make_class_art as C  # noqa: E402
from make_race_art import g  # noqa: E402

OUT = os.path.join(HERE, "..", "sprites")
VIEW = (-150, -540, 300, 570)          # x, y, w, h: shared by every sprite
GAME_KEY = {"space_elf": "elf"}         # the game calls the Space Elves "elf"

# casual clothes for customers: (tunic, stripe), trousers
CASUAL = {
    "human": (("#3d6b8a", "#f2c14e"), "#2b3344"),
    "space_elf": (("#4b3a7a", "#e0b84c"), "#2b2240"),
    "varn": (("#6b4a2a", "#c0392b"), "#3a2a1a"),
    "thrumm": (("#5a6b4a", "#c9a24a"), "#33402a"),
    "kett": (("#2fb6a8", "#ffd23f"), "#1f5a56"),
    "oolani": (("#2f6f7a", "#9fe6d8"), "#1f3f46"),
    "vessari": (("#24364a", "#ff7a59"), "#18222e"),
    "gubbins": (("#8a6b3a", "#e0a94a"), "#4a3a22"),
    "ploom": (("#7a4fd6", "#ff6fb5"), "#3d2a7a"),
}


def svg(children):
    x, y, w, h = VIEW
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{x} {y} {w} {h}">'
            + "".join(children) + "</svg>\n")


def job(key):
    return next(j for j in C.JOBS if j[0] == key)


def write(name, content):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(content)


def main():
    os.makedirs(OUT, exist_ok=True)
    meta = []
    for race in C.RACES:
        rkey, _, draw, (hx, hy), neck, top = race
        key = GAME_KEY.get(rkey, rkey)
        write(f"{key}_bar.svg", svg([C.figure(race, job("bartender"))]))
        write(f"{key}_eng.svg", svg([C.figure(race, job("engineering"))]))
        tunic, pants = CASUAL[rkey]
        write(f"{key}_civ.svg", svg([g([draw(NS(tunic=tunic, pants=pants, cuff=0))])]))
        meta.append(f'{key}: {{ neck: {neck}, top: {top}, hand: [{hx}, {hy}] }}')
    varn = next(r for r in C.RACES if r[0] == "varn")
    insp = ("inspector", "Inspector", "off", ("#7a2f2f", "#ffd23f"), "#3a2020", 1, None, "padd")
    write("varn_insp.svg", svg([C.figure(varn, insp)]))
    print("const SPRITE_META = { " + ", ".join(meta) + " };")
    print("wrote", len(os.listdir(OUT)), "files to", os.path.normpath(OUT))


if __name__ == "__main__":
    main()
