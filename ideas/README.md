# Ideas

Concept work for **Project Starship**: a PC game, possibly with a mobile version later.
Nothing here is decided; each folder is one idea, with its source files kept so it can be changed.

| Idea | What it is |
|---|---|
| [`game-concept/`](game-concept/GDD.md) | The game concept: a 2D isometric time-management game about life aboard a starship. Play an officer (Ensign to Captain) or a civilian (tailor, bartender, barber, chef), and change ships as you go. |
| [`art/races/`](art/races/README.md) | Concept art for humans and the ten other races: a card per race, a sheet of them all and the playable races to scale. |
| [`art/classes/`](art/classes/README.md) | Every playable race in every job: four civilian trades and six Survey Service divisions. |
| [`art/ships/`](art/ships/README.md) | Concept art for the ships: the six Concord classes and a signature ship for each race. |
| [`future-races/`](future-races/README.md) | Races proposed for later, not yet in the game: the first is a three-armed, three-legged race who carry three things at once and make great bartenders. |
| [`../prototype/`](../prototype/README.md) | The first playable prototype of the MVP: one HTML file, Engineering Ensign or Bartender, human or Space Elf, ten shifts each. |
| [`kestrel-explorer/`](kestrel-explorer/) | An original starship design (the Kestrel-class explorer) as a parametric OpenSCAD model, with 3D-printable parts and renders. The first ship every player is given. |

## Platform notes
- **PC first:** the main target.
- **Mobile maybe:** keep that in mind early, so it is cheap later: ship models with a modest
  polygon count (the Kestrel's printable meshes are far too dense for a game; it would need a
  low-poly version), UI that works with touch as well as mouse, and controls that do not need
  a keyboard.
