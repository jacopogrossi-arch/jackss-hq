"""Pannello DAVANTI del tubino dalle forme ricalcate nel figurino, in scala sulle misure di Jacopo.
Usa lab.npy/comps.json di estrai_disegno.py. Esce: tubino-davanti.stl/.3mf + anteprime.
Misure (cm): lunghezza seno 26, larghezza seno 19, petto 90, torace 82, vita 68, fianchi 98, cosce 58.
Texture: linee fluide a rilievo (curve di livello che seguono le nervature).
"""
import json, numpy as np, cv2, trimesh
from scipy.spatial import Voronoi
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import unary_union
import matplotlib; matplotlib.use("Agg")

THK, RISE, LINE_W, LINE_STEP = 2.0, 0.9, 1.2, 3.8       # base, altezza linee, larghezza, passo (mm)
CUP_CELL, CUP_RIB, CUP_EDGE = 30.0, 22.0, 12.0           # coppe: stesso stile del corpetto (buchi + nervature larghe)
MID = 345                                               # asse centrale nel disegno (px)
# misure -> metà larghezza del pannello davanti (mm) = circonferenza/2/2
HALF = dict(petto=900/4, torace=820/4, vita=680/4, fianchi=980/4, cosce=580/2)
CUP_LEN = 260.0                                         # lunghezza seno 26 cm = altezza delle coppe

lab = np.load("lab.npy"); comps = json.load(open("comps.json")); Hh, Ww = lab.shape
border = set(np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]])) - {0}
structure = {c[0] for c in comps if c[1] > 50000}
cups = {c[0] for c in comps if c[1] > 15000 and c[3] < 300 and c[0] not in structure}
holes = {c[0] for c in comps} - structure - cups
mask = lambda ids: np.isin(lab, list(ids)).astype(np.uint8)
bg = np.isin(lab, list(border)).astype(np.uint8)
dil = lambda m: cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
solid = ((1 - dil(bg)) * (1 - dil(mask(holes))) * (1 - dil(mask(cups)))).astype(np.uint8)
n, cl, st, _ = cv2.connectedComponentsWithStats(solid)
solid = (cl == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype(np.uint8)
cupm = dil(mask(cups))

# ---- mappa disegno -> millimetri (scala per fasce, sulle misure)
sil = (solid | cupm).astype(bool); half_px = np.zeros(Hh)
for y in range(Hh):
    xs = np.nonzero(sil[y])[0]; half_px[y] = max(abs(xs.min()-MID), abs(xs.max()-MID)) if len(xs) else 0
from scipy.ndimage import median_filter; half_px = median_filter(half_px, size=15)
ys_ = np.nonzero(sil.any(1))[0]; y_top, y_bot = int(ys_.min()), int(ys_.max())
y_cupmid, y_cupend = 190, 300
y_waist = 350 + int(np.argmin(half_px[350:600])); y_hip = 700 + int(np.argmax(half_px[700:1100]))
print("righe:", y_top, y_cupmid, y_cupend, y_waist, y_hip, y_bot)
Ylm = [y_top, y_cupend, y_waist, y_hip, y_bot]; Zlm = [0, CUP_LEN, CUP_LEN+110, CUP_LEN+110+200, CUP_LEN+110+200+220]
Kl = [y_cupmid, y_cupend, y_waist, y_hip, y_bot]
Kv = [HALF["petto"], HALF["torace"], HALF["vita"], HALF["fianchi"], HALF["cosce"]]
Kv = [v/half_px[y] for v, y in zip(Kv, Kl)]
H_TOT = Zlm[-1]
def to_mm(p): return ((p[0]-MID)*np.interp(p[1], Kl, Kv), H_TOT - np.interp(p[1], Ylm, Zlm))

def polys(m, eps=1.2):
    cs, hier = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); out = []
    for i, c in enumerate(cs):
        if hier[0][i][3] != -1 or len(c) < 8: continue
        ext = [to_mm(p[0]) for p in cv2.approxPolyDP(c, eps, True)]; hs, j = [], hier[0][i][2]
        while j != -1:
            if len(cs[j]) >= 8: hs.append([to_mm(p[0]) for p in cv2.approxPolyDP(cs[j], eps, True)])
            j = hier[0][j][0]
        pg = Polygon(ext, hs).buffer(0)
        if pg.area > 20: out.append(pg)
    return unary_union(out)
geoms_of = lambda g: list(g.geoms) if g.geom_type in ("MultiPolygon", "GeometryCollection") else [g]

body = polys(solid)
cup_shapes = polys(cupm)

# ---- coppe: stesso linguaggio del corpetto = superficie piena con buchi irregolari e nervature larghe
def organic_cup(poly, seed):
    rng = np.random.default_rng(seed); minx, miny, maxx, maxy = poly.bounds
    inner = poly.buffer(-CUP_EDGE); pts = []
    for _ in range(30000):
        p = (rng.uniform(minx, maxx), rng.uniform(miny, maxy))
        if inner.contains(Point(p)) and all((p[0]-q[0])**2+(p[1]-q[1])**2 > CUP_CELL**2 for q in pts): pts.append(p)
    pts = np.array(pts); cx0, cy0 = poly.centroid.x, poly.centroid.y; far = np.array([[cx0+1500*np.cos(a), cy0+1500*np.sin(a)] for a in np.linspace(0, 2*np.pi, 72, endpoint=False)])
    for _ in range(2):                                   # Lloyd: celle piu' regolari
        v = Voronoi(np.vstack([pts, far])); new = []
        for i in range(len(pts)):
            r = v.regions[v.point_region[i]]
            if -1 in r or not r: new.append(pts[i]); continue
            c = Polygon(v.vertices[r]).convex_hull.centroid; new.append((c.x, c.y))
        pts = np.array(new)
    v = Voronoi(np.vstack([pts, far])); hs = []
    for i in range(len(pts)):
        r = v.regions[v.point_region[i]]
        if -1 in r or not r: continue
        cell = Polygon(v.vertices[r]).convex_hull.buffer(-CUP_RIB/2).buffer(-3).buffer(3)      # buco arrotondato
        cell = cell.intersection(inner)
        if cell.area > 150: hs.append(cell)
    return poly.difference(unary_union(hs)), len(hs)
cup_geoms = []
for i, g in enumerate(geoms_of(cup_shapes)):
    best = max((organic_cup(g, sd) for sd in range(5, 25)), key=lambda t: t[1])   # il disegno con piu' buchi
    cup_geoms.append(best[0]); print("coppa", i, "buchi:", best[1])

shape = unary_union([body.buffer(2.0)] + [c.buffer(2.0) for c in cup_geoms]).buffer(-2.0).buffer(0)
gs = [g for g in geoms_of(shape) if g.geom_type == "Polygon" and g.area > 10]

# ---- rilievo: linee fluide = curve di livello a distanza costante dal bordo (seguono le nervature)
lines = []
d = 1.4
while d < 250:
    inner = shape.buffer(-d).buffer(-1.0).buffer(1.0)          # leggermente smussate => curve piu' fluide
    if inner.is_empty: break
    lines.append(inner.boundary.buffer(LINE_W/2)); d += LINE_STEP
ridge_zone = unary_union(lines).intersection(shape.buffer(-0.5))
base = [trimesh.creation.extrude_polygon(g, THK) for g in gs]
ridges = [trimesh.creation.extrude_polygon(g, RISE) for g in geoms_of(ridge_zone) if g.geom_type == "Polygon" and g.area > 1]
for r in ridges: r.apply_translation([0, 0, THK - 0.01])
mesh = trimesh.boolean.union(base + ridges, engine="manifold")
mesh.export("tubino-davanti.stl"); mesh.export("tubino-davanti.3mf")
thin = shape.difference(shape.buffer(-1.5).buffer(1.5))
print("pezzi:", len(gs), "watertight:", mesh.is_watertight, "ingombro mm:", mesh.extents.round(0),
      "volume cm3:", round(mesh.volume/1000, 1), "aree sottili:", round(thin.area))

# ---- anteprime: piatta e con luce radente
import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(6, 9))
for g in gs:
    x, y = g.exterior.xy; ax.fill(x, y, color="#9fb6c8")
    for i in g.interiors: x, y = i.xy; ax.fill(x, y, color="white")
ax.set_aspect("equal"); ax.axis("off"); fig.savefig("anteprima-tubino.png", dpi=140, bbox_inches="tight")
PPM = 3; minx, miny, maxx, maxy = shape.bounds; Wp, Hp = int((maxx-minx)*PPM)+20, int((maxy-miny)*PPM)+20
px = lambda p: (int((p[0]-minx)*PPM)+10, int((maxy-p[1])*PPM)+10)
def fill(geom, val, z):
    m = np.zeros((Hp, Wp), np.uint8)
    for g in geoms_of(geom):
        if g.geom_type != "Polygon": continue
        t = np.zeros((Hp, Wp), np.uint8)
        cv2.fillPoly(t, [np.array([px(p) for p in g.exterior.coords])], 1)
        for i in g.interiors: cv2.fillPoly(t, [np.array([px(p) for p in i.coords])], 0)
        m |= t
    z[m == 1] = val
z = np.full((Hp, Wp), -5.0, np.float32); fill(shape, THK, z); fill(ridge_zone, THK+RISE, z)
zs = cv2.GaussianBlur(z, (0, 0), 0.7); gy, gx = np.gradient(zs*PPM)
shade = np.clip(0.62 - 0.9*gx*0.7 + 0.9*gy*0.7, 0.15, 1.0)
img = np.full((Hp, Wp, 3), 255, np.uint8); on = z > 0
img[on] = (np.clip(shade[on, None]*np.array([159, 182, 200])/255*1.25, 0, 1)*255).astype(np.uint8)
cv2.imwrite("anteprima-rilievo.png", img[:, :, ::-1])
cv2.imwrite("anteprima-rilievo-dettaglio.png", cv2.resize(img[int(Hp*0.0):int(Hp*0.4), int(Wp*0.05):int(Wp*0.65), ::-1], None, fx=1.5, fy=1.5))
