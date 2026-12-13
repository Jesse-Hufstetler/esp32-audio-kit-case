"""Button fit test: a strip of lid plate (same Z as the real lid top plate) with 3 button holes, plus 3 caps and 3 hats."""
import json, sys
import gen_case as c
c.cmds.clear()
xs = c.btn_x[:3]
x0, x1 = xs[0] - 9.0, xs[-1] + 9.0
c.box((x0, c.BTN_Y - 6.5, c.Z_IN), (x1 - x0, 13.0, c.LID_T), "new", body="Lid")
for x in xs:
    c.cyl((x, c.BTN_Y, c.Z_IN - 0.5), c.BTN_HOLE, 4, "cut", "Lid")
    c.cyl((x, c.BTN_Y, c.Z_TOP - 2.2), 7.2, 2.4, "cut", "Lid")      # flush-hat pocket (v19+)
for i, x in enumerate(xs, 1):
    c.make_button(i, x)
json.dump({"commands": c.cmds}, open(sys.argv[1], "w"), indent=1)
print(len(c.cmds), "commands")
