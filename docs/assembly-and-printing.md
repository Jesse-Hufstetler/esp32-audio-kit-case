# Printing and assembly

## Printing

- Open `dist/case-v20-print.3mf` in your slicer. The parts are pre-arranged on a 256 x 256 bed: base and lid in a row, caps in a row, hats in a row below. If your bed is smaller, move the parts.
- No supports are needed: the lid is flipped (top face on the bed), the hats are face-down, the caps stand on their tails and use chamfers instead of overhangs.
- 0.2 mm layers and 3-4 walls are fine. Engraved labels are 0.8 mm deep, so keep at least 4 top layers on the lid.
- Print only as many caps and hats as you need. Remove the rest from the plate.

## Assembly

1. (Optional) Screw the base down by its mounting holes: #4 screws through the recess cut in the top of the base's front and back strips. The lid covers them later.
2. Press the board onto the four pins: PCB component side up, jacks toward the left wall (x = 0), antenna in the front pocket.
3. Place each cap on its switch, tail down and stem up. The 4.8 mm tail is wider than the 4.6 mm lid hole, so a cap cannot be fitted upside down.
4. Lower the lid. The pin tips should enter the bores in the lid's rings.
5. Four #4 x 1/2 in. pan-head screws through the lid counterbores. Snug, not tight.
6. Press a hat onto each stem from above. They are friction fits and sit flush with the lid; pry carefully with a fingernail if you need to remove one.

## Label fill (optional)

The labels are readable as printed. For more contrast, fill the engraved text and arrows with a black paint pen and wipe the surface while wet or lightly sand it afterwards. For the inverted digits, paint the *recessed rectangle*; the digits stay as unpainted plastic.

## If a button feels wrong

- Rattles sideways: raise `STEM_D` in `src/gen_case.py` (also `SOCKET_D`, keep it 0.1 larger).
- Binds in the hole: lower `STEM_D` by 0.1-0.2.
- Wobbles up and down: change the distance between `STEM_Z0` and the retainer (see comments at `STEM_Z0`).
- Hat not flush: adjust the stem length (`Z_TOP - 0.6` expression) by the measured error.
## Reference print setup (what the prototypes were printed with)
- Printer: Bambu Lab A1, stock 0.4 mm standard-flow nozzle, textured PEI plate, Bambu Studio.
- Filament: PETG, 1.75 mm (Aceaddity PETG, white), sliced with the "Generic PETG" profile.
- Layer height 0.2 mm, first layer 0.2 mm, seam position Aligned.
- Process: Bambu Studio's stock "0.20mm Standard @BBL A1" profile with the support style preset to Tree (slim), but supports were switched off for these prints (the stringy mid-air bridges over the v20 button pockets came from printing them unsupported). Everything else (walls, infill, speeds) is that profile's default. Supports are not needed by design: the lid prints top face down, the caps upright and the bracket plate down.
- Fit-critical dimensions (button bore, pin and pin-hole sizes, the bracket's press-fit pins) were tuned for this setup; a different printer or filament may need small adjustments.

## Button keeper bracket tips
- Put all eight buttons into the lid (from below, stems through the holes), then press the bracket on so its four pins enter the blind holes in the lid underside. This holds the buttons in with the lid right side up, so the rest of the assembly can be done in any orientation.
- On the reference prints the pin tips bulged slightly. Shave a little off each tip with a hobby knife and push firmly with a tool; they then seat fine. Skip the bracket entirely if you prefer to assemble with the lid upside down.
