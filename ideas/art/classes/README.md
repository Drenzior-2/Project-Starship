# Every race in every job: concept art (draft 1)

The nine playable races (GDD "Playable races") in all ten jobs: the four civilian trades and the
six Survey Service divisions. Original designs.

![Every race in every job](sheet.png)

## How a job reads
| Job | Outfit | Accessory | Tool |
|---|---|---|---|
| Tailor | plum waistcoat, gold trim | tape measure over the shoulders | thread spool and needle |
| Bartender | black vest, white stripe | red bow tie | cocktail glass |
| Barber | pale smock, red trim | comb in the top pocket | scissors |
| Chef | white jacket | chef's hat | ladle |
| Command | teal tunic, one cuff chevron | | tablet |
| Helm | sky-blue tunic | | star-chart pad |
| Engineering | amber tunic | | wrench |
| Science | violet tunic | | scanner |
| Medical | white and green tunic | | med kit |
| Security | slate tunic | | stun baton |

Each race keeps its own features (ears and cape, horns and pauldrons, stone head, feathers, gill
frills, crystal bob, goggles and four arms, floating cap) and drops its usual prop. Kett wear the job
as a sash, Gubbins as overalls, and Plooms as a collar band under the float, holding the tool in a
tendril.

## Files
- `sheet.png`: all 90 combinations; `<race>.png`: one strip per race.
- `make_class_art.py` draws them from the race drawings in `../races/make_race_art.py` (which take
  an outfit); `render_png.js` renders the SVGs to PNG.

```
python3 make_class_art.py && node render_png.js
```
