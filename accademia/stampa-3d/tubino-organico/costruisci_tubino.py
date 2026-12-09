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
# coppe: reticolo a triangoli (lato 24 mm) dentro la sagoma, bordo pieno
cup_shapes = polys(dil(mask(cups)))
def lattice(poly, side=24.0):
    minx, miny, maxx, maxy = poly.bounds; ls = []
    h = side*np.sqrt(3)/2
    for ang in (0, 60, 120):
        L = LineString([(-400, 0), (400, 0)])
        for t in np.arange(-500, 500, h):
            ls.append(affinity.translate(affinity.rotate(L, ang, origin=(0, 0)), minx+ (maxx-minx)/2, miny+(maxy-miny)/2 + t if ang == 0 else 0)
                      if False else affinity.rotate(affinity.translate(L, 0, t), ang, origin=(0, 0)))
    cx, cy = (minx+maxx)/2, (miny+maxy)/2
    net = unary_union([affinity.translate(l, cx, cy).buffer(RIB/2) for l in ls])
    rim = poly.difference(poly.buffer(-RIB*1.1))
    return unary_union([net.intersection(poly), rim])
cup_geoms = [lattice(g) for g in (cup_shapes.geoms if cup_shapes.geom_type == "MultiPolygon" else [cup_shapes])]
shape = unary_union([body.buffer(0.3)] + [c.buffer(0.3) for c in cup_geoms]).buffer(-0.3).buffer(0)
gs = list(shape.geoms) if shape.geom_type == "MultiPolygon" else [shape]
gs = [g for g in gs if g.area > 10]

mesh = trimesh.util.concatenate([trimesh.creation.extrude_polygon(g, THK) for g in gs])
mesh.export("tubino-davanti.stl"); mesh.export("tubino-davanti.3mf")
# nervature piu' sottili di 3 mm
thin = shape.difference(shape.buffer(-1.5).buffer(1.5))
print("pezzi:", len(gs), "watertight:", mesh.is_watertight, "ingombro mm:", mesh.extents.round(0),
      "volume cm3:", round(mesh.volume/1000, 1), "aree sottili <3mm (mm2):", round(thin.area))
fig, ax = plt.subplots(figsize=(6, 9))
for g in gs:
    x, y = g.exterior.xy; ax.fill(x, y, color="#9fb6c8")
    for i in g.interiors: x, y = i.xy; ax.fill(x, y, color="white")
ax.set_aspect("equal"); ax.axis("off"); fig.savefig("anteprima-tubino.png", dpi=140, bbox_inches="tight")
