# Project Starship: game concept (draft 1)

**Status:** idea stage. Everything here is a proposal unless marked *Decided*. Working title:
**Deck Shift** (placeholder).

## Pitch
A 2D isometric **time-management game** about the people who live and work aboard a deep-space
explorer. You pick a life on board, **officer** or **civilian**, and play it one shift at a time:
juggling tasks against the clock, keeping the crew happy and earning your way up.

Tone: optimistic, curious exploration with warm character comedy. Think the episodic,
"strange new thing every week" feel of late-20th-century space TV, plus the lower-decks view
of the people who keep the ship running. Earnest when it matters, funny most of the time.

*Decided (by the user):* PC first, a mobile version possibly later. Officers start at the bottom
rank and rise to captain; civilians run a trade on board (tailor, bartender, barber, chef...).

## Originality rule (applies to everything)
The game is **inspired by** classic space-exploration TV, never a copy of it. No names, species,
ships, insignia, uniforms, sounds, catchphrases or characters from any existing franchise.
Generic real-world things are fine: naval ranks, the idea of a starship, warp-style travel as
a concept, divisions such as engineering and medical. When in doubt, invent our own.

## Setting
- **The first ship:** every player starts aboard the *Wayfarer*, a **Kestrel-class explorer**
  (see `../kestrel-explorer/`): delta-wing command hull, long spine, two slung nacelles. Crew of
  about 300 officers plus about 150 civilians and families. *Decided (by the user):* the player
  can change ships later (see "Changing ships").
- **Who runs it:** the **Survey Service** of the **Concord of Worlds**, a peaceful alliance that
  sends ships out to chart, make contact and help.
- **Out there:** independent colonies, odd anomalies, traders, and one prickly rival power, the
  **Varn Hegemony** (proud, bureaucratic, honour-bound to paperwork).
- **Crew species (first ideas):**
  | Species | Look | Gameplay hook |
  |---|---|---|
  | Humans | as you'd expect | the baseline |
  | **Vessari** | tall, slender, crystal "hair" that rings softly | barbers need a tuning fork, not scissors |
  | **Thrumm** | stout, stone-grey, speak in rumbles | love heavy food, hate fast service |
  | **Oolani** | amphibious, gill frills | need their drinks wet *and* their seats wet |
  | **Kett** | small, feathered, very fast talkers | impatient customers; short timers, big tips |

## Choosing a life
At the start you pick **Officer** or **Civilian**. A save holds one character, and you can
keep several saves.

### Officer track
- **Divisions** (pick one at the start, branch later): Command, Helm, Engineering, Science,
  Medical, Security. Each division has its own shift types and deck area.
- **Ranks:** Ensign → Lieutenant (j.g.) → Lieutenant → Lieutenant Commander → Commander → Captain.
- **Promotion:** each rank needs a number of **service stars** from shifts plus one **promotion
  mission** (a hand-made story level). Top scores give more stars, so good play promotes faster.
- **What changes with rank:** you hand tasks to junior crew (NPC helpers you direct), your shift
  areas grow (one room → a whole deck → the bridge), and you make the calls in missions.
  As Captain you manage the whole ship: send officers to tasks, set priorities, choose missions.
- **Uniforms:** our own look. High-collar tunics with a shoulder stripe in the division colour:
  Command teal, Helm sky blue, Engineering amber, Science violet, Medical white and green,
  Security slate. Rank shows as chevrons on the cuff.

### Civilian track
- **Trades:** Tailor, Bartender, Barber, Chef to start; later perhaps Botanist (the arboretum),
  Teacher, Shopkeeper, Holo-theatre host.
- **Progress:** Apprentice → Journeyman → Owner (your own shop on the Promenade deck) →
  Ship's Finest. You earn **credits** and **reputation**; spend them on upgrades (more stations,
  faster tools, décor that calms customers) and hire NPC help.
- **Trade flavour:**
  - **Bartender** at the observation lounge: mix drinks from tap and bottle stations; every
    species wants something odd; keep the room's mood up; listen for gossip (it unlocks side jobs).
  - **Chef:** the food synthesiser is fast but bland; real cooking is slow but scores higher.
    Choose per order. Plan for the Captain's dinner with a visiting ambassador.
  - **Tailor:** fit new uniforms after promotions, repair torn away-team gear, design formal wear
    for a diplomatic ball (a pattern mini-game).
  - **Barber:** crystal hair, feathers, gill frills, the occasional sentient wig.

### How the two lives meet
The ship is one shared world. A civilian's good day helps the officers: a great meal or a
calm lounge gives crew a **morale** buff that makes their tasks faster. An officer's good
day protects the civilians: power stays on, the shields hold, the shops stay open. NPCs from
the other track appear as customers, colleagues and friends. Later idea: two-player co-op,
one officer and one civilian on the same ship.

## Changing ships
*Decided (by the user):* the player is not tied to one ship. The Kestrel-class *Wayfarer* is the
first ship, and you can move to others as your career grows. Each ship class has its own deck
layouts, crew, species mix, mission types and music, so a move feels like a new season.

- **Officers:** transfers come as offers, often with a promotion ("Lieutenant, the *Halcyon* needs
  a chief of science"). You can accept, decline, or request a posting. Reaching **Captain** means
  getting **your own command**: you are given a ship, or pick one from those you have unlocked.
- **Civilians:** you can move your business to a ship (or starbase) with more passengers and a
  bigger promenade. Your reputation comes with you; you choose which upgrades to pack and which
  to sell. A famous chef can be invited aboard a flagship.
- **What carries over:** rank or reputation, skills, cosmetic unlocks, some friends (NPCs can
  transfer with you, or write to you from your old ship).
- **What stays behind:** the shop fittings and the room layout. Each ship's rooms are its own.
- **Returning:** you can visit or go back to old ships; they change while you are away.

**Ship classes (first ideas, all original designs, to be drawn):**
| Class | Role | Feels like | Unlocks around |
|---|---|---|---|
| **Kestrel** | small explorer | close-knit crew, odd anomalies, first contacts | start |
| **Heron** | medical and relief ship | triage, colonies in trouble, refugees as passengers | Lieutenant / Journeyman |
| **Bastion** | frontier patrol cruiser | the Varn border, inspections, alerts | Lieutenant Commander |
| **Halcyon** | science vessel | labs, specimen chaos, long quiet runs then surprises | Lieutenant Commander |
| **Meridian** | diplomatic flagship | ambassadors, banquets, formal wear, big promenade | Commander / Owner |
| **Starbase Lantern** | a station, not a ship | busiest shops, ships coming and going | civilians at Owner |

## Core loop
1. **Shift briefing:** a short scene sets today's goal (e.g. "Keep the warp core stable during
   the nebula transit").
2. **The shift (2-5 minutes):** an isometric room or deck. Tasks pop up with patience timers.
   You walk to stations, do the task (tap or click, sometimes a quick mini-game), and chain
   them. Doing the same kind of task back to back builds a **combo**. Things go wrong on a
   schedule and at random (power spikes, a rush of customers, an alert).
3. **Alert events:** at **Yellow Alert** timers speed up. At **Red Alert** some stations go dark
   and new urgent tasks appear. Officers fix the ship; civilians keep people calm (a scared
   customer leaves without paying).
4. **Score:** up to **3 stars** a shift for the goal, the speed and the satisfaction. Stars feed
   rank (officers) or reputation (civilians).
5. **Between shifts:** upgrades, the ship's news board, talking to friends, choosing the next
   shift or mission.

**Missions** are short chains of shifts with a story, such as first contact, a plague on a colony
or a Varn inspection. They usually end in a special level: an away team on a planet, a bridge
standoff, or catering the peace talks.

### Example shifts
- **Ensign, Engineering:** reroute power as systems ask for it, patch leaking conduits before
  they blow, answer the bridge's calls. The quality of the repair matters, not only the speed.
- **Ensign, Science:** run scans and sort samples. A lab creature escapes mid-shift.
- **Lieutenant, Medical:** triage after an away mission; patients have species-specific needs.
- **Bartender:** a Thrumm wants it slow, a Kett wants it *now*, and the Captain wants a quiet
  word in the corner booth.

## Characters (first ideas, all original)
- **Captain Imara Osei-Lund:** calm, dry wit, likes the chef's soup too much.
- **Chief Engineer Brannoch Teel (Thrumm):** talks to the engine and calls it "she".
- **Dr. Pell Ashvari (Vessari):** chief medical officer; her hair chimes when she's annoyed.
- **Quartermaster Dovi (Kett):** runs supplies; always three steps ahead and two sentences behind.
- **Rook:** the lounge's old robot barback, stubbornly polite.

## Look and sound
- **Isometric 2D**, pixel art or clean vector (open). Rooms as cut-away dioramas you can rotate
  through 4 views if the budget allows.
- **Retro-future palette:** warm oranges, teals, soft beige panels and round-cornered consoles,
  chunky blinking buttons. Our own shapes and icons, no franchise look-alikes.
- **Music:** hopeful orchestral-synth themes; a lounge jazz track; tense alert loops.
- **The ship's emblem:** the Concord's mark is a ring of five stars around a compass needle
  (draft).

## PC and mobile
- **Controls:** click/tap to move and act. Everything works with one pointer; keyboard
  shortcuts on PC are optional extras. That makes the mobile port mostly UI scaling.
- **Session length:** shifts of 2-5 minutes suit both.
- **Screens:** landscape. UI built for touch targets (at least ~9 mm) from the start.
- **Performance:** low-poly or sprite assets only. The Kestrel STL is a print model, not a game asset.
- **Business model:** open. A premium PC release first is the simplest choice; mobile could be
  premium or a free demo with a one-off unlock. Avoid energy timers, which fight the core loop.

## Tech (proposal)
**Godot 4** (2D, free, built-in isometric TileMap, exports to Windows/macOS/Linux and
Android/iOS from one project, and scripts in GDScript or C#). Alternatives: Unity (more mobile
tooling, licence cost and terms) or a custom engine (not worth it for this).

## First playable (MVP)
Aboard the Kestrel only (ship changes come after the MVP). One deck (the observation lounge plus one engineering room), **two careers**: Engineering
Ensign and Bartender, 10 shifts each, one 3-shift mission where they meet (a Varn inspection
that needs both a tidy engine room and a perfect drink). Stars, a promotion to Lieutenant (j.g.)
and one shop upgrade. PC build only; touch-friendly UI.

## Open questions for the user
1. Working title: keep "Deck Shift", or something else?
2. Art: pixel art or clean vector/painted?
3. Engine: Godot (recommended), Unity, or something else?
4. Is there a story arc across the whole game (a "five-year voyage" ending), or is it endless?
5. Can a player switch careers (e.g. a bartender who joins the Service)?
6. How comedic? Mostly light with serious missions, or full comedy?
7. Fail states: can a shift be failed outright, or only scored low?
8. Ship changes: is the first transfer the player's choice, or a story moment (the *Wayfarer*
   is decommissioned, damaged, or sent somewhere you cannot follow)?
