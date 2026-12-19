# Kestrel-class explorer

An original starship design: a delta-wing command hull riding low on a long spine, a deflector
ring on the bow, a swept tail fin, and two nacelles slung below on angled struts.

![Kestrel, three-quarter view](renders/view_iso.png)
![Kestrel, from the front](renders/view_front.png)

## Files
- `kestrel.scad`: the parametric model (OpenSCAD). Set `part` at the top to `"assembled"`,
  `"plate"` (every printable part laid out) or one part's name to export it.
- `stl/`: the printable parts, exported from `kestrel.scad`. Each is a closed mesh lying flat on z = 0.
- `renders/`: preview images of the assembled ship (iso, side, top, front).

## Printing
About 220 mm long at scale 1 (scale in the slicer; below about 60% the 3 mm struts get fragile).
No supports: every part is split so it prints on a flat cut face.

| Part | Print | Size (mm) |
|---|---|---|
| `command_top`, `command_bottom` | 1 each | 111 x 100 |
| `body_left`, `body_right` | 1 each | 168 x 36 |
| `nacelle_top`, `nacelle_bottom` | 2 each (mirror one of each in the slicer) | 111 x 17 |
| `strut` | 2 | 44 x 28 |

Assembly: cut 8 pins of 1.75 mm filament about 10 mm long; pin and glue the halves (body,
command hull, each nacelle); plug the struts into their slots (0.25 mm clearance per side,
`clear` in the source); push the fairing's peg into the socket under the command hull.

Status: exported and checked (closed meshes, flat bases); not yet sliced or printed.

## As a game asset
The printable meshes are dense (about 1 MB per part). For the game, export a low-poly version
(lower `$fn`, merge the halves) or rebuild it in a modelling tool; the proportions in
`kestrel.scad` are the reference.
