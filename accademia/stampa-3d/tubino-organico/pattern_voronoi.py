"""Campione del pattern organico (Voronoi) per il tubino stampato in 3D.
Pannello piatto 160 x 220 mm, sagoma a clessidra (busto -> vita -> fianchi),
celle piccole in alto e piu' grandi in basso, nervature 3 mm, spessore 2 mm.
Esce: pattern-campione.stl / .3mf / anteprima.png   (unita' mm)
"""
import numpy as np, trimesh
from scipy.spatial import Voronoi
from shapely.geometry import LineString, Polygon
from shapely.ops import unary_union
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

RIB, THK, SEED = 3.0, 2.0, 7
W, H = 160.0, 220.0
rng = np.random.default_rng(SEED)

# sagoma: larga sopra, stretta in vita (y=110), larga sotto
ys = np.linspace(0, H, 60)
half = 80 - 22*np.exp(-((ys-110)/45)**2)          # semi-larghezza
outline = Polygon([(80-h, y) for h, y in zip(half, ys)] + [(80+h, y) for h, y in zip(half[::-1], ys[::-1])])

# semi con densita' variabile: distanza minima cresce verso il basso (r 9 -> 20 mm)
def rmin(y): return 9 + 11*(1 - y/H)**0 * (1 - y/H) if False else 9 + 11*(1 - y/H)
pts = []
for _ in range(60000):
    p = (rng.uniform(-10, W+10), rng.uniform(-10, H+10))
    r = rmin(p[1])
    if all((p[0]-q[0])**2+(p[1]-q[1])**2 > r*r for q in pts): pts.append(p)
pts = np.array(pts)

def edges(pts):
    far = np.array([[-500,-500],[700,-500],[-500,700],[700,700]])
    v = Voronoi(np.vstack([pts, far]))
    return [LineString(v.vertices[r]) for r in v.ridge_vertices if -1 not in r]

for _ in range(3):                                   # Lloyd: celle piu' regolari
    v = Voronoi(np.vstack([pts, [[-500,-500],[700,-500],[-500,700],[700,700]]]))
    new = []
    for i in range(len(pts)):
        reg = v.regions[v.point_region[i]]
        if -1 in reg or not reg: new.append(pts[i]); continue
        c = Polygon(v.vertices[reg]).centroid; new.append((c.x, c.y))
    pts = np.array(new)

net = unary_union([e.buffer(RIB/2, cap_style=1) for e in edges(pts)])
frame = outline.buffer(0).difference(outline.buffer(-RIB*1.2))   # bordo pieno
shape = unary_union([net.intersection(outline), frame]).buffer(0.4).buffer(-0.4)

geoms = list(shape.geoms) if shape.geom_type == "MultiPolygon" else [shape]
mesh = trimesh.util.concatenate([trimesh.creation.extrude_polygon(g, THK) for g in geoms if g.area > 4])
mesh.export("pattern-campione.stl"); mesh.export("pattern-campione.3mf")
print("watertight:", mesh.is_watertight, "volume cm3:", round(mesh.volume/1000, 2),
      "bbox mm:", mesh.extents.round(1), "celle:", len(pts))

fig, ax = plt.subplots(figsize=(5, 7))
for g in geoms:
    x, y = g.exterior.xy; ax.fill(x, y, color="#9fb6c8")
    for i in g.interiors: x, y = i.xy; ax.fill(x, y, color="white")
ax.set_aspect("equal"); ax.axis("off"); fig.savefig("anteprima.png", dpi=150, bbox_inches="tight")
