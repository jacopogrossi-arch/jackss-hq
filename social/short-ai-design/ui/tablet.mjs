// Tablet 11" costruito in codice (nessun GLB). Unità in metri. Orientamento: schermo verso +Z, landscape.
// makeTablet(THREE, { color:'#B5593B', screenTexture:null }) -> THREE.Group. screenTexture = CanvasTexture/VideoTexture della UI.
export function makeTablet(THREE, { color = '#B5593B', w = 0.248, h = 0.178, d = 0.0062, r = 0.016, bezel = 0.0105, screenTexture = null } = {}) {
  const rr = (W, H, R) => { const s = new THREE.Shape(), x = -W / 2, y = -H / 2;
    s.moveTo(x + R, y); s.lineTo(x + W - R, y); s.absarc(x + W - R, y + R, R, -Math.PI / 2, 0);
    s.lineTo(x + W, y + H - R); s.absarc(x + W - R, y + H - R, R, 0, Math.PI / 2);
    s.lineTo(x + R, y + H); s.absarc(x + R, y + H - R, R, Math.PI / 2, Math.PI);
    s.lineTo(x, y + R); s.absarc(x + R, y + R, R, Math.PI, Math.PI * 1.5); return s; };
  const g = new THREE.Group(), bev = 0.0016;
  // corpo in alluminio anodizzato colorato
  const bodyGeo = new THREE.ExtrudeGeometry(rr(w - 2 * bev, h - 2 * bev, r), { depth: d - 2 * bev, bevelEnabled: true, bevelThickness: bev, bevelSize: bev, bevelSegments: 5, curveSegments: 24 });
  bodyGeo.translate(0, 0, -d / 2 + bev);
  const body = new THREE.Mesh(bodyGeo, new THREE.MeshStandardMaterial({ color, metalness: 0.85, roughness: 0.38 }));
  g.add(body);
  // cornice nera (vetro) leggermente sopra il corpo
  const front = d / 2 + 0.00015;
  const glass = new THREE.Mesh(new THREE.ShapeGeometry(rr(w - 0.0032, h - 0.0032, r - 0.0016), 24), new THREE.MeshPhysicalMaterial({ color: '#020203', roughness: 0.35, metalness: 0, clearcoat: 0.25, clearcoatRoughness: 0.3, envMapIntensity: 0.25 }));
  glass.position.z = front; g.add(glass);
  // schermo
  const sw = w - 2 * bezel, sh = h - 2 * bezel;
  const sg = new THREE.ShapeGeometry(rr(sw, sh, r - bezel * 0.6), 24);
  // UV 0..1 sul rettangolo dello schermo
  const pos = sg.attributes.position, uv = new Float32Array(pos.count * 2);
  for (let i = 0; i < pos.count; i++) { uv[2 * i] = pos.getX(i) / sw + 0.5; uv[2 * i + 1] = pos.getY(i) / sh + 0.5; }
  sg.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
  const smat = screenTexture
    ? new THREE.MeshBasicMaterial({ map: screenTexture, toneMapped: false })
    : new THREE.MeshPhysicalMaterial({ color: '#0b0b0e', roughness: 0.1, clearcoat: 1, clearcoatRoughness: 0.05 });
  const screen = new THREE.Mesh(sg, smat); screen.position.z = front + 0.0001; screen.name = 'screen'; g.add(screen);
  g.userData = { screen, body, size: { w, h, d } };
  return g;
}
