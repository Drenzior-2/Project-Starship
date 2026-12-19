# Ships: concept art (draft 1)

Side views, bow to the right (the Kestrel is drawn from above so its delta hull reads). All
designs are original. See the GDD's "Changing ships" and "Races" sections.

![All ships](sheet.png)

## The ships
| Card | Owner | Role |
|---|---|---|
| `kestrel` | Concord | small explorer, every player's first ship (the *Wayfarer*) |
| `heron` | Concord | medical and relief ship |
| `bastion` | Concord | frontier patrol cruiser |
| `halcyon` | Concord | science vessel |
| `meridian` | Concord | diplomatic flagship |
| `lantern` | Concord | Starbase Lantern |
| `seedwing` | Space Elves | cruiser with seed-wing sails and a teacup tea room |
| `writ` | Varn | Writ-class battle barge: a filing cabinet with a rubber-stamp ram |
| `quarry` | Thrumm | mining hauler: a hollowed asteroid with engines bolted on |
| `dart` | Kett | tiny courier |
| `tidepool` | Oolani | a bubble of sea with fins |
| `escalation` | Vessari | yellow crystal yacht shaped like their haircut |
| `patchwork` | Gubbins | five other ships, glued |
| `drift` | Plooms | a living float-colony |
| `luminous_ship` | Luminous | a Luminous pretending to be a ship |
| `monolith_travel` | Monolith Kings | they are their own ships |

## Files
`make_ship_art.py` draws every SVG (it reuses the drawing helpers in `../races/make_race_art.py`);
`render_png.js` renders them to PNG at 2x:

```
python3 make_ship_art.py && node render_png.js
```
