"""Pannello DAVANTI del tubino dalle forme ricalcate nel figurino.
Usa lab.npy/comps.json di estrai_disegno.py. Esce: tubino-davanti.stl/.3mf, anteprima-tubino.png
Scala provvisoria (mm per pixel del figurino): SX, SY. Da rifare con le misure vere.
"""
import json, numpy as np, cv2, trimesh
from shapely.geometry import Polygon, LineString, MultiPolygon
from shapely.ops import unary_union
from shapely import affinity
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt

SX, SY, THK, RIB = 0.8, 0.5, 2.0, 3.0
lab = np.load("lab.npy"); comps = json.load(open("comps.json"))
Hh, Ww = lab.shape
border = set(np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]])) - {0}
structure = {c[0] for c in comps if c[1] > 50000}
cups = {c[0] for c in comps if c[1] > 15000 and c[3] < 300 and c[0] not in structure}
holes = {c[0] for c in comps} - structure - cups
def mask(ids): return np.isin(lab, list(ids)).astype(np.uint8)
bg = np.isin(lab, list(border)).astype(np.uint8)
k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))        # raggio 3 px: centro del tratto
dil = lambda m: cv2.dilate(m, k)
solid = ((1 - dil(bg)) * (1 - dil(mask(holes))) * (1 - dil(mask(cups)))).astype(np.uint8)
# tieni solo la figura (componente connessa grande, via segni sparsi)
n, cl, st, _ = cv2.connectedComponentsWithStats(solid)
big = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]); solid = (cl == big).astype(np.uint8)

def to_mm(p): return (p[0]*SX, (Hh - p[1])*SY)
def polys(m, eps=1.2):
    cs, hier = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    out = []
    for i, c in enumerate(cs):
        if hier[0][i][3] != -1 or len(c) < 8: continue
        ext = [to_mm(p[0]) for p in cv2.approxPolyDP(c, eps, True)]
        hs, j = [], hier[0][i][2]
        while j != -1:
            if len(cs[j]) >= 8: hs.append([to_mm(p[0]) for p in cv2.approxPolyDP(cs[j], eps, True)])
            j = hier[0][j][0]
        pg = Polygon(ext, hs).buffer(0)
        if pg.area > 20: out.append(pg)
    return unary_union(out)

body = polys(solid)
# coppe: stesso pattern organico del corpetto (celle Voronoi irregolari, nervature spesse)
from scipy.spatial import Voronoi
CUP_RIB, CUP_CELL = 4.5, 18.0
def organic(poly, seed):
    rng = np.random.default_rng(seed); minx, miny, maxx, maxy = poly.bounds; pts = []
    for _ in range(20000):
        p = (rng.uniform(minx, maxx), rng.uniform(miny, maxy))
        if poly.buffer(-CUP_RIB).contains(__import__("shapely").geometry.Point(p)) and all((p[0]-q[0])**2+(p[1]-q[1])**2 > CUP_CELL**2 for q in pts): pts.append(p)
    pts = np.array(pts); far = np.array([[-900, -900], [900, -900], [-900, 900], [900, 900]])
    for _ in range(2):
        v = Voronoi(np.vstack([pts, far])); new = []
        for i in range(len(pts)):
            r = v.regions[v.point_region[i]]
            if -1 in r or not r: new.append(pts[i]); continue
            c = Polygon(v.vertices[r]).centroid; new.append((c.x, c.y))
        pts = np.array(new)
    v = Voronoi(np.vstack([pts, far]))
    net = unary_union([LineString(v.vertices[r]).buffer(CUP_RIB/2) for r in v.ridge_vertices if -1 not in r])
    rim = poly.difference(poly.buffer(-CUP_RIB*1.1))
    return unary_union([net.intersection(poly), rim])
cup_shapes = polys(dil(mask(cups)))
cup_geoms = [organic(g, 3+i) for i, g in enumerate(cup_shapes.geoms if cup_shapes.geom_type == "MultiPolygon" else [cup_shapes])]
shape = unary_union([body.buffer(0.3)] + [c.buffer(0.3) for c in cup_geoms]).buffer(-0.3).buffer(0)
gs = list(shape.geoms) if shape.geom_type == "MultiPolygon" else [shape]
gs = [g for g in gs if g.area > 10]

# ---- rilievo: base piatta + bordo rialzato lungo ogni cella + puntini (texture "brinata")
RISE, DOT_R, DOT_STEP = 0.9, 1.2, 5.5
base = [trimesh.creation.extrude_polygon(g, THK) for g in gs]
ridge_zone = shape.buffer(-0.8).difference(shape.buffer(-2.4))          # fascia 1.6 mm sul bordo
ridges = [trimesh.creation.extrude_polygon(g, RISE) for g in (ridge_zone.geoms if ridge_zone.geom_type == "MultiPolygon" else [ridge_zone]) if g.area > 2]
for r in ridges: r.apply_translation([0, 0, THK - 0.01])
flat = shape.buffer(-3.2)                                              # dove c'e' spazio per i puntini
rng = np.random.default_rng(11); dots = []; dot_info = []; minx, miny, maxx, maxy = shape.bounds
yy = miny
from shapely.geometry import Point
row = 0
while yy < maxy:
    xx = minx + (DOT_STEP/2 if row % 2 else 0)
    while xx < maxx:
        px, py = xx + rng.uniform(-1, 1), yy + rng.uniform(-1, 1)
        if flat.contains(Point(px, py)):
            s_ = trimesh.creation.icosphere(subdivisions=1, radius=DOT_R*rng.uniform(0.8, 1.15))
            dot_info.append((px, py, s_.extents[0]/2)); s_.apply_scale([1, 1, 0.75]); s_.apply_translation([px, py, THK]); dots.append(s_)
        xx += DOT_STEP
    yy += DOT_STEP*0.866; row += 1
parts = base + ridges + dots
mesh = trimesh.boolean.union(parts, engine="manifold")
mesh.export("tubino-davanti.stl"); mesh.export("tubino-davanti.3mf")
# nervature piu' sottili di 3 mm
thin = shape.difference(shape.buffer(-1.5).buffer(1.5))
print("pezzi:", len(gs), "watertight:", mesh.is_watertight, "puntini:", len(dots), "ingombro mm:", mesh.extents.round(1),
      "volume cm3:", round(mesh.volume/1000, 1), "aree sottili <3mm (mm2):", round(thin.area))
fig, ax = plt.subplots(figsize=(6, 9))
for g in gs:
    x, y = g.exterior.xy; ax.fill(x, y, color="#9fb6c8")
    for i in g.interiors: x, y = i.xy; ax.fill(x, y, color="white")
ax.set_aspect("equal"); ax.axis("off"); fig.savefig("anteprima-tubino.png", dpi=140, bbox_inches="tight")

# ---- anteprima del rilievo (mappa delle altezze con luce radente da sinistra-alto)
PPM = 4
minx, miny, maxx, maxy = shape.bounds
Wp, Hp = int((maxx-minx)*PPM)+20, int((maxy-miny)*PPM)+20
def px(pt): return (int((pt[0]-minx)*PPM)+10, int((maxy-pt[1])*PPM)+10)
def fill(geom, val, z):
    m = np.zeros((Hp, Wp), np.uint8)
    for g in (geom.geoms if geom.geom_type == "MultiPolygon" else [geom]):
        cv2.fillPoly(m, [np.array([px(p) for p in g.exterior.coords])], 1)
        for i in g.interiors: cv2.fillPoly(m, [np.array([px(p) for p in i.coords])], 0)
    z[m == 1] = val
z = np.full((Hp, Wp), -5.0, np.float32); fill(shape, THK, z)
zr = z.copy(); fill(ridge_zone, THK+RISE, zr); z = zr
yy_, xx_ = np.mgrid[0:Hp, 0:Wp]
for (cx, cy, r) in dot_info:
    c = px((cx, cy)); R = r*PPM; box = (slice(max(c[1]-int(R)-1, 0), c[1]+int(R)+2), slice(max(c[0]-int(R)-1, 0), c[0]+int(R)+2))
    d2 = ((xx_[box]-c[0])**2 + (yy_[box]-c[1])**2)/R**2
    h = THK + r*0.75*np.sqrt(np.clip(1-d2, 0, 1)); h[d2 > 1] = 0
    z[box] = np.maximum(z[box], h)
zs = cv2.GaussianBlur(z, (0, 0), 0.8)
gy, gx = np.gradient(zs*PPM)
shade = np.clip(0.62 - 0.9*gx*0.7 + 0.9*gy*0.7, 0.15, 1.0)
img = np.full((Hp, Wp, 3), 255, np.uint8); on = z > 0
base = np.array([159, 182, 200])/255
img[on] = (np.clip(shade[on, None]*base*1.25, 0, 1)*255).astype(np.uint8)
cv2.imwrite("anteprima-rilievo.png", img[:, :, ::-1])
cv2.imwrite("anteprima-rilievo-dettaglio.png", cv2.resize(img[int(Hp*0.08):int(Hp*0.38), int(Wp*0.1):int(Wp*0.6), ::-1], None, fx=1.6, fy=1.6))
