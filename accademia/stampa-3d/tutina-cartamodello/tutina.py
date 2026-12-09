"""Base del cartamodello della tutina (corpetto con coppe + gambe a meta' coscia).
Uso: python tutina.py   (legge misure.json)  ->  tutina.dxf, anteprima.png, controlli.txt
Pezzi (meta' figura, linea di CUCITURA senza margini): DAVANTI e DIETRO, da tagliare 2 (specchio).
Unita': cm, y verso l'alto, vita a y = 0, x dal centro davanti/dietro (CF/CB) verso il fianco;
l'inforcatura va a x negativo (sull'altra gamba), come nel cartamodello dei pantaloni.
"""
import json
from pathlib import Path
import numpy as np, ezdxf
from ezdxf import units
from scipy.interpolate import PchipInterpolator
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt

M = json.loads(Path("misure.json").read_text(encoding="utf-8"))
E = M["agio_cm_a_giro"] / 4
HPS_B = M["lunghezza_vita_dietro"]; HPS_F = HPS_B + 1      # vita -> punto piu' alto della spalla
Y_APEX = HPS_F - (M["lunghezza_seno"] - 0.5)              # 15.5 sopra la vita
Y_UB = Y_APEX - 8                                         # sotto il seno
Y_HIP = -M["altezza_fianchi"]; Y_ILI = -M["altezza_iliaca"]
Y_CR = -M["altezza_cavallo"]
Y_HEM = Y_CR - M["stima_lunghezza_gamba_sotto_cavallo"]
X_APEX = M["larghezza_seno"] / 2                          # capezzolo dal centro davanti

def sec(c, k): return c/4 + k + E                         # meta' larghezza (davanti k>0, dietro k<0)
F = dict(bust=sec(M["petto"], 1), chest=sec(M["torace"], .5), waist=sec(M["vita"], .5), hip=sec(M["fianchi"], .5))
B = dict(bust=sec(M["petto"], -1), chest=sec(M["torace"], -.5), waist=sec(M["vita"], -.5), hip=sec(M["fianchi"], -.5))
F["ili"] = sec(M["circonferenza_iliaca"], .5); B["ili"] = sec(M["circonferenza_iliaca"], -.5)
LEG_F, LEG_B = M["cosce"]/2 - 1, M["cosce"]/2 + 1         # larghezza gamba davanti/dietro all'inforcatura
HEM_K = 0.85                                              # a meta coscia la gamba e' piu' stretta (conica)

def side(ys, xs, n=120):
    f = PchipInterpolator(ys[::-1], xs[::-1]); yy = np.linspace(ys[0], ys[-1], n); return np.column_stack([f(yy), yy]), f
def cr(points, n=20):
    P = np.array(points, float); P = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); out = []
    for i in range(1, len(P)-2):
        p0, p1, p2, p3 = P[i-1], P[i], P[i+1], P[i+2]
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(.5*(2*p1 + (-p0+p2)*t + (2*p0-5*p1+4*p2-p3)*t*t + (-p0+3*p1-3*p2+p3)*t**3))
    out.append(P[-2]); return np.array(out)
def bez(p0, p1, p2, n=30):
    t = np.linspace(0, 1, n)[:, None]; return (1-t)**2*np.array(p0) + 2*(1-t)*t*np.array(p1) + t**2*np.array(p2)
def length(a): return float(np.sum(np.hypot(*np.diff(a, axis=0).T)))

def build(name, W, top_pts, y_top, leg, crotch_rise, ctrl_y, dart_up):
    ys = [y_top, Y_APEX, Y_UB, 0, Y_ILI, Y_HIP, Y_CR, Y_HEM]
    xs = [W["bust"]-.3, W["bust"], W["chest"], W["waist"], W["ili"], W["hip"], W["hip"], W["hip"]-1.0]
    sd, fx = side(ys, xs)
    x_cr = W["hip"] - leg; x_hem_in = fx(Y_HEM) - leg*HEM_K
    top = cr(top_pts + [(float(fx(y_top)), y_top)])
    crotch = bez((0, Y_CR + crotch_rise), (0, ctrl_y), (x_cr, Y_CR))
    inseam = np.array([[x_cr, Y_CR], [x_hem_in, Y_HEM]])
    hem = np.array([[fx(Y_HEM), Y_HEM], [x_hem_in, Y_HEM]])
    parts = dict(top=top, side=sd, hem=hem, inseam=inseam, crotch=crotch, fx=fx, x_cr=x_cr, x_hem_in=x_hem_in)
    return parts

# ---------------- davanti
FT = [(0, Y_APEX+3.2), (2.2, Y_APEX+5.6), (5, Y_APEX+7.6), (X_APEX, Y_APEX+8.4), (15, Y_APEX+7.9), (21, Y_APEX+6.6)]   # scollo a cuore
YT_F = Y_APEX + 6.0
Fp = build("DAVANTI", F, FT, YT_F, LEG_F, 7, Y_CR + .5, True)
# ---------------- dietro
BT = [(0, Y_APEX+1.2), (4, Y_APEX+1.9), (10, Y_APEX+2.8), (16, Y_APEX+3.3)]   # scollo dietro leggero: piu' basso al centro (cerniera)
YT_B = Y_APEX + 3.2
Bp = build("DIETRO", B, BT, YT_B, LEG_B, 9, Y_CR - 1.0, False)

def outline(P, y_top, dart=None):
    side_pts = P["side"]                                   # dall'alto al basso
    if dart:                                               # pince fianco-seno come scasso a V nel contorno
        (s1, s2, tip) = dart; i1 = np.argmin(abs(side_pts[:, 1]-s1)); i2 = np.argmin(abs(side_pts[:, 1]-s2))
        sd = np.vstack([side_pts[:i1+1], tip, side_pts[i2:]])
    else: sd = side_pts
    return np.vstack([P["top"], sd[1:], P["hem"][1:], P["inseam"][1:], P["crotch"][::-1][1:], [P["top"][0]]])
ym = Y_APEX - 5; xm = float(Fp["fx"](ym)); ax_v = np.array([X_APEX-xm, Y_APEX-ym]); ax_v /= np.linalg.norm(ax_v)
tip = np.array([X_APEX, Y_APEX]) - 2.5*ax_v
dartF = (ym+1.5, ym-1.5, tip)
Fo = outline(Fp, YT_F, dartF); Bo = outline(Bp, YT_B)
# pinces di vita (linee interne)
dF = [np.array([[7.2, 0], [8.5, Y_APEX-4], [9.8, 0], [8.5, -10], [7.2, 0]])]
dB = [np.array([[7.4, 0], [8.5, Y_APEX-2], [9.6, 0], [8.5, -9], [7.4, 0]])]

# ---------------- controlli
def tot(k): return round(2*(F[k]+B[k]), 1)
L_side_F, L_side_B = length(Fp["side"]), length(Bp["side"])
L_cr_F, L_cr_B = length(Fp["crotch"]), length(Bp["crotch"])
rep = [f"Giro seno (senza chiudere la pince): {tot('bust')} (obiettivo {M['petto']})", f"Giro torace: {tot('chest')} (obiettivo {M['torace']})",
       f"Giro vita: {tot('waist')} (obiettivo {M['vita']})", f"Giro fianchi: {tot('hip')} (obiettivo {M['fianchi']})",
       f"Giro coscia all'inforcatura: {round(2*(LEG_F+LEG_B)/2,1)} (obiettivo {M['cosce']})",
       f"Cucitura fianco: davanti {L_side_F:.1f} cm, dietro {L_side_B:.1f} cm (differenza {abs(L_side_F-L_side_B):.1f})",
       f"Curva del cavallo: davanti {L_cr_F:.1f} cm, dietro {L_cr_B:.1f} cm",
       f"Altezze (dalla vita): capezzolo {Y_APEX:.1f}, fianchi {Y_HIP:.0f}, cavallo {Y_CR:.0f}, orlo {Y_HEM:.0f}",
       "ATTENZIONE: misure con 'stima_' e le pinces sono standard, da provare su tela/manichino."]
Path("controlli.txt").write_text("\n".join(rep), encoding="utf-8"); print("\n".join(rep))

# ---------------- DXF (R12, cm, livelli per Modaris)
doc = ezdxf.new("R12"); doc.units = units.CM; msp = doc.modelspace()
for nm, col in (("CUCITURA", 7), ("PINCE", 1), ("FILO", 3), ("TACCHE", 5), ("TESTO", 2), ("CERNIERA", 6)): doc.layers.add(nm, color=col)
OFF = {"DAVANTI": (0, 0), "DIETRO": (75, 0)}
def put(pts, layer, name, close=False):
    ox, oy = OFF[name]; msp.add_polyline2d([(float(x+ox), float(y+oy)) for x, y in pts], close=close, dxfattribs={"layer": layer})
for nm, o, P, darts in (("DAVANTI", Fo, Fp, dF), ("DIETRO", Bo, Bp, dB)):
    put(o, "CUCITURA", nm, close=True)
    for d in darts: put(d, "PINCE", nm)
    put([[12, -38], [12, 10]], "FILO", nm); put([[12, 10], [11.4, 8.5]], "FILO", nm); put([[12, 10], [12.6, 8.5]], "FILO", nm)
    if nm == "DIETRO": put([[0.3, Bo[0][1]], [0.3, Y_CR+9]], "CERNIERA", nm); msp.add_text("CERNIERA centro dietro", dxfattribs={"layer": "TESTO", "height": .8, "insert": (OFF[nm][0]+1, -5)})
    for y in (0, Y_HIP, Y_CR):                             # tacche sul fianco
        x = float(P["fx"](y)); put([[x, y], [x-.6, y]], "TACCHE", nm)
    ox, oy = OFF[nm]
    msp.add_text(f"{nm} - tagliare 2 (specchio) - filo dritto", dxfattribs={"layer": "TESTO", "height": 1.0, "insert": (ox-2, oy-50)})
doc.saveas("tutina.dxf")

fig, ax = plt.subplots(figsize=(12, 9))
for nm, o, darts in (("DAVANTI", Fo, dF), ("DIETRO", Bo, dB)):
    ox, oy = OFF[nm]
    if nm == "DIETRO": ax.plot([ox+.3, ox+.3], [Y_CR+9, o[0][1]], color="#e0a000", lw=2.5)
    ax.plot(o[:, 0]+ox, o[:, 1]+oy, "k", lw=1.4)
    for d in darts: ax.plot(d[:, 0]+ox, d[:, 1]+oy, "r", lw=1)
    ax.plot([ox+12, ox+12], [-42, 8], "g", lw=1); ax.text(ox, -50, nm, fontsize=11)
for y, t in ((0, "vita"), (Y_HIP, "fianchi"), (Y_CR, "cavallo"), (Y_APEX, "seno"), (Y_HEM, "orlo")): ax.axhline(y, color="#ccc", lw=.6, zorder=0); ax.text(-8, y+.3, t, fontsize=8, color="#888")
ax.set_aspect("equal"); ax.grid(alpha=.2); fig.savefig("anteprima.png", dpi=130, bbox_inches="tight")
