"""Lay out a SolidCraft-exported case 3MF for printing: Base as-is, Lid flipped (top plate down), Caps flipped (pad down),
every part sitting on z=0, side by side on the bed. Usage: python layout_3mf.py in.3mf out.3mf"""
import re, sys, zipfile
src, dst = sys.argv[1], sys.argv[2]
zin = zipfile.ZipFile(src)
model = zin.read("3D/3dmodel.model").decode("utf-8")
vre = re.compile(r'<vertex x="([^"]*)" y="([^"]*)" z="([^"]*)"')
ore = re.compile(r'(<object id="\d+" type="model" name="(\w+)">)(.*?)(</object>)', re.S)
parts = []
for m in ore.finditer(model):
    pts = [tuple(map(float, g)) for g in vre.findall(m.group(3))]
    parts.append((m.group(2), pts))
def flip(p): return (p[0], -p[1], -p[2])
xf = {}
for name, pts in parts:
    xf[name] = [flip(p) for p in pts] if (name == "Lid" or name.startswith("Hat")) else pts
def bb(pts):
    xs, ys, zs = zip(*pts); return min(xs), min(ys), min(zs), max(xs), max(ys), max(zs)
# layout (bed centre 128,128): Base | Lid in a row, caps in a row below
gap = 6.0
big = [n for n in ("Base", "Lid") if n in xf]; bws = [bb(xf[n]) for n in big]
W = sum(b[3]-b[0] for b in bws) + gap*(len(bws)-1); H = max(b[4]-b[1] for b in bws)
capn = sorted(n for n in xf if n.startswith("Cap")); hatn = sorted(n for n in xf if n.startswith("Bracket"))
cb = [bb(xf[n]) for n in capn]; cw = max(b[3]-b[0] for b in cb) + 4
ox, oy = 128 - W/2, 128 - (H + 8 + cb[0][4]-cb[0][1])/2
pos = {}; _x = ox
for n, b in zip(big, bws): pos[n] = (_x, oy); _x += (b[3]-b[0]) + gap
for i, n in enumerate(capn): pos[n] = (128 - cw*len(capn)/2 + i*cw, oy + H + 8)
for i, n in enumerate(hatn): pos[n] = (128 - (bb(xf[n])[3]-bb(xf[n])[0])/2, oy + H + 8 + 11)
out = {}
for name, pts in xf.items():
    b = bb(pts); tx, ty = pos[name][0]-b[0], pos[name][1]-b[1]; tz = -b[2]
    out[name] = [(x+tx, y+ty, z+tz) for x, y, z in pts]
def sub(m):
    it = iter(out[m.group(2)])
    body = vre.sub(lambda _: '<vertex x="%.5f" y="%.5f" z="%.5f"' % next(it), m.group(3))
    return m.group(1) + body + m.group(4)
new = ore.sub(sub, model)
with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zo:
    for i in zin.infolist():
        zo.writestr(i.filename, new.encode("utf-8") if i.filename == "3D/3dmodel.model" else zin.read(i.filename))
for n, p in out.items():
    b = bb(p); print("%-5s x %.1f..%.1f  y %.1f..%.1f  z %.1f..%.1f" % (n, b[0], b[3], b[1], b[4], b[2], b[5]))
