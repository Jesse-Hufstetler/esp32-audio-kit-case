"""SolidCraft command script: ESP32 Audio Kit V2.2 A618 enclosure, v2.
Origin = PCB bottom-left corner (top view, tactile switches along the +Y edge). Z up. mm.
Measured with calipers: PCB, holes, antenna, heights, jack overhang.
Read off photos (+/-1.5 mm): connector / window / switch positions."""
import json, sys

# ---- measured
PCB_L, PCB_W, PCB_T = 82.0, 67.9, 1.6
HOLE_INSET, HOLE_D = 3.0, 3.1
ANT_W, ANT_OVER = 19.0, 5.5
PIN_H = 8.4
JACK_OVER = 1.7          # 3.5 mm jacks stick out past the left edge

# ---- design parameters
WALL, FLOOR, POST_H, LID_T = 2.4, 2.4, 3.0, 3.2   # v19: lid top plate 2.0 -> 3.2 so the button hats can sit in flush pockets
INNER_ABOVE = 7.8        # lid underside above PCB top (clears JST 6.9, DIP 4.5, jacks 4.6)
MX_L, MX_R, MX_B, MX_T = JACK_OVER + 0.8, 1.2, 1.2, 1.2   # right: micro-USB sticks out 0.3, SD flush     # cavity margins past PCB outline
TOP_WALL = 7.8           # thick top wall (lid screws live here)
R_CORNER, R_EDGE = 5.0, 1.2
SW_H = 2.4               # tactile switch height above PCB (measured 2.3 unpressed / 2.0 pressed; earlier 2.4-2.5)

Z_PB = FLOOR + POST_H
Z_P = Z_PB + PCB_T       # PCB top = base/lid split plane
Z_IN = Z_P + INNER_ABOVE
Z_TOP = Z_IN + LID_T

X0, X1 = -MX_L, PCB_L + MX_R
Y0, Y1 = -MX_B, PCB_W + MX_T
ANT_SHIFT = 2.0          # measured on test print v7: pocket must move 2 mm toward the 4-pin JTAG header (+x)
ant_x0 = PCB_L / 2 - ANT_W / 2 - 2.0 + ANT_SHIFT     # v18: +1 mm toward the 14-pin header (print v17 feedback)
ant_x1 = PCB_L / 2 + ANT_W / 2 + 1.0 + ANT_SHIFT
ant_y0 = -(ANT_OVER + 1.0)
OX0, OX1 = X0 - WALL, X1 + WALL
OY0, OY1 = ant_y0 - WALL, Y1 + TOP_WALL       # bottom wall filled out to the antenna depth

cmds = []
n = [0]
def add(command, **params):
    n[0] += 1
    params.setdefault("name", f"{command.split('.')[-1]}{n[0]}")
    cmds.append({"command": command, "params": params})

def box(corner, size, op, target=None, body=None):
    p = dict(corner=list(corner), length=size[0], width=size[1], height=size[2], operation=op)
    if target: p["targets"] = [target]
    if body: p["body_name"] = body
    add("solid.box", **p)

def cyl(base, d, h, op, target=None, axis=None, body=None):
    p = dict(base=list(base), diameter=d, height=h, operation=op)
    if axis: p["axis"] = axis
    if target: p["targets"] = [target] if isinstance(target, str) else list(target)
    if body: p["body_name"] = body
    add("solid.cylinder", **p)

def round_outer(body, z_mid, z_free):
    """round the 4 vertical corners, then the free (outer) edge loop at z_free"""
    add("solid.fillet", body=body, radius=R_CORNER,
        edges=[[OX0, OY0, z_mid], [OX1, OY0, z_mid], [OX0, OY1, z_mid], [OX1, OY1, z_mid]])
    add("solid.fillet", body=body, radius=R_EDGE, edges=[[(OX0 + OX1) / 2, OY0, z_free]])

# v18: the two pins by the antenna (y = HOLE_INSET) printed ~0.5 mm too close to the antenna: shift them toward the far pins
PIN_D = 2.5                                   # v18: was 2.9; PCB hole is 3.1, more slack because I had to break two off
PIN_PULL = 0.3                               # v19: both pin pairs 0.3 mm closer in x (print v18: board needed the case flexed ~0.6 mm to engage both sides)
def pin_xy(x, y):
    px = x + PIN_PULL if x < PCB_L / 2 else x - PIN_PULL
    return (px, y + 0.5) if y < PCB_W / 2 else (px, y)
holes = [(HOLE_INSET, HOLE_INSET), (PCB_L - HOLE_INSET, HOLE_INSET),
         (HOLE_INSET, PCB_W - HOLE_INSET), (PCB_L - HOLE_INSET, PCB_W - HOLE_INSET)]
lid_screws = [(6.0, -4.8), (PCB_L - 6.0, -4.8), (6.0, Y1 + 3.7), (PCB_L - 6.0, Y1 + 3.7)]

# ======================= BASE =======================
box((OX0, OY0, 0), (OX1 - OX0, OY1 - OY0, Z_P), "new", body="Base")
round_outer("Base", Z_P / 2, 0.0)
box((X0, Y0, FLOOR), (X1 - X0, Y1 - Y0, 20), "cut", "Base")                                   # cavity
box((ant_x0, ant_y0, FLOOR), (ant_x1 - ant_x0, (Y0 + 0.1) - ant_y0, 20), "cut", "Base")      # antenna pocket
for x, y in holes:
    cyl((x, y, FLOOR - 0.1), 5.6, POST_H + 0.1, "join", "Base")                               # board posts
for x, y in holes:
    px, py = pin_xy(x, y)
    cyl((px, py, Z_PB - 0.1), PIN_D, 2.6 + 1.0 + 0.1, "join", "Base")
    add("solid.chamfer", body="Base", distance=0.5, edges=[[px + PIN_D / 2, py, Z_PB - 0.1 + 3.7]])      # lead-in on the pin tip
for mx in (18.0, 66.0):                                                                       # optional mounting holes: head recess cut from the base top face (lid hides them); #4 screws into the wall/board
    for my in (-4.8, Y1 + 3.7):
        cyl((mx, my, -0.1), 3.4, Z_P - 2.6 + 0.1 - (-0.1) + 0.0, "cut", "Base")
        cyl((mx, my, Z_P - 2.6), 5.8, 2.7, "cut", "Base")                             # locating pin through the PCB hole, 1 mm proud
for x, y in lid_screws:
    cyl((x, y, 1.5), 2.5, Z_P + 1.0 - 1.5, "cut", "Base")                                     # lid screw pilot

US_W = 12.0
for yc in (45.3, 30.7):                                                                       # micro-USB x2
    box((X1 - 0.9, yc - US_W / 2, Z_P - 3.1), (WALL + 1.8, US_W, 6), "cut", "Base")
box((X1 - 0.9, 15.4 - 7, Z_P - 1.0), (WALL + 1.8, 14, 4), "cut", "Base")                      # microSD

# ======================= LID =======================
box((OX0, OY0, Z_P), (OX1 - OX0, OY1 - OY0, Z_TOP - Z_P), "new", body="Lid")
round_outer("Lid", Z_P + 4, Z_TOP)
box((X0, Y0, Z_P - 0.1), (X1 - X0, Y1 - Y0, INNER_ABOVE + 0.1), "cut", "Lid")                 # cavity
box((ant_x0, ant_y0, Z_P - 0.1), (ant_x1 - ant_x0, (Y0 + 0.1) - ant_y0, INNER_ABOVE + 0.1), "cut", "Lid")
for x, y in lid_screws:
    cyl((x, y, Z_P - 0.1), 3.4, Z_TOP - Z_P + 0.2, "cut", "Lid")                              # clearance hole
    cyl((x, y, Z_TOP - 3.2), 5.8, 3.4, "cut", "Lid")                                          # counterbore (v19: deeper to keep the screw reach with the thicker plate)

for x, y in holes:                                                                           # board clamp rings: press the PCB onto its posts
    cyl((x, y, Z_P), 5.6, INNER_ABOVE + 0.1, "join", "Lid")
    px, py = pin_xy(x, y)
    cyl((px, py, Z_P - 0.1), 3.4, 2.3, "cut", "Lid")                                            # bore receives the locating pin
for yc in (45.3, 30.7):
    box((X1 - 0.9, yc - US_W / 2, Z_P - 0.1), (WALL + 1.8, US_W, 5.5 + 0.1), "cut", "Lid")
box((X1 - 0.9, 15.4 - 7, Z_P - 0.1), (WALL + 1.8, 14, 3.6), "cut", "Lid")
for yc in (24.5, 13.0):                                                                       # 3.5 mm jacks, round, through both halves
    cyl((OX0 - 1.0, yc, Z_P + 2.3), 9.5, WALL + 2.0, "cut", ["Base", "Lid"], axis="X")
box((OX0 - 1.0, 13.0, Z_P + 2.3 - 4.75), (WALL + 2.0, 24.5 - 13.0, 9.5), "cut", "Base")    # v23: no divider between the jacks: the two holes merge into one slot
box((OX0 - 1.0, 13.0, Z_P + 2.3 - 4.75), (WALL + 2.0, 24.5 - 13.0, 9.5), "cut", "Lid")

# top windows
box((-0.5, 29.95, Z_IN - 0.5), (9.0, 19.75, 4), "cut", "Lid")      # LOUT + ROUT speaker connectors (point up)
box((75.0, 51.0, Z_IN - 0.5), (8.0, 9.5, 4), "cut", "Lid")      # BAT connector
box((8.6, 0.7, Z_IN - 0.5), (19.0, 7.7, 4), "cut", "Lid")         # 2x7 IO header, pins 8.4 mm tall poke through
box((60.5, 0.5, Z_IN - 0.5), (13.5, 5.0, 4), "cut", "Lid")        # 4-pin JTAG
box((40.6, 32.0, Z_IN - 0.5), (17.0, 9.0, 4), "cut", "Lid")       # 5-way DIP
for x in (14.1, 48.8):                                             # MIC2, MIC1: small 3 mm sound holes (v20; clear of the digit panel at y >= 54.6)
    cyl((x, 52.2, Z_IN - 0.5), 3.0, 5, "cut", "Lid")

# buttons
BTN_Y = 64.6
BTN_HOLE, STEM_D, SOCKET_D = 4.6, 3.9, 4.0   # v18: stem 3.4 -> 3.9 (rattled in the 4.6 hole); socket keeps its 0.1 friction fit   # printed parts come out ~0.1-0.2 mm oversize per side, so the stem needs real slack in the hole
STEM_Z0 = 9.7  # v19: tail 0.6 longer: cuts the up-down slack from ~0.9 to ~0.3-0.5.  old value 10.1                              # stem bottom: hat gap at rest on a 2.4 mm switch ~0.9 mm (switch travel ~0.3)
btn_x = [11.5 + (70.8 - 11.5) / 7 * i for i in range(8)]   # KEY6..KEY1, BOOT, RST
for x in btn_x:
    cyl((x, BTN_Y, Z_IN - 0.5), BTN_HOLE, 4, "cut", "Lid")
# Two-piece buttons. Cap = stem + 6 mm retainer under the lid (45-degree chamfer so it prints without supports); push it in from
# BELOW through the 4 mm hole. Hat = 6.5 mm finger pad with a blind socket; press/glue it onto the stem top above the lid.
TAIL_D = 4.8                  # switch-side tip is wider than the hole, so a cap cannot be pushed in upside down
def make_button(i, x):
    """Cap = tail (4.8, sits on the switch) + chamfered 6 mm retainer + stem (up through the hole). Hat = pad with socket.
    Print the cap upright (tail on the bed, no supports: 45-degree chamfers both sides of the retainer); hats face-down."""
    d0 = Z_IN - 2.1                                                                 # retainer disc z 12.7..14.7
    cyl((x, BTN_Y, d0), 6.0, 2.0, "new", body=f"Cap{i}")
    add("solid.chamfer", body=f"Cap{i}", distance=1.3, edges=[[x + 3.0, BTN_Y, d0 + 2.0]])     # top: retention cone
    add("solid.chamfer", body=f"Cap{i}", distance=0.6, edges=[[x + 3.0, BTN_Y, d0]])           # bottom: prints without support
    cyl((x, BTN_Y, STEM_Z0), TAIL_D, (d0 + 0.7) - STEM_Z0, "join", f"Cap{i}")      # tail
    cyl((x, BTN_Y, d0), STEM_D, (Z_TOP - 0.2) - d0, "join", f"Cap{i}")             # stem: with the cap resting on the switch (~0.2 above this model position) the hat top lands flush
for i, x in enumerate(btn_x, 1):
    make_button(i, x)
# v21: optional button keeper. Glue it to the lid underside with the buttons in place; it stops them falling out while the lid is
# right side up. Plate with 5.6 mm holes (the tails pass, the discs' 45-degree cones do not), posts to the lid, and a back rail.
BR_X0, BR_X1 = HOLE_INSET + 3.1, min(btn_x[-1] + 6.2, PCB_L - HOLE_INSET - 3.1)   # stay clear of the board clamp rings in the two back corners
BR_Z0, BR_Z1 = 11.8, 12.6
box((BR_X0, BTN_Y - 3.6, BR_Z0), (BR_X1 - BR_X0, 7.2, BR_Z1 - BR_Z0), "new", body="Bracket")
for x in btn_x:
    cyl((x, BTN_Y, BR_Z0 - 0.1), 5.6, BR_Z1 - BR_Z0 + 0.2, "cut", "Bracket")
box((BR_X0, BTN_Y + 3.3, BR_Z0), (BR_X1 - BR_X0, 1.0, Z_IN - BR_Z0), "join", "Bracket")     # back rail up to the lid underside
_posts = [BR_X0] + [(a_ + b_) / 2 - 0.8 for a_, b_ in zip(btn_x, btn_x[1:])] + [BR_X1 - 1.6]
for px in _posts:
    box((px, BTN_Y - 3.0, BR_Z1 - 0.1), (1.6, 6.3, Z_IN - BR_Z1 + 0.1), "join", "Bracket")
# no glue: 4 pins (ends + two middle posts) press-fit into blind holes drilled up into the lid underside
PIN_BR, HOLE_BR = 1.8, 1.8
for px in (_posts[0], _posts[2], _posts[5], _posts[-1]):
    pxc = px + 0.8
    cyl((pxc, BTN_Y, Z_IN - 0.1), PIN_BR, 1.7, "join", "Bracket")
    add("solid.chamfer", body="Bracket", distance=0.4, edges=[[pxc + PIN_BR / 2, BTN_Y, Z_IN + 1.6]])
    cyl((pxc, BTN_Y, Z_IN - 0.1), HOLE_BR, 1.9 + 0.1, "cut", "Lid")
# ======================= ENGRAVED LABELS (real bold font via sketch.text; fill with a paint pen) =======================
LAB_D = 0.8                                         # engraving depth, mm
FONT_B = "C:\\Windows\\Fonts\\ariblk.ttf"          # Arial Black: heavier strokes (v19) so the paint pen fills them vividly
_lab_n = [0]
LAB_START = len(cmds)          # commands after this index are engraved labels only
def label(text, face, pos, body="Lid", h=2.4, align="center", angle=None):
    """face: top (reads +x, pos=(x,y)), right (x=OX1, reads +y, pos=(y,z)), left (x=OX0, reads -y, pos=(y,z)),
    back (y=OY1, reads -x, pos=(x,z)), front (y=OY0, reads +x, pos=(x,z)).  Each is read from OUTSIDE the case."""
    org, xd, yd, sx, sy = {
        "top":   ((0, 0, Z_TOP), (1, 0, 0), (0, 1, 0), pos[0], pos[1]),
        "right": ((OX1, 0, 0), (0, 1, 0), (0, 0, 1), pos[0], pos[1]),
        "left":  ((OX0, 0, 0), (0, -1, 0), (0, 0, 1), -pos[0], pos[1]),
        "back":  ((0, OY1, 0), (-1, 0, 0), (0, 0, 1), -pos[0], pos[1]),
        "front": ((0, OY0, 0), (1, 0, 0), (0, 0, 1), pos[0], pos[1])}[face]
    _lab_n[0] += 1; nm = f"Label{_lab_n[0]}"
    add("sketch.create", plane={"origin": list(org), "x_dir": list(xd), "y_dir": list(yd)}, name=nm)
    if angle is None: angle = 180 if face == "top" else 0        # lid-top labels are upside down in the drawing: the board is held with the buttons at the bottom
    add("sketch.text", sketch=nm, at=[sx, sy], text=text, height=h, font=FONT_B, align=align, vertical_align="middle", angle=angle)
    add("sketch.finish")
    add("solid.extrude", sketch=nm, distance=LAB_D, direction="negative", operation="cut", body=body)

def arrow_top(x_tail, x_tip, y, half=0.3, head_w=0.9, head_l=1.6):
    """engraved arrow on the lid top, along x from x_tail to x_tip (points off the lid edge toward a side connector)"""
    d = 1 if x_tip > x_tail else -1; xh = x_tip - d * head_l
    _lab_n[0] += 1; nm = f"Label{_lab_n[0]}"
    add("sketch.create", plane={"origin": [0, 0, Z_TOP], "x_dir": [1, 0, 0], "y_dir": [0, 1, 0]}, name=nm)
    add("sketch.line", sketch=nm, closed=True, points=[[x_tail, y - half], [xh, y - half], [xh, y - head_w], [x_tip, y], [xh, y + head_w], [xh, y + half], [x_tail, y + half]])
    add("sketch.finish")
    add("solid.extrude", sketch=nm, distance=LAB_D, direction="negative", operation="cut", body="Lid")

BTN_NAMES = ["6", "5", "4", "3", "2", "1", "BOOT", "RST"]      # KEY6..KEY1 are labelled with just their digit
DH = 3.6                                                        # digit height
# digits 6..1 inverted: a recessed rectangle with the digits left standing proud inside it (paint the recess, not the digits)
_lab_n[0] += 1; nm_ = f"Label{_lab_n[0]}"
add("sketch.create", plane={"origin": [0, 0, Z_TOP], "x_dir": [1, 0, 0], "y_dir": [0, 1, 0]}, name=nm_)
add("sketch.line", sketch=nm_, closed=True, points=[[8.5, 54.6], [56.8, 54.6], [56.8, 60.4], [8.5, 60.4]])
for dg, x in zip(BTN_NAMES[:6], btn_x[:6]):
    add("sketch.text", sketch=nm_, at=[x, 57.5], text=dg, height=DH, font=FONT_B, align="center", vertical_align="middle", angle=180)
add("sketch.finish")
add("solid.extrude", sketch=nm_, distance=LAB_D, direction="negative", operation="cut", body="Lid")
# BOOT / RST run vertically (reading upward when the buttons are at the bottom) so they can be big
label("BOOT", "top", (btn_x[6], 53.1), h=3.0, angle=270); label("RST", "top", (btn_x[7], 54.9), h=3.0, angle=270)
label("DIP", "top", (49.1, 29.3), h=4.0); label("JTAG", "top", (65.5, -3.6), h=3.0)
label("PWR", "top", (72.3, 44.7), h=3.4); label("UART", "top", (70.6, 30.7), h=3.6)
arrow_top(79.2, 84.3, 44.7); arrow_top(79.2, 84.3, 30.7)                      # point off the lid toward the USB ports on the right wall
label("SD", "top", (72.3, 15.4), h=3.6); arrow_top(79.2, 84.3, 15.4)          # v21: points to the microSD slot on the right wall
label("IN", "top", (8.0, 24.5), h=3.6); label("OUT", "top", (11.5, 13.0), h=3.6)
arrow_top(4.7, -3.6, 24.5); arrow_top(4.7, -3.6, 13.0)                         # point off the lid toward the jacks on the left wall
label("IO", "top", (18.1, -3.6), h=3.4)
# same inverted digit panel on the back (button-side) wall; read from outside, sketch x = -world x
_lab_n[0] += 1; nm_ = f"Label{_lab_n[0]}"
add("sketch.create", plane={"origin": [0, OY1, 0], "x_dir": [-1, 0, 0], "y_dir": [0, 0, 1]}, name=nm_)
add("sketch.line", sketch=nm_, closed=True, points=[[-56.8, 9.6], [-8.5, 9.6], [-8.5, 15.4], [-56.8, 15.4]])
for dg, x in zip(BTN_NAMES[:6], btn_x[:6]):
    add("sketch.text", sketch=nm_, at=[-x, 12.5], text=dg, height=DH, font=FONT_B, align="center", vertical_align="middle", angle=0)
add("sketch.finish")
add("solid.extrude", sketch=nm_, distance=LAB_D, direction="negative", operation="cut", body="Lid")
label("BOOT", "back", (63.3, 9.6), h=2.6); label("RST", "back", (70.8, 14.6), h=2.6)    # staggered in two rows: too wide for the button pitch otherwise
# bracket grouping the two speaker connectors, with the group name coming off the middle of it
box((13.8, 31.0, Z_TOP - LAB_D), (0.5, 17.9, LAB_D + 0.1), "cut", "Lid")                 # spine
box((12.3, 31.0, Z_TOP - LAB_D), (1.5, 0.5, LAB_D + 0.1), "cut", "Lid")                   # end ticks, pointing at the connectors
box((12.3, 48.4, Z_TOP - LAB_D), (1.5, 0.5, LAB_D + 0.1), "cut", "Lid")
box((14.3, 39.7, Z_TOP - LAB_D), (2.5, 0.5, LAB_D + 0.1), "cut", "Lid")                   # tick to the name
label("SPK", "top", (19.2, 39.95), h=4.0, angle=270)      # right-aligned because the text is rotated 180 degrees
label("R", "top", (10.7, 34.9), h=3.2); label("L", "top", (10.7, 44.8), h=3.2)   # R = connector nearer the jacks, L = the farther one
label("IO", "front", (18.1, 12.0), h=5.0); label("ANT", "front", ((ant_x0 + ant_x1) / 2, 12.0), h=5.0); label("JTAG", "front", (67.25, 12.0), h=5.0)
label("UART", "right", (30.7, 15.0), h=3.2); label("PWR", "right", (45.3, 15.0), h=3.2); label("SD", "right", (15.4, 13.7), h=4.0)      # centred in the wall band between the SD slot top (z 10.6) and the lid edge fillet (z 16.8)
label("IN", "left", (25.5, 2.7), "Base", h=2.8); label("OUT", "left", (12.5, 2.7), "Base", h=2.8)   # IN = jack nearer the speaker plugs, OUT = earphones jack
# v21: BAT on the right wall below the battery opening, arrow pointing up to it
label("BAT", "right", (56.2, 9.6), h=3.2)
_lab_n[0] += 1; nm = f"Label{_lab_n[0]}"
add("sketch.create", plane={"origin": [OX1, 0, 0], "x_dir": [0, 1, 0], "y_dir": [0, 0, 1]}, name=nm)
add("sketch.line", sketch=nm, closed=True, points=[[55.9, 12.0], [55.9, 14.7], [55.3, 14.7], [56.2, 16.3], [57.1, 14.7], [56.5, 14.7], [56.5, 12.0]])
add("sketch.finish")
add("solid.extrude", sketch=nm, distance=LAB_D, direction="negative", operation="cut", body="Lid")
if __name__ == "__main__":
    json.dump({"commands": cmds}, open(sys.argv[1], "w"), indent=1)
    print(f"{len(cmds)} commands; Z_P={Z_P:.1f} Z_IN={Z_IN:.1f} Z_TOP={Z_TOP:.1f}; outer {OX1-OX0:.1f} x {OY1-OY0:.1f} x {Z_TOP:.1f}")

