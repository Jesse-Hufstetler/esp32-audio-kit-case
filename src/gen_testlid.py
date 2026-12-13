"""Thin fit-check plate, print-ready orientation (assembled model rotated 180 deg about X: y->-y, z->Zc-z).
Print as-is (flat face on the bed, rings pointing up). Then flip it over (rotate about the X axis)
and rest the rings on the board's mounting-hole areas: openings should line up with the parts below."""
import json, sys
import gen_case as c
T = 1.6                       # plate thickness
cm = []
k = [0]
def add(cmd, **p):
    k[0] += 1; p.setdefault("name", f"T{k[0]}"); cm.append({"command": cmd, "params": p})
def box(x, y, w, h, op="cut", tgt="TestLid", z=-1.0, ht=T + 2):
    # assembled rectangle [x,x+w]x[y,y+h]  ->  printed y' in [-(y+h), -y]
    p = dict(corner=[x, -(y + h), z], length=w, width=h, height=ht, operation=op)
    if op != "new": p["targets"] = [tgt]
    else: p["body_name"] = tgt
    add("solid.box", **p)
def cyl(x, y, d, op="cut", tgt="TestLid", z=-1.0, ht=T + 2):
    p = dict(base=[x, -y, z], diameter=d, height=ht, operation=op, targets=[tgt])
    add("solid.cylinder", **p)

box(c.X0, c.Y0, c.X1 - c.X0, c.Y1 - c.Y0, "new", z=0.0, ht=T)            # plate = cavity outline
# rings that stand on the PCB near its mounting holes (hole-centre rings: OD 4.8, ID 3.4)
tube_h = (c.Z_IN - (c.Z_P + 0.1))
for x, y in [(3, 3), (c.PCB_L - 3, 3), (3, c.PCB_W - 3), (c.PCB_L - 3, c.PCB_W - 3)]:
    cyl(x, y, 4.8, "join", z=T - 0.1, ht=tube_h + 0.1)
for x, y in [(3, 3), (c.PCB_L - 3, 3), (3, c.PCB_W - 3), (c.PCB_L - 3, c.PCB_W - 3)]:
    cyl(x, y, 3.4, "cut", z=-1.0, ht=T + tube_h + 3)
# windows / holes = the same as the lid
box(-0.5, 29.95, 9.0, 19.75)     # LOUT + ROUT
box(75.0, 51.0, 8.0, 9.5)        # BAT
box(8.6, 0.7, 19.0, 7.7)         # 2x7 header
box(60.5, 0.5, 13.5, 5.0)        # JTAG
box(40.6, 32.0, 17.0, 9.0)       # DIP
for x in (14.1, 48.8): cyl(x, 52.2, 4.0)          # mics
for x in c.btn_x: cyl(x, c.BTN_Y, c.BTN_HOLE)            # buttons
# edge notches: where the wall openings are (3 mm deep from the plate edge)
for yc in (45.3, 30.7): box(c.X1 - 3.0, yc - 6.0, 3.5, 12.0)     # micro-USB
box(c.X1 - 3.0, 15.4 - 7.0, 3.5, 14.0)                           # microSD
for yc in (24.5, 13.0): box(c.X0 - 0.5, yc - 4.75, 3.5, 9.5)     # 3.5 mm jacks
# lightening cut-outs in the open areas (>=2 mm ribs round every feature)
for x0, y0, x1, y1 in [(8, 12, 38, 27), (42, 10, 76, 27), (12, 33, 36, 48), (61, 33, 76, 48), (16, 57, 70, 60.5)]:
    box(x0, y0, x1 - x0, y1 - y0)
json.dump({"commands": cm}, open(sys.argv[1], "w"), indent=1)
print(len(cm), "commands")

