# Races: concept art (draft 1)

Concept art for the races in [`../../game-concept/GDD.md`](../../game-concept/GDD.md) ("Races").
All designs are original; each race pokes fun at a sci-fi trope, not at any franchise's species.

![All races](sheet.png)
![Playable races to scale](lineup.png)

## Files
- `sheet.png`: every race on one sheet. One card per race: `human`, `space_elf`, `varn`, `thrumm`,
  `kett`, `oolani`, `vessari`, `gubbins`, `ploom`, `luminous`, `monolith` (`.svg` source and `.png`).
- `lineup.png`: the nine playable races side by side to scale (a human is about 1.8 m).
- `make_race_art.py`: draws every SVG from code (shapes, colours and notes live here; edit and
  re-run). `render_png.js`: renders each SVG to PNG at 2x with Chromium (Playwright).

```
python3 make_race_art.py && node render_png.js
```

## Design notes
- Crew wear the GDD's uniform: a high-collar tunic with a shoulder stripe in the division colour
  (Command teal, Helm sky blue, Engineering amber, Science violet, Medical white and green) and
  rank chevrons on the cuffs. Civilians (the Vessari designer) wear their own clothes.
- Silhouettes are kept distinct for the isometric view: tall and cape (Space Elf), wide and horned
  (Varn), square head (Thrumm), round bird (Kett), frills (Oolani), crystal spikes (Vessari),
  goggles and four arms (Gubbins), floating cap (Ploom).
- This is a style sketch, not game sprites: game art (isometric, pixel or vector) is still open.
