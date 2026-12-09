"""Vista 3D della tutina: i pezzi del cartamodello avvolti su un corpo con le misure di tutina.py.
Mappa (x,y) del pezzo -> punto sul corpo conservando la lunghezza d'arco (come un tessuto non elastico).
Esce: vista3d.html (pagina con three.js, si ruota col dito).
"""
import io, contextlib, json
import numpy as np, trimesh
from shapely.geometry import Polygon
from scipy.interpolate import PchipInterpolator
with contextlib.redirect_stdout(io.StringIO()):
    import tutina as T

R_FRONT, R_WAIST, R_HIP = .80, .72, .78
ratio = PchipInterpolator([T.Y_HIP-10, T.Y_HIP, T.Y_ILI, 0, T.Y_APEX, T.Y_APEX+10][::1], [R_HIP, R_HIP, .75, R_WAIST, R_FRONT, R_FRONT])
BLEND_H = 2.5; D_LEG = 8.5; LEG_R = .92; OFFS = .3          # cm: spessore del tessuto sopra il corpo

def ell_table(r, tmax=2*np.pi, n=1500):
    t = np.linspace(0, tmax, n); x = np.cos(t); z = r*np.sin(t)       # semiassi 1 e r (param. t=0: punto di partenza)
    ds = np.hypot(np.diff(np.sin(t)), np.diff(r*np.cos(t))); s = np.concatenate([[0], np.cumsum(ds)]); return t, s
def arc_to_t(r, s_unit):                                           # s in unita' (a=1): ritorna t, supporta s<0 per simmetria
    t, s = ell_table(r); sg = np.sign(s_unit); return sg*np.interp(abs(s_unit), s, t)

def torso_map(x, y, front, off=0.0):
    C = 2*(float(T.Fp["fx"](min(y, T.Y_APEX+5))) + float(T.Bp["fx"](min(y, T.Y_APEX+2.5))))
    r = float(ratio(np.clip(y, T.Y_HIP-10, T.Y_APEX+10)))
    t_, s_ = ell_table(r); per = s_[-1]; a = C/per                    # a tale che il perimetro = C
    t = arc_to_t(r, x/a)                                              # t=0 al centro (davanti o dietro)
    X, Z = (a-off)*np.sin(t), (r*a-off)*np.cos(t)
    return np.array([X, y, Z if front else -Z])

def leg_map(x, y, front):
    yy = max(min(y, T.Y_CR), T.Y_HEM)
    fr = (yy-T.Y_CR)/(T.Y_HEM-T.Y_CR)
    def inseam(P): return P["x_cr"] + (P["x_hem_in"]-P["x_cr"])*fr
    lf = float(T.Fp["fx"](yy)) - inseam(T.Fp); lb = float(T.Bp["fx"](yy)) - inseam(T.Bp)
    per_c = lf + lb; r = LEG_R
    t_, s_ = ell_table(r); a = per_c/s_[-1]
    s = x - inseam(T.Fp if front else T.Bp)
    t = arc_to_t(r, s/a)                                              # da punto mediale
    Xl, Zl = -(a+OFFS)*np.cos(t), (r*a+OFFS)*np.sin(t)
    return np.array([D_LEG + Xl, y, Zl if front else -Zl])

def smooth(u): u = np.clip(u, 0, 1); return u*u*(3-2*u)
def garment(x, y, front):
    w = smooth((T.Y_CR + BLEND_H/2 - y)/BLEND_H)
    P0 = torso_map(x, y, front, off=-OFFS); 
    if w <= 0: return P0
    return (1-w)*P0 + w*leg_map(x, y, front)

def mesh_for(outline, front):
    poly = Polygon(outline).buffer(0)
    v, f = trimesh.creation.triangulate_polygon(poly, engine="earcut")
    v, f = trimesh.remesh.subdivide_to_size(np.column_stack([v, np.zeros(len(v))]), f, max_edge=1.6)
    v = v[:, :2]
    return np.array([garment(x, y, front) for x, y in v]), f

def outline3d(poly_pts, front, n=3):
    return np.array([garment(x, y, front) for x, y in poly_pts])

out = {"pieces": {}, "lines": {}}
for name, outl, front in (("front", T.Fo, True), ("back", T.Bo, False)):
    V, Fc = mesh_for(outl, front)
    out["pieces"][name] = {"v": np.round(V, 2).ravel().tolist(), "f": Fc.ravel().tolist()}
    out["lines"][name] = np.round(outline3d(outl, front), 2).tolist()
    darts = T.dF if front else T.dB
    out["lines"][name + "_darts"] = [np.round(outline3d(d, front), 2).tolist() for d in darts]

# manichino: tronco + due gambe, anelli ellittici
def ring_torso(y):
    C = 2*(float(T.Fp["fx"](min(y, T.Y_APEX+5))) + float(T.Bp["fx"](min(y, T.Y_APEX+2.5))))
    r = float(ratio(np.clip(y, T.Y_HIP-10, T.Y_APEX+10))); a = C/ell_table(r)[1][-1]
    u = np.linspace(0, 2*np.pi, 56, endpoint=False); return np.column_stack([(a-.1)*np.sin(u), np.full_like(u, y), (r*a-.1)*np.cos(u)])
def ring_leg(y, side):
    fr = (y-T.Y_CR)/(T.Y_HEM-T.Y_CR)
    per = (float(T.Fp["fx"](y)) - (T.Fp["x_cr"]+(T.Fp["x_hem_in"]-T.Fp["x_cr"])*fr)) + (float(T.Bp["fx"](y)) - (T.Bp["x_cr"]+(T.Bp["x_hem_in"]-T.Bp["x_cr"])*fr))
    a = per/ell_table(LEG_R)[1][-1]; u = np.linspace(0, 2*np.pi, 40, endpoint=False)
    return np.column_stack([side*(D_LEG + (a-.1)*np.sin(u)), np.full_like(u, y), (LEG_R*a-.1)*np.cos(u)])
def loft(rings):
    n = len(rings[0]); V = np.vstack(rings); F = []
    for k in range(len(rings)-1):
        for i in range(n):
            a, b = k*n+i, k*n+(i+1) % n; c, d = (k+1)*n+i, (k+1)*n+(i+1) % n; F += [[a, b, c], [b, d, c]]
    return V, np.array(F)
ys_t = np.linspace(T.Y_CR+1.5, T.Y_APEX+6.5, 40)
ys_l = np.linspace(T.Y_CR+4, T.Y_HEM-.3, 14)
body = []
for V, Fc in (loft([ring_torso(y) for y in ys_t]), loft([ring_leg(y, 1) for y in ys_l]), loft([ring_leg(y, -1) for y in ys_l])):
    body.append({"v": np.round(V, 2).ravel().tolist(), "f": Fc.ravel().tolist()})
out["body"] = body
out["lines"]["zip"] = np.round(np.array([garment(0.0, y, False) for y in np.linspace(T.Bo[0][1], T.Y_CR+9, 40)]), 2).tolist()
# specchio sinistro: stessa cosa con X cambiato di segno (fatto nella pagina)
html = open("vista3d.template.html", encoding="utf-8").read().replace("__DATA__", json.dumps(out, separators=(",", ":")))
open("vista3d.html", "w", encoding="utf-8").write(html)
print("ok", len(html)//1024, "KB", {k: len(v["f"])//3 for k, v in out["pieces"].items()})
