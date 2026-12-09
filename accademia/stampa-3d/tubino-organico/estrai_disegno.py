"""Estrae dal figurino (foto 1, parte ricalcata in nero) le forme del tubino.
Esce: forme.json (poligoni in pixel) + controllo-regioni.png
Le celle (buchi) sono le regioni chiuse dal tratto nero; le coppe sono le due
regioni chiuse in alto. Le due diagonali sono linee guida: vengono cancellate.
"""
import json, numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image

im = np.array(Image.open("crop-torso.png").convert("RGB")).astype(int)
ink = (im.sum(2)/3 < 85).astype(np.uint8)
# cancella le due diagonali guida (coordinate nel ritaglio)
guide = np.zeros_like(ink)
cv2.line(guide, (118, 664), (262, 822), 1, 9)
cv2.line(guide, (552, 676), (424, 828), 1, 9)
ink[guide == 1] = 0
ink = cv2.morphologyEx(ink, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
# solo la figura: via i segni fuori sagoma (bordi del ritaglio)
lab, n = ndi.label(ink == 0)
border = set(np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
sizes = ndi.sum(np.ones_like(lab), lab, range(n+1))
comps = []
for i in range(1, n+1):
    if i in border or sizes[i] < 150: continue
    ys, xs = np.nonzero(lab == i)
    comps.append((i, int(sizes[i]), int(xs.mean()), int(ys.mean())))
comps.sort(key=lambda c: -c[1])
print("regioni:", len(comps)); print(comps[:6])
np.save("lab.npy", lab); json.dump(comps, open("comps.json", "w"))
vis = np.full(im.shape, 255, np.uint8); vis[ink == 1] = 0
rng = np.random.default_rng(1)
for i, s, cx, cy in comps:
    vis[lab == i] = rng.integers(120, 235, 3)
cv2.imwrite("controllo-regioni.png", vis[:, :, ::-1])
