# Measurements

All numbers are millimetres. **Frame:** origin = the PCB's bottom-left corner seen from the top; the 3.5 mm jacks are on the left edge (x = 0), micro-USB / microSD on the right edge (x = 82), the six + two tactile buttons along the top edge (y = 67.9), z up with z = 0 at the top face of the PCB.

Confidence: **caliper** = measured with calipers on one board. **tuned** = started as a photo estimate (about +/-1.5 mm) and corrected over several test-print rounds, so trust it for this board. **estimate** = still a guess.

## Board

| Item | Value | Confidence |
|---|---|---|
| PCB size | 82.0 x 67.9 x 1.6 | caliper |
| Mounting holes | 3.1 dia, centres 3.0 from each edge: (3, 3), (79, 3), (3, 64.9), (79, 64.9) | caliper |
| Wi-Fi antenna | 19 wide, overhangs the PCB edge (y < 0) by 5.5 | caliper |
| Antenna position | centre about x = 43 (the pocket in v20 spans x 31.5 .. 53.5) | tuned |

## Heights above the PCB top face

| Part | Height | Confidence |
|---|---|---|
| 2x7 and 4-pin header pins | 8.4 | caliper |
| 3.5 mm jacks | 4.6 (centre about 2.3) | caliper |
| Battery JST connector | 6.9 | caliper |
| DIP switch | 4.1 to 4.5 | caliper |
| micro-USB | 2.3 | caliper |
| microSD slot | 1.8 | caliper |
| Tactile switch | 2.3 unpressed, 2.0 pressed (about 0.3 travel) | caliper, but see note |

Note on the switches: a printed cap that rested on the switch could fall about 0.9 mm away from the lid when the board was held upside down. Working back from the cap geometry suggests the switch actuator top is effectively higher than 2.3 mm above the PCB (about 2.9 mm). This is unresolved; v19/v20 are designed around the empirical slack, not the caliper value.

## Overhangs past the PCB edge

- 3.5 mm jacks stick out 1.7 past the left edge (guess that held up).
- micro-USB sticks out about 0.3; microSD is flush.

## Positions (tuned)

Rectangles are lid windows: x range, y range.

| Feature | Position |
|---|---|
| Speaker connectors (left + right out, both point up) | x -0.5 .. 8.5, y 29.95 .. 49.7 |
| Battery JST (points up) | x 75.0 .. 83.0, y 51.0 .. 60.5 |
| 2x7 IO header | x 8.6 .. 27.6, y 0.7 .. 8.4 |
| 4-pin JTAG header | x 60.5 .. 74.0, y 0.5 .. 5.5 |
| 5-way DIP switch | x 40.6 .. 57.6, y 32.0 .. 41.0 |
| Microphones (two) | x 14.1 and 48.8, y 52.2 |
| Tactile buttons (8) | y = 64.6, x = 11.5 + 8.4714 * i for i = 0..7: KEY6, KEY5, KEY4, KEY3, KEY2, KEY1, BOOT, RST |
| micro-USB (two) | y centres 45.3 (next to the battery connector, labelled PWR) and 30.7 (labelled UART); wall openings 12 wide |
| microSD | y centre 15.4, wall opening 14 wide |
| 3.5 mm jacks | y centres 24.5 (silkscreen LINE IN, labelled IN, nearer the speaker plugs) and 13.0 (silkscreen EARPHONES, labelled OUT, nearer the 14-pin header) |

## Printing tolerances learned

- Printed holes come out about 0.1 to 0.2 mm small; printed pegs come out about 0.1 to 0.2 mm large.
- 3.4 mm hole + 2.5 mm pilot + 5.8 mm counterbore works for #4 pan-head sheet metal screws.
- Locating pins into the 3.1 mm PCB holes: 2.9 was too tight when the pin spacing was slightly off; v19 uses 2.5 with a chamfered tip.
- Friction-fit hats: a socket 0.1 mm larger than the stem (3.5 on 3.4, and 4.0 on 3.9 in v19) held well and could still be pushed on by hand.