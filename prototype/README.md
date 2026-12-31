# Prototype

`web/index.html` is the first playable build of the GDD MVP. It is one HTML file with no build step: open it in a browser (PC or phone).

It is a throwaway test of the core loop, written before the engine is chosen (GDD "Open questions"). It does not decide the final art, engine or code.

## What is in it

- Character creation: any of the nine playable races, as an Engineering Ensign or a Bartender. Each race has a perk and a drawback that change play (2026-12-31):
  - Human: balanced; perfect work only +25%.
  - Space Elf: perfect work scores double; slow.
  - Varn: Varn customers tip double, stamping is instant, inspectors allow one more demerit; every job takes a little longer.
  - Thrumm: all work a quarter faster; slow on their feet and a third slower during alerts.
  - Kett: fastest, combos climb four steps higher; no perfect bonus, chatting slows orders and calls.
  - Oolani: everything waits 15% longer; stops to hydrate for 2 s every 35 s.
  - Vessari: 50% more tips, bigger perfect bonus; every miss costs 25 points.
  - Gubbins: four arms (carries four without juggling), jobs a little faster; stations they touch sometimes catch fire.
  - Ploom: with a combo of 3+ every wait drains more slowly; a miss knocks 15% off every other wait.
  Oolani, Gubbins and Plooms also visit the bar on the late shifts.
- Art: every character is a sprite cut from the concept art (`sprites/`, made by `tools/make_sprites.py` from `ideas/art`): each race as a bartender, an engineer and a customer, plus Assessor Vrask. They are drawn to the same scale, so a Kett or a Gubbins is small and a Space Elf tall.
- Ten shifts per career on the Kestrel-class *Wayfarer*. Each shift is 80-125 s and has three stars: score goal, satisfaction 85% (tasks done vs missed), and a combo goal.
- Engineering: power spikes at three junctions, bridge calls, conduit leaks (fetch a patch kit) and a hot warp core (fetch coolant).
- Bar: customers (human, Kett, Space Elf, Varn, Thrumm, Vessari) sit at four tables. Every drink comes from the replicators on the back wall: tap the table to take the order (you get a ticket), tap a replicator to beam the drink in (you wait and take it), then serve it. Empty glasses, and drinks nobody wants any more, go back into a replicator to be beamed away: one command takes all of them at once, however many you carry. Drinks take 1.4 s (synth-ale) to 2.6 s (rockbrew) to replicate. Varn drinks must be stamped. Vessari critics cost reputation when served late.
- Parties (2026-12-30, the user's design): patrons come in parties of 1, 2 or 4, and the lounge has a table for four, two for two and one for one. A party takes the smallest free table that fits; if the first party in line cannot fit yet, a smaller party behind it may sit first. A party orders on one ticket (marked ×2 or ×4), the replicator makes the whole round at once on one tray (one hand), serving it serves everyone, and the empties come back as one stack. Points scale with the party (serving 50 a drink, the order 15 plus 10 a guest). Shifts 1 to 3 have only singles and pairs; parties of four arrive from shift 4 (6% rising to 20%). Bigger parties wait longer in line (up to 1.75x for four). Bar score goals went up 60% to match (890 to 2,450). The bot averages 2.5 stars a shift and lost 1 shift in 60.
- At a table the bartender also waits rather than walking off: if the customer is still drinking, they wait and take the glass; if the customer has just sat down or is still deciding, they wait and take the order.
- Drinking takes real time (2026-12-31): each race has its own pace (Kett about 6 s, humans and Varn 8, Space Elves 11, Thrumm 12), a party lingers longer, and every visit varies a little. A draining glass with a ring over the table shows how long is left. The bartender can wait at the table, but only for the time that is really left.
- When every table is taken, new patrons wait in a line by the door (up to four), each with a patience ring that drains at half the speed of every other timer. The first in line takes the next free table (a table is free once its glass is cleared). A patron whose ring runs out storms off; the second storm-off ends the shift at once with no stars. The top bar shows the line and walk-outs. To make that fair, bar patrons now arrive a little less often (every 7.9 s on shift 1 down to 4.4 s on shift 10), drink for 3.5 s instead of 4.5, the bar's alert surge is gentler, and the bar score goals are lower (560 to 1,530).
- Bartending eased (2026-12-29): customers, seated or in line, wait 15% longer; arrivals 10% further apart; bar score goals 10% lower. The bot averaged 2.0 stars a shift and lost 10% of shifts before, 2.4 and 6% after.
- Replicators come online as the lounge gets busier: 1 on shift 1, 2 from shift 2, 3 from shift 4, 4 from shift 7. On shifts 1, 3 and 6 Chief Teel spends your shift repairing the next one, so it works the shift after.
- Engineering shift 7, "Replicator duty" (it replaced "Short-handed"), is set in the observation lounge: repair replicator 4 by a five-step checklist (open the panel, swap the pattern buffer, realign the emitter, fit a matter coil, test-replicate a synth-ale). Parts come from the engineering case by the door. Meanwhile the working replicators glitch (tap to reset) and the bridge calls on the lounge comm panel. The repair is the third star. It is the job Chief Teel does during bar shift 6.
- At a replicator the bartender always finishes the job: drop the orders, wait while the drinks beam in, take them. Every order you carry replicates at once (the slowest drink sets the time) and any glasses you carry are beamed away in the same go, so two orders fill both hands. Taps made meanwhile queue up; a second tap on the same replicator is ignored. A busy replicator is waited for.
- **Mission: The Varn Inspection** (three linked shifts per career, unlocked by a star on shift 6; its stars count towards rank, 39 stars in all). Assessor Vrask walks a route of checkpoints, each announced 8 to 9 s ahead with a ring and countdown: engineering stations, or lounge tables and replicators. A station with a fault (older than 3 s), a dirty table, a waiting customer or a drink left on a pad earns a DEMERIT (-50); a clean one earns APPROVED (+40). More than three demerits (two in the bar finale) fails the inspection and ends the shift. Third star: a spotless inspection. In the finale the careers meet: the engineer keeps a new LOUNGE FEED junction powered (a miss is a demerit, the Assessor's drink comes out flat); the bartender gets brownouts from engineering and serves Vrask a perfect cocktail (served with over half his patience left, +200, or a demerit). Bots with modest skills pass parts I and II nearly always and the finale about 60% of the time.
- Yellow and Red Alerts from shift 4 (engineering) or 7 (bar) onwards.
- Every shift that brings something new starts with it, with a tip on screen (shift 2's first event is a bridge call, and its briefing explains calls). The player starts in open floor with a "YOU" marker.
- Ranks, shown as pips (officers: gold diamonds, a hollow one is a half rank; civilians: brass studs) on the HUD, the uniform, the shift list and a rank ladder:
  - Engineering: Ensign, Lieutenant (junior grade) at 7 stars, Lieutenant at 14, Lieutenant Commander at 21, Commander at 27. Captain needs a ship of your own (not in the prototype).
  - Bar: Apprentice, Journeyman at 8, Owner at 16, Ship's Finest at 25.
  - Each promotion gets its own ceremony window: the new pip pops in, a word from the Captain (or Quartermaster Dovi), the perks, and the ladder. Each gives 2 skill points and a perk (tool belt, longer bridge calls, score bonus, calmer alerts; regulars, tips, score bonus).
- Skills (per career): XP from every shift (score / 10 + 40 per star) gives levels (level n at 50 n (n - 1) XP); each level gives 1 skill point. Agility (move speed), Dexterity (work speed), Composure (patience), Flair (combo cap and score), Grip (carry, 2 ranks) and Savvy (XP and tips). Bartenders also have Replicator tuning (replicators 10% faster per rank). Spend points on the shift list.
- Tips buy lounge upgrades: recipe cache (replicators 35% faster), comfy stools, serving tray.
- How you are doing: under the timer, a rating slider shows your pace toward the score goal (red, amber, green; the black tick is the goal), and three small stars beside it light up for each goal you are meeting right now.
- When the shift ends the room freezes under a "SHIFT OVER" (or "SHIFT LOST") banner with the score and stars, then one results screen: a verdict (rough, decent, good, outstanding), the score on the same slider against the goal, stat tiles (bartender: score, drinks served, satisfaction, walk-outs, left angry, best combo, tips; engineer: score, jobs done, missed, satisfaction, best combo, the repair), the three goals, XP and level. A "Score breakdown" button opens the detailed breakdown (points per kind of work, combo, perfect work, tips, skills, penalties, misses), whose rows always add up to the score.
- **Sound**, all synthesised live with WebAudio (no sound files):
  - Music: three original procedural loops: a calm menu theme, a lounge-jazz loop for the bar (electric piano, walking bass, brushes, vibes) and a pulsing synth loop for engineering. Both shift tracks speed up and tense up during Yellow and Red Alerts.
  - Ambience: engine hum and the core's slow throb in engineering; a crowd murmur that grows with the number of customers, and the odd clinking glass, in the lounge.
  - Effects for every event: footsteps, sparks, leaks hissing, a comm chirp, glitches, the door, order pads, clinks and coins for tips, grumbles and a door slam for walk-outs, stamps, APPROVED and DEMERIT, klaxons on Red Alert, a bell at the end of a shift, star chimes and a brass fanfare for promotions. The replicator shimmer lasts as long as the beam, and the "done" chime climbs a semitone with every step of your combo.
  - The Sound panel (title and pause screens) has Music, Effects and Ambience sliders and a mute switch, remembered in the browser; M mutes at any time. Music and ambience dip while paused, and sound stops when the tab is hidden.
  - Levels were checked by rendering every sound offline: nothing clips, music peaks around 0.25 to 0.36, effects 0.1 to 0.37, ambience below both. A busy moment (music, crowd and eight effects at once) peaks at 0.43; there are no clicks; the glass clink was moved below 6 kHz and the leak hiss softened after a brightness check; a busy bar shift starts about 22 sound nodes a second; the game runs without Web Audio. Not yet heard on real speakers.
  - The Sound panel has a "Sound check" list: every music track (and the Red Alert version), both ambiences and the main effects, one button each.
- Humans and Space Elves have two hands: carrying more than two things (tray, Grip, tool belt) means juggling them in a cascade above the hands; the hands box in the top bar still lists every item. A race with more hands (the future three-armed race) would hold them instead.
- Progress is saved in the browser (localStorage). "Delete progress" (title screen and shift list) asks first, then wipes stars, ranks, skills, credits, upgrades and the mission for both careers; sound settings are kept.

## Controls

Tap or click a station to walk there and use it. Taps queue up, up to ten ahead, shown as numbered markers joined by a dashed route (the count shows under the timer). Tap your own character to clear the plan; the job in hand is still finished. The pause button or Esc pauses.

## Balance

A bot that reacts instantly played every shift. It got 3 stars on early shifts and 1-2 on engineering shifts 8-10, and 3 on most bar shifts. A person reacts slower, so expect less; numbers are in `shiftCfg` at the top of the script.

## Not in it yet

Recorded or composed audio (the prototype synthesises everything); animation frames for the sprites (they are single poses that bob and lean as they walk); art for the rooms and stations, which are still drawn shapes.
