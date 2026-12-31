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
- **Who lives out there:** humans plus ten other races; see "Races" below.

## Races
*Decided (by the user):* the races are a **parody** of classic space-TV aliens. Ten races besides
humans: **5 minor races** (small galactic players), **3 equal races** (as strong as humans) and
**2 superior races** (far stronger, and locked in a war with each other). One of them is the
pointy-eared **Space Elves**.

**How the parody works:** each race pokes fun at a *genre trope* (the smug ancient race, the
warrior race, the godlike beings...), never at one specific franchise's species. Names, looks
and jokes are our own. A race that starts to look like a renamed copy of a famous alien gets
redesigned.

**Concept art:** [`../art/races/`](../art/races/README.md) (every race on one sheet, plus the
playable races side by side to scale).

### The galaxy at a glance
| Tier | Race | Everyone calls them | Politics | Trope they poke fun at |
|---|---|---|---|---|
| Superior | **The Luminous** | "the Glowy Ones" | at war with the Monolith Kings | the bored, godlike energy beings |
| Superior | **The Monolith Kings** | "the Rocks" | at war with the Luminous | the vast, ancient, unknowable intelligence |
| Equal | **Space Elves** (they hate the name) | Space Elves | Concord co-founders | the smug, superior, long-lived race |
| Equal | **Varn Hegemony** | the Varn | rival power | the proud warrior empire |
| Equal | **Thrumm** | Thrumm | Concord members | the gruff, hardy engineer-miners |
| Minor | **Kett** | Kett | Concord members | the fast-talking, hyperactive sidekick race |
| Minor | **Oolani** | Oolani | independent, friendly | the serene water-planet mystics |
| Minor | **Vessari** | Vessari | Concord members | the delicate, artsy, overly sensitive race |
| Minor | **Gubbins** | Gubbins | independent, sells to everyone | the junk-tech scavengers |
| Minor | **Plooms** | Plooms | independent, everyone's guests | the empath race (turned up to eleven) |

Humans sit in the middle: as strong as the three equal races, ignored by the two superior ones,
and quietly needed by the five minor ones.

### The war of the superior races
The Luminous and the Monolith Kings have been at war for about 40,000 years. Nobody, including
them, remembers how it started. The leading theory is that the Luminous told a joke, and the
Monolith Kings, who think one thought per century, are still working out whether it was an
insult. Their battles are so large that, to everyone else, they look like **weather**: gravity
storms, sudden nebulae, a moon that is now two moons. Ships plot routes around "the front" the
way sailors avoid hurricane season.

Gameplay: war weather sets the shift modifiers (lights flicker, gravity goes light, the lounge
tilts). Missions include rescuing ships caught in the crossfire, cleaning up glowing debris, and,
late in the game, a disastrous attempt to broker peace between them. (Possible endgame, open.)

### Superior races

**The Luminous** ("the Glowy Ones")
- **Look:** shapes of living light that take whatever form they think will impress you, usually
  badly (a giant glowing hand, a cloud with a face, a guess at what a human looks like with three
  elbows).
- **Joke:** they gave up their bodies millions of years ago to become beings of pure thought, and
  kept every bit of their ego. They speak in booming riddles, call other races "little ones" and
  treat ships like toys. Secretly bored out of their minds.
- **On the ship:** they never join a crew. They show up uninvited, freeze time in the lounge and
  ask the bartender what "a beverage" is. A satisfied Luminous leaves a blessing (a shift buff);
  an annoyed one turns the bar into a forest for one shift.
- **Missions:** tests of worth nobody asked for; a Luminous child who has "borrowed" the ship.

**The Monolith Kings** ("the Rocks")
- **Look:** mountain-sized black crystal shapes drifting through space; their "faces" are slow
  ripples of light across their surfaces.
- **Joke:** they are unthinkably wise and unthinkably slow. A greeting takes a week. A whole
  ship's crew can retire while waiting for one to finish a sentence. They regard the Luminous as
  "noisy".
- **On the ship:** never aboard (they would not fit). Talking to one is a special level: you keep
  the ship parked and the crew busy for a "conversation" lasting many shifts, then decode the
  one word they said.
- **Missions:** relay a message across generations; a pebble that fell off a Monolith King turns
  out to be its child.

### Equal races

**Space Elves** (their own name is 41 syllables long and changes with the season)
- **Look:** tall, graceful, pointed ears, long flowing hair, robes that somehow move in a breeze
  inside a starship. Faint shimmer.
- **Joke:** they live for about 3,000 years, so they do everything slowly and look down on
  everyone who doesn't. Elegant, ancient and insufferably polite; they compliment you in a way that
  hurts. They insist they are pure reason, then spend four hours choosing a teacup. They hate being
  called "Space Elves"; everyone calls them Space Elves.
- **Politics:** co-founders of the Concord of Worlds, and they never let anyone forget it.
- **On the ship:** excellent science officers and diplomats, terrible at anything urgent (Red
  Alert is "a suggestion"). As customers: the **barber** must not touch the ears (instant fail);
  the **tailor**'s robes must flow "correctly" (a pattern mini-game); the **chef** gets orders
  that take three shifts to finish but tip in rare herbs; the **bartender** pours wine that must
  "breathe" for exactly 200 years (a synthesiser shortcut is noticed, and judged).
- **Missions:** a Space Elf ambassador's 800th birthday; an elf ensign who is "only" 90 and is
  treated like a toddler by her family.

**Varn Hegemony** (the Varn)
- **Look:** broad, armour-plated, horned, tusked; ceremonial armour covered in rubber stamps.
- **Joke:** a proud warrior race whose honour code was written by its bureaucrats. Every battle
  needs a permit, every insult needs a form in triplicate, and a duel can be lost on a technicality.
  They are fearsome, loud and very, very thorough.
- **Politics:** rivals of the Concord. Their border is the frontier of the Bastion-class patrols.
- **On the ship:** visiting inspectors, defectors, exchange officers (there is a Varn exchange
  officer who files a complaint about everything, all of which turn out to be valid). As
  customers: the **chef** serves food that must be "properly declared"; the **bartender** must
  stamp each drink; the **barber** trims horns; the **tailor** sews stamp-pockets into armour.
- **Missions:** a Varn inspection (the MVP mission); a war almost started by a missing form.

**Thrumm**
- **Look:** short, stout, stone-grey skin with mineral flecks; they rumble rather than speak (the
  game shows subtitles that are clearly shortened).
- **Joke:** gruff, stubborn and practical. Every Thrumm is an engineer, a miner or both, and they
  all think the ship is held together wrong. They talk to machines, and the machines seem to agree.
- **Politics:** Concord members; they built half its shipyards and remind people at every meal.
- **On the ship:** the best engineers, the worst patients. As customers: heavy food served slowly
  (fast service is rude); drinks with gravel; the **barber** uses a chisel.
- **Missions:** a Thrumm family reunion in the engine room; a mining colony on strike.

### Minor races

**Kett**
- **Look:** small, brightly feathered, beaked, always moving.
- **Joke:** they live fast (about 30 years) and talk faster. They finish your sentences, then
  their own, then start the next topic. Excellent traders, couriers and gossips.
- **On the ship:** quartermasters, messengers, deck crew. Impatient customers: short timers, big
  tips. The **barber** does feather preening; the **tailor** makes outfits with wing slits.

**Oolani**
- **Look:** amphibious, smooth blue-green skin, gill frills, large calm eyes.
- **Joke:** serene water-planet mystics whose ancient wisdom mostly concerns humidity. Every
  answer is "flow like the tide", including to engineering questions.
- **On the ship:** medics, navigators (they feel currents in space). As customers: they need their
  seats wet, their drinks wetter and the lounge humid (a room-wide humidity dial).

**Vessari**
- **Look:** tall, slender, translucent skin, yellow crystal "hair" that rings softly when they
  move. It grows in the classic "can I speak to the manager" cut: a short stacked bob, short at the
  back (it stops at ear level), with long front pieces on both sides that curve in to a point at
  the jaw, a side-swept fringe and a small piecey flick on the crown.
- **Joke:** artists and critics, all of them. Wildly sensitive: a sharp word cracks their hair, a
  compliment makes it chime. They write a review of everything, including their own birth.
- **On the ship:** doctors, musicians, designers (Dr. Pell Ashvari is Vessari). As customers:
  the **barber** tunes their hair with a tuning fork; a bad meal earns a public review that
  lowers the shop's reputation.

**Gubbins**
- **Look:** small, round-eyed, four-armed, wearing more bolted-on gadgets than clothes.
- **Joke:** scavengers who are extremely proud of technology that does not work. Their ships are
  other people's ships glued together. "Upgrade" is their word for "hit it with a wrench".
- **Politics:** independent; they sell spare parts to both sides of every conflict, including the
  superior races' war (they collect the debris).
- **On the ship:** the junk trader on the promenade; stowaways in the cargo bay. Engineering shifts
  can buy cheap Gubbins parts that sometimes work brilliantly and sometimes catch fire.

**Plooms**
- **Look:** floating, soft, mushroom-cap and jellyfish shapes in sea-float colours: a translucent
  blue-violet float with a crinkled pink crest, long deep-blue tendrils dotted with pink stinging
  beads (harmless, mostly), trailing glowing spores.
- **Joke:** empaths so strong that their feelings are contagious. A happy Ploom makes the whole room
  happy; a sad one makes a Varn inspector weep into his forms.
- **On the ship:** counsellors and welcome committees. As customers they are a **mood amplifier**:
  serve a Ploom well and every customer in the room gets more patient; serve one badly and the room
  turns. Also why the air filters need cleaning after every party.

### Races in gameplay (summary)
- **Customers:** each race has its own patience, tips and special requests in each trade.
- **Crew:** each race leans to some divisions (Space Elves to Science, Thrumm to Engineering...),
  and NPC helpers of a race carry its quirks.

### Playable races
*Decided (by the user):* the player can be any of the other races, not only human. Each race
plays differently: a perk, a drawback and a few race-only moments. Nine are playable: humans, the
three equal races and the five minor races. The two superior races are not (a Luminous ensign
would just rewrite the shift; maybe a secret joke unlock later).

| Race | Perk | Drawback | Plays like |
|---|---|---|---|
| **Human** | no weak spots; every NPC treats you neutrally | no special trick | the balanced default |
| **Space Elf** | precision: perfect-quality tasks score double | moves and works slowly; urgent timers hurt | slow, careful, high scores |
| **Varn** | officials and inspectors obey you; alerts don't scare you | every shift starts with paperwork tasks | order and forms |
| **Thrumm** | repairs and heavy lifting are fast; machines break less near you | rushing customers or patients upsets them | strong engineer, bad at haste |
| **Kett** | fastest mover; long combo chains | tasks lose quality if you rush them all; chatty NPCs stop you | speedrunner chaos |
| **Oolani** | calm aura: customers near you wait longer | needs to "hydrate" (a water station visit every so often) | steady and patient |
| **Vessari** | style: beautiful work earns extra reputation and tips | criticism cracks your hair (a mood meter that slows you) | artist, high risk, high reward |
| **Gubbins** | can rig a broken station to work (sometimes) and has four arms (carry four items) | rigged things may catch fire | improviser |
| **Ploom** | your mood spreads: a happy Ploom calms the whole room | a bad moment spreads too; floats, so cannot use some stations | mood manager |

- **Race meets career** (concept art: [`../art/classes/`](../art/classes/README.md)): every race can take every career; the perks make some pairings easy
  (Thrumm engineer) and some a challenge (Space Elf on Red Alert, Kett tailor). Some NPC lines and
  side missions depend on your race (a Varn officer gets asked to stamp things; a Space Elf ensign
  gets visited by an 800-year-old aunt).
- **Character creation:** pick race, then career, then looks (colours, hair or crest or feathers,
  uniform cut). Each race gets its own walk and idle animations in the isometric view.
- **MVP:** humans plus one other race (Space Elves are the obvious pick) to prove the perk system.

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

**Ship classes (first ideas, all original designs; concept art in
[`../art/ships/`](../art/ships/README.md), which also has a ship for each race):**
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
  The prototype has synthesised stand-ins (2026-12-29): a calm menu theme, a lounge-jazz loop, a synth loop for engineering that speeds up on alerts, room ambience and effects for every event, with Music, Effects and Ambience volume controls.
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
Ensign and Bartender, playable as a human or a Space Elf, 10 shifts each, one 3-shift mission where they meet (a Varn inspection
that needs both a tidy engine room and a perfect drink). Stars, a promotion to Lieutenant (j.g.)
and one shop upgrade. PC build only; touch-friendly UI.

**Prototype built (2026-12-29):** [`prototype/web/index.html`](../../prototype/README.md) is a browser prototype of this MVP (plain HTML and JavaScript, so it runs on PC and phone without choosing an engine). It has both careers, both races, ten shifts each, three stars a shift, Yellow and Red Alerts, the first promotion and three lounge upgrades. The 3-shift Varn inspection mission was added later the same day (see below), so the whole MVP list is now in the prototype.

**Added after the first play (2026-12-29, the user's requests):** a shift that brings something new opens with it and explains it (the bridge call in shift 2); the player starts in plain view; promotions are spelled out with rank pips and get their own ceremony window; and an RPG layer: XP and levels per career, skill points (1 a level, 2 a promotion) for Agility, Dexterity, Composure, Flair, Grip and Savvy. The ranks and numbers are in `prototype/README.md`; all are first guesses.

**Bar redone around replicators (2026-12-29, the user's design):** there are no separate drink stations. Every drink comes from a replicator, and dirty dishes go back into one. A replicator needs either a recipe (the order taken at the table) or dishes to deal with; it materialises or dematerialises the thing in a sparkle of light in the thing's shape. Only one replicator works on the first bar shift; as demand grows more come online, each repaired by engineering (Chief Teel) during the bar shift before it is needed. Engineering shift 7 ("Replicator duty") is that repair from the engineer's side: a checklist of repair steps in the lounge while the working replicators glitch and the bridge calls. Its numbers are first guesses, checked only by a bot.

**Waiting line (2026-12-29, the user's design):** when the tables are full, patrons queue by the door. Their wait timer runs at half the speed of every other timer; one who waits too long storms off, and two storm-offs end the shift.

**Parties (2026-12-30, the user's design):** customers come in groups of 1, 2 or 4 and tables seat 1, 2 or 4; early shifts only have groups of 1 or 2. In the prototype a party takes the smallest table that fits, orders on one ticket and is served on one tray.

**All nine races playable, and real character art (2026-12-31):** the prototype now lets you play every race in the "Playable races" table, each perk and drawback turned into a game rule (see `prototype/README.md`; the numbers are my proposals). Characters are sprites cut from the concept art rather than placeholder shapes.

**The Varn Inspection mission (built 2026-12-29; details are my proposals):** three linked shifts for each career, unlocked by a star on shift 6. Assessor Vrask, a Varn inspector, visits checkpoints announced a few seconds ahead; a fault or mess there is a demerit, a clean one is approved; too many demerits fails the inspection and ends the shift; a spotless inspection is the third star. The careers meet in the finale: the engineer must keep the lounge feed powered so the bartender's replicators work, and the bartender works through engineering's brownouts to serve the Assessor a perfect drink. Open: whether one player should be able to play both halves of the finale, and what the treaty unlocks.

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
