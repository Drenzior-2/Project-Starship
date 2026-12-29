# Prototype

`web/index.html` is the first playable build of the GDD MVP. It is one HTML file with no build step: open it in a browser (PC or phone).

It is a throwaway test of the core loop, written before the engine is chosen (GDD "Open questions"). It does not decide the final art, engine or code.

## What is in it

- Character creation: Human or Space Elf, Engineering Ensign or Bartender.
- Ten shifts per career on the Kestrel-class *Wayfarer*. Each shift is 80-125 s and has three stars: score goal, satisfaction 85% (tasks done vs missed), and a combo goal.
- Engineering: power spikes at three junctions, bridge calls, conduit leaks (fetch a patch kit) and a hot warp core (fetch coolant).
- Bar: customers (human, Kett, Space Elf, Varn, Thrumm, Vessari) sit at four tables and order ale, wine, cocktails or rockbrew. Pour it, serve it, then clear the glass to the sink. Varn drinks must be stamped. Vessari critics cost reputation when served late.
- Yellow and Red Alerts from shift 4 (engineering) or 7 (bar) onwards.
- Ranks: engineering goes Ensign, then Lieutenant (j.g.) at 12 stars (and a tool belt to carry 3), then Lieutenant at 22. The bar goes Apprentice, Journeyman, Owner.
- Tips buy lounge upgrades: fast mixer, comfy stools, serving tray.
- Progress is saved in the browser (localStorage).

## Controls

Tap or click a station to walk there and use it. Taps queue up, at most four, shown as numbered markers. The pause button or Esc pauses.

## Balance

A bot that reacts instantly played every shift. It got 3 stars on early shifts and 1-2 on engineering shifts 8-10, and 3 on most bar shifts. A person reacts slower, so expect less; numbers are in `shiftCfg` at the top of the script.

## Not in it yet

The 3-shift Varn inspection mission, other races as playable, sound beyond simple beeps, the real art.
