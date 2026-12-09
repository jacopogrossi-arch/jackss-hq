"""Vista 3D della tutina: i pezzi del cartamodello avvolti su un corpo con le misure di tutina.py.
Sezioni DIVERSE davanti/dietro: per ogni altezza si trova un corpo (semiasse laterale a, profondita' davanti Df,
dietro Db) tale che l'arco davanti = larghezza del pezzo davanti e l'arco dietro = larghezza del pezzo dietro;
la ripartizione davanti/dietro segue il corpo vero (seno avanti, sedere dietro, pancia piatta).
Gambe coniche (si restringono verso l'orlo), appaiate, con sezione ovale. Esce: vista3d.html.
"""
import io, contextlib, json
import numpy as np, trimesh
from shapely.geometry import Polygon
from scipy.interpolate import PchipInterpolator
from scipy.optimize import least_squares
with contextlib.redirect_stdout(io.StringIO()):
    import tutina as T

TOPY = min(T.YT_F, T.YT_B) - .3
GAP = 0.6                                                    # distanza tra le due gambe (meta') in cm
BLEND_H = 4.0
BODY_IN = 0.35                                               # il corpo sta poco dentro il tessuto

def quarter(a, b, n=240):
    t = np.linspace(0, np.pi/2, n); ds = np.hypot(a*np.cos(t), b*np.sin(t))
    return t, np.concatenate([[0], np.cumsum((ds[1:]+ds[:-1])/2*np.diff(t))])
def qlen(a, b): return quarter(a, b)[1][-1]
def fit(qF, qB, sf, r):                                      # r = profondita' totale / larghezza totale (proporzione del corpo)
    def res(p):
        a, Df, Db = p
        return [(qlen(a, Df)-qF)*10, (qlen(a, Db)-qB)*10, (Df/(Df+Db)-sf)*6, ((Df+Db)/(2*a)-r)*8]
    return least_squares(res, [(qF+qB)/2*.65, qF*.6, qB*.6], bounds=([4, 3, 3], [30, 30, 30])).x

# quota -> quota' della sezione torace davanti (seno in avanti, sedere indietro, pancia piatta)
SF = PchipInterpolator([T.Y_CR, T.Y_HIP, T.Y_ILI, 0, T.Y_UB, T.Y_APEX, TOPY+.5], [.42, .40, .43, .46, .52, .60, .54])
ysT = np.arange(T.Y_CR, TOPY+.01, .5)
RT = PchipInterpolator([T.Y_CR, T.Y_HIP, T.Y_ILI, 0, T.Y_UB, T.Y_APEX, TOPY+.5], [.72, .72, .68, .62, .70, .78, .74])   # profondita'/larghezza
tab = np.array([fit(float(T.Fp["fx"](y)), float(T.Bp["fx"](y)), float(SF(y)), float(RT(y))) for y in ysT])
A_T, DF_T, DB_T = (PchipInterpolator(ysT, tab[:, i]) for i in range(3))

def inseam(P, y):  return P["x_cr"] + (P["x_hem_in"]-P["x_cr"])*(y-T.Y_CR)/(T.Y_HEM-T.Y_CR)
ysL = np.linspace(T.Y_CR, T.Y_HEM, 18)
tabL = np.array([fit((float(T.Fp["fx"](y))-inseam(T.Fp, y))/2, (float(T.Bp["fx"](y))-inseam(T.Bp, y))/2, .5, 1.0) for y in ysL])
A_L, DF_L, DB_L = (PchipInterpolator(ysL[::-1], tabL[::-1, i]) for i in range(3))

def inv_arc(a, b, s):                                        # distanza d'arco dal punto "alto" (t=0) -> angolo t
    t, S = quarter(a, b, 300); return np.interp(min(max(s, 0), S[-1]), S, t)

def torso_pt(x, y, front):
    yc = float(np.clip(y, T.Y_CR, TOPY)); a = float(A_T(yc)); D = float(DF_T(yc) if front else DB_T(yc))
    t = np.sign(x)*inv_arc(a, D, abs(x))
    return np.array([a*np.sin(t), y, (1 if front else -1)*D*np.cos(t)])

def leg_pt(x, y, front):
    yc = float(np.clip(y, T.Y_HEM, T.Y_CR)); a = float(A_L(yc)); D = float(DF_L(yc) if front else DB_L(yc))
    P = T.Fp if front else T.Bp; s = x - inseam(P, yc); Q = qlen(a, D)
    t = -inv_arc(a, D, Q-s) if s < Q else inv_arc(a, D, s-Q)
    return np.array([GAP + a + a*np.sin(t), y, (1 if front else -1)*D*np.cos(t)])

def smooth(u): u = min(max(u, 0), 1); return u*u*(3-2*u)
def garment(x, y, front):
    w = smooth((T.Y_CR + BLEND_H/2 - y)/BLEND_H)
    if w <= 0: return torso_pt(x, y, front)
    if w >= 1: return leg_pt(x, y, front)
    return (1-w)*torso_pt(x, y, front) + w*leg_pt(x, y, front)

def mesh_for(outline, front):
    poly = Polygon(outline).buffer(0)
    v, f = trimesh.creation.triangulate_polygon(poly, engine="earcut")
    v, f = trimesh.remesh.subdivide_to_size(np.column_stack([v, np.zeros(len(v))]), f, max_edge=1.8)
    return np.array([garment(x, y, front) for x, y in v[:, :2]]), f

out = {"pieces": {}, "lines": {}}
for name, outl, front in (("front", T.Fo, True), ("back", T.Bo, False)):
    V, Fc = mesh_for(outl, front)
    out["pieces"][name] = {"v": np.round(V, 2).ravel().tolist(), "f": Fc.ravel().tolist()}
    out["lines"][name] = np.round([garment(x, y, front) for x, y in outl], 2).tolist()
    out["lines"][name + "_darts"] = [np.round([garment(x, y, front) for x, y in d], 2).tolist() for d in (T.dF if front else T.dB)]
out["lines"]["zip"] = np.round([garment(0.0, y, False) for y in np.linspace(T.Bo[0][1], T.Y_CR+9, 40)], 2).tolist()

# corpo: anelli con sezione davanti/dietro diversa
def ring_torso(y):
    yc = min(max(y, T.Y_CR), TOPY+3); a = float(A_T(yc))-BODY_IN; Df = float(DF_T(yc))-BODY_IN; Db = float(DB_T(yc))-BODY_IN
    u = np.linspace(0, 2*np.pi, 64, endpoint=False); c = np.cos(u)
    return np.column_stack([a*np.sin(u), np.full_like(u, y), np.where(c >= 0, Df, Db)*c])
def ring_leg(y):
    a = float(A_L(y))-BODY_IN; Df = float(DF_L(y))-BODY_IN; Db = float(DB_L(y))-BODY_IN
    u = np.linspace(0, 2*np.pi, 48, endpoint=False); c = np.cos(u)
    return np.column_stack([GAP + a + a*np.sin(u), np.full_like(u, y), np.where(c >= 0, Df, Db)*c])
def loft(rings):
    n = len(rings[0]); V = np.vstack(rings); F = []
    for k in range(len(rings)-1):
        for i in range(n):
            a, b = k*n+i, k*n+(i+1) % n; c, d = (k+1)*n+i, (k+1)*n+(i+1) % n; F += [[a, b, c], [b, d, c]]
    return V, np.array(F)
body = []
for V, Fc in (loft([ring_torso(y) for y in np.linspace(T.Y_CR+1.5, T.Y_APEX+6.5, 40)]),
              loft([ring_leg(y) for y in np.linspace(T.Y_CR+4, T.Y_HEM-.3, 18)])):
    body.append({"v": np.round(V, 2).ravel().tolist(), "f": Fc.ravel().tolist()})
out["body"] = body
for y in (T.Y_APEX, 0, T.Y_HIP, T.Y_CR):
    print(f"y={y:6.1f}  semiasse laterale {float(A_T(y)):.1f}  profondita' davanti {float(DF_T(y)):.1f}  dietro {float(DB_T(y)):.1f} cm")
html = open("vista3d.template.html", encoding="utf-8").read().replace("__DATA__", json.dumps(out, separators=(",", ":")))
open("vista3d.html", "w", encoding="utf-8").write(html)
print("ok", len(html)//1024, "KB")
