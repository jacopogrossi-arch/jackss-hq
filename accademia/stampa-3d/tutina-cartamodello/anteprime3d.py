"""Anteprime statiche (PNG) della vista 3D: davanti, dietro, fianco, 3/4. Stessa geometria di vista3d.py."""
import io, contextlib
import numpy as np, cv2
with contextlib.redirect_stdout(io.StringIO()):
    import vista3d as V
S = 9.0
def tris(p, mirror, color):
    v = np.array(p["v"], float).reshape(-1, 3); f = np.array(p["f"]).reshape(-1, 3)
    if mirror: v = v * [-1, 1, 1]; f = f[:, [0, 2, 1]]
    return v, f, color
parts = []
for m in (False, True):
    parts.append(tris(V.out["pieces"]["front"], m, (192, 163, 127)))      # BGR: azzurro scuro
    parts.append(tris(V.out["pieces"]["back"], m, (209, 195, 181)))
    for b in V.out["body"]: pass
for b in V.out["body"]:
    for m in ((False,) if False else (False,)): parts.append(tris(b, False, (162, 185, 217)))
def render(yaw_deg, fname, W=620, H=1000):
    th = np.radians(yaw_deg); c, s = np.cos(th), np.sin(th)
    allT = []
    for v, f, col in parts:
        x = v[:, 0]*c + v[:, 2]*s; z = -v[:, 0]*s + v[:, 2]*c; y = v[:, 1]
        P = np.column_stack([x, y, z]); T = P[f]
        n = np.cross(T[:, 1]-T[:, 0], T[:, 2]-T[:, 0]); nn = np.linalg.norm(n, axis=1, keepdims=True)+1e-9; n = n/nn
        n = n*np.sign(n[:, 2:3]+1e-12)                                      # doppia faccia
        L = np.array([.3, .5, .8]); L /= np.linalg.norm(L); lam = np.clip(n@L, 0, 1)*.7 + .3
        for t, l in zip(T, lam): allT.append((t[:, 2].mean(), t, np.array(col)*l))
    allT.sort(key=lambda a: a[0])
    img = np.full((H, W, 3), 244, np.uint8); zb = np.full((H, W), -1e9, np.float32)
    cx, cy = W/2, H*0.55
    for z, t, col in allT:
        pts = np.column_stack([cx + t[:, 0]*S, cy - (t[:, 1]+8)*S]).astype(np.int32)
        cv2.fillConvexPoly(img, pts, tuple(int(k) for k in col)); cv2.fillConvexPoly(zb, pts, float(z))
    def draw(poly3, mirror, col):
        P = np.array(poly3, float)
        if mirror: P = P*[-1, 1, 1]
        x = P[:, 0]*c + P[:, 2]*s; z = -P[:, 0]*s + P[:, 2]*c; y = P[:, 1]
        px = (cx + x*S).astype(int); py = (cy - (y+8)*S).astype(int)
        for i in range(len(P)-1):
            for u in np.linspace(0, 1, 6):
                X = int(px[i]*(1-u)+px[i+1]*u); Y = int(py[i]*(1-u)+py[i+1]*u); Z = z[i]*(1-u)+z[i+1]*u
                if 0 <= X < W and 0 <= Y < H and Z >= zb[Y, X]-2.0: cv2.circle(img, (X, Y), 1, col, -1)
    draw(V.out["lines"]["zip"], False, (0, 160, 224))
    for m in (False, True):
        draw(V.out["lines"]["front"], m, (87, 58, 27)); draw(V.out["lines"]["back"], m, (42, 74, 107))
        for d in V.out["lines"]["front_darts"] + V.out["lines"]["back_darts"]: draw(d, m, (43, 48, 208))
    cv2.imwrite(fname, img)
for ang, nm in ((0, "davanti"), (180, "dietro"), (90, "fianco"), (35, "tre-quarti")): render(ang, f"vista3d-{nm}.png")
sheet = np.hstack([cv2.imread(f"vista3d-{n}.png") for n in ("davanti", "tre-quarti", "fianco", "dietro")]); cv2.imwrite("vista3d-insieme.png", sheet)
print("ok")
