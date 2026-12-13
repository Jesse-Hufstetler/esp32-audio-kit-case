# Using SolidCraft from scripts

SolidCraft (v0.61) has a GUI and `solidcraft-cli`. The generator writes a command script, `{"commands":[{"command":ID,"params":{...}}]}`, which the CLI runs.

```powershell
solidcraft-cli run script.json --save model.sc --results --quiet   # build a model
solidcraft-cli run export.json --in model.sc --quiet               # run extra commands on a saved model
solidcraft-cli eval model.sc --json-out report.json --quiet        # bodies, volumes, closed? timeline errors?
```

## Commands used

`solid.box`, `solid.cylinder` (`operation` new/join/cut, `targets` for cuts), `solid.fillet`, `solid.chamfer` (select edges by a point on the edge: `edges: [[x, y, z]]`), `sketch.create`, `sketch.line`, `sketch.text`, `sketch.finish`, `solid.extrude` (`operation: cut`, `direction: negative` engraves), `file.export_3mf`, `file.export_step`, `inspect.interference`, `appearance.assign`.

## Text and sketch planes

- `sketch.text` params: `at`, `align`, `vertical_align`, `angle`, `height` (about the capital height), `font` (family name **or a font file path**), `text`.
- The built-in font has no bold face, so use an installed font by path, e.g. `C:\Windows\Fonts\arialbd.ttf` or `ariblk.ttf`.
- Sketch plane options: `"XY"` / `"XZ"` / `"YZ"` or a custom plane `{"origin": [...], "x_dir": [...], "y_dir": [...]}` whose normal is `x_dir x y_dir`. To make text readable from outside a wall, choose `x_dir`/`y_dir` so the text reads left-to-right as seen from outside.
- To engrave several glyphs, one sketch per text works; selecting individual profiles by a point failed in testing.
- A sketch with a rectangle plus text inside it cuts the rectangle with the text left standing, which gives the "inverted" label look.

## Gotchas

- 3MF export writes parts at their assembled positions, so slicers import them as one merged object. `src/layout_3mf.py` fixes that.
- Labelled models build slowly when each label is built from many tiny boxes (a pixel-font version took about 10 minutes); real text builds the same case in under a minute.
- `inspect.interference` reports overlaps between bodies; handy for checking parts against a stand-in board.
- The optional GUI bridge (`tools/solidcraft_bridge.ps1`) lets a script open a file in the running GUI and take screenshots; enable *Preferences > Assistant > Let AI agents connect* first.