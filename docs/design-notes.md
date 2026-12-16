# Design notes

## How the case works

- **Two halves split at the PCB top face.** The base holds the board on four posts; the lid covers it. The outer body is 90.5 x 85.8 mm and 18.0 mm tall (v20), with R5 corners and R1.2 outer edges.
- **No board screws.** Four 2.5 mm locating pins (0.5 mm chamfered tip, 1 mm proud of the PCB) go through the board's mounting holes. Four rings on the lid underside press the PCB onto the posts and take the pin tips in a 3.4 mm bore.
- **Lid screws.** Four #4 x 1/2 in. pan-head sheet metal screws go through the lid into the base's thick front and back strips: 3.4 mm clearance hole, 5.8 mm counterbore, 2.5 mm pilot in the base. They hold very firmly.
- **Optional mounting holes.** Four more screw holes, with a head recess cut from the *top face of the base* so the lid hides them completely. Screw the base down first, then fit the board and lid.
- **Antenna.** The board's antenna sticks out over the front edge, so the case's front strip is thick (7.7 mm) with a pocket for the antenna; the strip is also where the lid screws and mounting holes live.
- **Connectors.** Speaker plugs and the battery connector point up, so they get lid windows. USB, microSD and the jacks point sideways: wall openings, cut through both halves (the jack holes are round).
- **Mic holes.** Small 3 mm holes over the two microphones. At one point they were dropped to free up room for labels; the real constraint is only that nothing else can sit directly above them.

## Buttons (two pieces each)

A **cap** sits on the tactile switch, a **hat** is the finger pad.

- Cap: 4.8 mm tail on the switch (wider than the hole so it cannot be fitted upside down - this was a real mistake in an early print), a 6 mm retainer disc with a 45-degree retention cone, and a 3.9 mm stem up through a 4.6 mm lid hole. Printed upright with the tail on the bed, no supports.
- Hat: 6.5 mm pad, 1.4 mm thick, 4.0 mm blind socket that friction-fits on the stem. Printed face-down.
- v19+: the lid's top plate is 3.2 mm so each hat sits in a 7.2 mm pocket and ends flush with the surface.
- Vertical play comes from the distance between tail bottom and retainer; v19 shortened it so the cap has roughly 0.3-0.5 mm of play instead of ~0.9.

## Labels

Real text (Arial Black, installed with Windows) is engraved 0.8 mm deep by the generator. Readable as printed; they can optionally be filled with a black paint pen.

- Digits 6-1 use an **inverted** treatment: a recessed rectangle with the digits left standing. On the lid top and the back wall.
- Labels on the lid top are rotated 180 degrees in the drawing because the board is normally held with the buttons at the bottom.
- Arrows point from the PWR, UART, IN and OUT labels off the lid toward the connector on the side wall. BAT sits directly under the battery opening.
- Speaker connectors are grouped with a bracket labelled SPK, with L and R inside.
- BOOT and RST run vertically on the top and are staggered on the back wall, because they are too wide for the button pitch.

## Changelog

| Version | Change |
|---|---|
| v1-v2 | First model from caliper data and photos; speaker/BAT connectors found to point up (lid windows, not wall holes); thick top wall for screws. |
| v3-v7 | Test lids (thin plates with just the openings) printed and corrected in rounds: window positions, mics, 14-pin and 4-pin headers, DIP, buttons measured from the PCB edge. v7: antenna pocket moved 2 mm toward the 4-pin header. |
| v8-v9 | Full case; board retention by pins and rings; stand-in board model for collision checks; two-piece buttons. |
| v10 | Cap redesign (retention cone, upside-down-proof tail); first labels (pixel font). |
| v11-v12 | Label tweaks; switched to real text via the CAD program's text tool. |
| v13 | Top labels flipped to match how the board is held; BAT dropped from the top; PWR/UART/IN/OUT added to the top. |
| v14-v15 | Arrows toward side connectors; BAT label with its own arrow. |
| v16-v17 | Speaker L/R; inverted digit panel on the top and back wall. |
| v18 | Antenna pocket widened 1 mm toward the 14-pin header; two pins by the antenna moved 0.5 mm; pins 2.9 -> 2.6; labels 0.5 -> 0.8 mm deep; stem 3.4 -> 3.9. |
| v19 | Pins 2.5 with chamfer and 0.3 mm closer on each side; 3.2 mm lid plate with flush button pockets; tail 0.6 longer; Arial Black labels, bigger, vertical BOOT/RST; four mounting holes. |
| v20 | Bigger UART/PWR/DIP/IN/OUT/L/R labels; SD label centred; small mic holes back. |

## Lessons

1. **Test-print thin pieces first.** A 1.6 mm plate with only the openings costs minutes and caught every window offset.
2. **The first explanation is often wrong.** Buttons that "wouldn't go in" looked like a clearance problem; the caps were just being assembled upside down. The fix was to make that physically impossible.
3. **Measure where the user's eye is.** Corrections were given relative to the view on the slicer bed, which is mirrored from the CAD view; every correction needed converting.
4. **Slicers merge touching parts.** Export the parts laid out flat (see `src/layout_3mf.py`), not in their assembled positions.
5. **Friction fits are the easiest thing to over-tune.** Change one clearance at a time.
## v21
- v20 print: the lid pocket for the flush button hat (a wide counterbore above a narrower hole) printed with a suspended roof in the lid's print orientation. The stringy bridge made the already tight cap fit bind.
- Fix: no hats and no pockets. The cap is one piece: tail on the switch, 6 mm disc held by the lid underside, 3.9 mm stem through a straight 4.6 mm bore, ending flush with the lid (model height Z_TOP - 0.2).
- Labels: BAT moved to the right wall under the battery opening with an up arrow; the top BAT label was removed; SD added on the lid top with an arrow toward the slot.

## v22
- Button keeper: a 0.8 mm plate with 5.6 mm holes (tails pass, the discs' 45-degree cones do not) under the discs, a rail and posts up to the lid underside, and four 1.8 mm pins that press into blind holes in the lid underside. It holds the buttons in with the lid right side up, so the board can be assembled in any orientation. Optional: leave it out and the buttons work as in v21.
- SPK label turned sideways and enlarged (4.0 mm).

## v23
- The 2 mm divider between the two 3.5 mm jack holes got in the way in use (removed with pliers on the v22 print). The two 9.5 mm holes are now joined into one slot, in both the base and the lid.
