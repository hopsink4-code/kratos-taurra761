// The Orbit v3 — one continuous Three.js shot, driven entirely by window.setTime(t).
// Built on the Mold Race v2 scene: same code-built scrubber, studio lights and setTime contract.
// No requestAnimationFrame loop: every frame is a pure function of t (deterministic).
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

const W = 1920, H = 1080, DURATION = 12;
const PAL = {
  sand: 0xF5E6D8, surface: 0xFBF1E5, taupe: 0x9E7B6E, ink: 0x1F1410, accent: 0xD97B5A, pink: 0xECA3B5,
};

// ---------- math helpers ----------
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const lerp = (a, b, k) => a + (b - a) * k;
const sstep = (a, b, x) => { const k = clamp((x - a) / (b - a)); return k * k * (3 - 2 * k); };
const ssstep = (a, b, x) => { const k = clamp((x - a) / (b - a)); return k * k * k * (k * (k * 6 - 15) + 10); };
const easeOut = k => 1 - Math.pow(1 - clamp(k), 3);
function mulberry32(seed) {
  return () => {
    seed |= 0; seed = (seed + 0x6D2B79F5) | 0;
    let r = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    r = (r + Math.imul(r ^ (r >>> 7), 61 | r)) ^ r;
    return ((r ^ (r >>> 14)) >>> 0) / 4294967296;
  };
}

// ---------- renderer / scene ----------
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(1);
renderer.setSize(W, H);
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.NeutralToneMapping;
renderer.toneMappingExposure = 1.0;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.VSMShadowMap;
document.getElementById('stage').prepend(renderer.domElement);

const scene = new THREE.Scene();
scene.background = new THREE.Color(PAL.sand);
const camera = new THREE.PerspectiveCamera(28, W / H, 0.1, 60);
const envTex = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), 0.04).texture;

// ---------- studio: seamless sandstone sweep (floor curving into the wall), key + fill + rim ----------
function buildStudio() {
  const Z0 = -1.4, RC = 2.4, prof = [];
  for (let i = 0; i <= 8; i++) prof.push([0, 9 - i * (9 + 1.4) / 8]);            // floor: z 9 -> Z0
  for (let i = 1; i <= 24; i++) { const a = (i / 24) * Math.PI / 2; prof.push([RC - RC * Math.cos(a), Z0 - RC * Math.sin(a)]); }
  for (let i = 1; i <= 8; i++) prof.push([RC + i * 1.5, Z0 - RC]);               // wall up to y=14
  const NX = 40, pos = [], idx = [];
  for (const [y, z] of prof) for (let i = 0; i <= NX; i++) pos.push(-20 + 40 * i / NX, y, z);
  for (let j = 0; j < prof.length - 1; j++) for (let i = 0; i < NX; i++) {
    const a = j * (NX + 1) + i, b = a + 1, c = a + NX + 1, d = c + 1;
    idx.push(a, c, b, b, c, d);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setIndex(idx); g.computeVertexNormals();
  const sweep = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ color: PAL.sand, roughness: 0.95 }));
  sweep.receiveShadow = true;
  scene.add(sweep);

  scene.add(new THREE.HemisphereLight(0xFFFBF6, 0xEAD8C8, 1.2));
  const key = new THREE.DirectionalLight(0xFFF8F0, 2.3);
  key.position.set(-3.4, 5.6, 4.0);
  key.target.position.set(0, 0.6, 0);
  key.castShadow = true;
  key.shadow.mapSize.set(2048, 2048);
  Object.assign(key.shadow.camera, { left: -2.6, right: 2.6, top: 2.6, bottom: -2.6, near: 1, far: 16 });
  key.shadow.radius = 16;
  key.shadow.blurSamples = 24;
  key.shadow.bias = -0.0004;
  scene.add(key, key.target);
  const fill = new THREE.DirectionalLight(0xFFF4EE, 0.55);
  fill.position.set(4.5, 2.0, 5);
  scene.add(fill);
  const rim = new THREE.DirectionalLight(0xFFF6EC, 1.5);   // from behind/above: separates the silhouette
  rim.position.set(2.6, 3.4, -4.5);
  rim.target.position.set(0, 0.8, 0);
  scene.add(rim, rim.target);
}

// soft contact shadow (fake AO) under an object
function contactShadow(x, z, rx, rz, opacity) {
  const c = document.createElement('canvas'); c.width = c.height = 256;
  const g = c.getContext('2d');
  const grd = g.createRadialGradient(128, 128, 0, 128, 128, 128);
  // opaque greyscale: alphaMap samples the green channel, so transparent stops would upload as a hard disc
  g.fillStyle = '#000'; g.fillRect(0, 0, 256, 256);
  grd.addColorStop(0, '#fff'); grd.addColorStop(0.4, '#8c8c8c'); grd.addColorStop(1, '#000');
  g.fillStyle = grd; g.fillRect(0, 0, 256, 256);
  const m = new THREE.Mesh(new THREE.PlaneGeometry(rx * 2, rz * 2), new THREE.MeshBasicMaterial({
    color: 0x3a2418, alphaMap: new THREE.CanvasTexture(c), transparent: true, opacity, depthWrite: false }));
  m.rotation.x = -Math.PI / 2; m.position.set(x, 0.002, z); m.renderOrder = 1;
  scene.add(m);
  return m;
}

// ---------- outline: polar LUT of a barrel superellipse (star-shaped, invertible) ----------
function makeOutline(a, b, n, barrel) {
  const N = 2048, R = new Float32Array(N + 1);
  const inside = (x, y) => {
    const ay = a * (1 - barrel * (y / b) ** 2);
    return Math.abs(x / ay) ** n + Math.abs(y / b) ** n <= 1;
  };
  for (let i = 0; i <= N; i++) {
    const phi = (i / N) * Math.PI * 2, c = Math.cos(phi), s = Math.sin(phi);
    let lo = 0, hi = Math.max(a, b) * 1.2;
    for (let k = 0; k < 40; k++) { const m = (lo + hi) / 2; if (inside(c * m, s * m)) lo = m; else hi = m; }
    R[i] = lo;
  }
  const radius = phi => {
    let u = ((phi % (Math.PI * 2)) + Math.PI * 2) % (Math.PI * 2) / (Math.PI * 2) * N;
    const i = Math.floor(u), f = u - i; return lerp(R[i], R[Math.min(N, i + 1)], f);
  };
  return { radius, rho: (x, y) => Math.hypot(x, y) / radius(Math.atan2(y, x)) };
}

// Pillow solid: domed front face, rounded edge, flat back. Planar UVs over (x,y).
function pillowGeometry(outline, { thick, dome, edge, segA = 192, segF = 18, segE = 14, uvW = 1, uvH = 1 }) {
  const rhoE = 1 - edge;
  const prof = [];
  for (let i = 0; i <= segF; i++) { const r = rhoE * (i / segF); prof.push([r, thick / 2 + dome * (1 - (r / rhoE) ** 2)]); }
  for (let i = 1; i <= segE; i++) { const p = (i / segE) * Math.PI; prof.push([rhoE + edge * Math.sin(p), (thick / 2) * Math.cos(p)]); }
  for (let i = segF - 1; i >= 0; i--) { prof.push([rhoE * (i / segF), -thick / 2]); }
  const pos = [], uv = [], idx = [];
  for (let j = 0; j < prof.length; j++) {
    for (let i = 0; i < segA; i++) {
      const phi = (i / segA) * Math.PI * 2, R = outline.radius(phi) * prof[j][0];
      const x = Math.cos(phi) * R, y = Math.sin(phi) * R;
      pos.push(x, y, prof[j][1]); uv.push(x / uvW + 0.5, y / uvH + 0.5);
    }
  }
  for (let j = 0; j < prof.length - 1; j++) for (let i = 0; i < segA; i++) {
    const a = j * segA + i, b = j * segA + (i + 1) % segA, c = (j + 1) * segA + i, d = (j + 1) * segA + (i + 1) % segA;
    idx.push(a, c, b, b, c, d);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  g.setIndex(idx); g.computeVertexNormals();
  return g;
}

// ---------- THE SCRUBBER ----------
const SCR = { a: 0.5, b: 0.66, n: 3.6, barrel: 0.1, thick: 0.1, dome: 0.024, edge: 0.07,
  knob: { a: 0.29, b: 0.165, n: 2.8, thick: 0.13, dome: 0.02, edge: 0.22, y: -0.01 },
  // hanging slot (inverted trapezoid near the top), in face-local units
  slot: [[-0.16, 0.592], [0.16, 0.592], [0.095, 0.505], [-0.095, 0.505]] };

function roundedPolyPath(pts, r, moveTo, lineTo, quadTo) {
  const n = pts.length;
  for (let i = 0; i < n; i++) {
    const p0 = pts[(i - 1 + n) % n], p1 = pts[i], p2 = pts[(i + 1) % n];
    const d0 = Math.hypot(p0[0] - p1[0], p0[1] - p1[1]), d2 = Math.hypot(p2[0] - p1[0], p2[1] - p1[1]);
    const a = [p1[0] + (p0[0] - p1[0]) * r / d0, p1[1] + (p0[1] - p1[1]) * r / d0];
    const b = [p1[0] + (p2[0] - p1[0]) * r / d2, p1[1] + (p2[1] - p1[1]) * r / d2];
    if (i === 0) moveTo(a[0], a[1]); else lineTo(a[0], a[1]);
    quadTo(p1[0], p1[1], b[0], b[1]);
  }
}

function buildScrubber() {
  const out = makeOutline(SCR.a, SCR.b, SCR.n, SCR.barrel);
  const UVW = 1.2, UVH = 1.5;
  // alpha map punches the real hanging slot through both faces
  const ac = document.createElement('canvas'); ac.width = 1024; ac.height = 1280;
  const ag = ac.getContext('2d');
  ag.fillStyle = '#fff'; ag.fillRect(0, 0, ac.width, ac.height); ag.fillStyle = '#000';
  const toPx = (x, y) => [(x / UVW + 0.5) * ac.width, (1 - (y / UVH + 0.5)) * ac.height];
  ag.beginPath();
  roundedPolyPath(SCR.slot, 0.022, (x, y) => ag.moveTo(...toPx(x, y)), (x, y) => ag.lineTo(...toPx(x, y)),
    (cx, cy, x, y) => ag.quadraticCurveTo(...toPx(cx, cy), ...toPx(x, y)));
  ag.closePath(); ag.fill();
  const alphaTex = new THREE.CanvasTexture(ac);

  const pinkMat = new THREE.MeshStandardMaterial({ color: PAL.pink, roughness: 0.55, metalness: 0,
    envMap: envTex, envMapIntensity: 0.32 });
  const bodyMat = pinkMat.clone();
  Object.assign(bodyMat, { alphaMap: alphaTex, alphaTest: 0.5, alphaToCoverage: true, side: THREE.DoubleSide });

  const group = new THREE.Group();
  const body = new THREE.Mesh(pillowGeometry(out, { thick: SCR.thick, dome: SCR.dome, edge: SCR.edge, uvW: UVW, uvH: UVH }), bodyMat);
  body.castShadow = body.receiveShadow = true;
  group.add(body);

  // slot inner walls (uncapped extrusion of the same rounded trapezoid)
  const sh = new THREE.Shape();
  roundedPolyPath(SCR.slot, 0.022, (x, y) => sh.moveTo(x, y), (x, y) => sh.lineTo(x, y), (cx, cy, x, y) => sh.quadraticCurveTo(cx, cy, x, y));
  const wallGeo = new THREE.ExtrudeGeometry(sh, { depth: SCR.thick + 0.012, bevelEnabled: false, curveSegments: 8 });
  wallGeo.translate(0, 0, -SCR.thick / 2 - 0.002);
  const hidden = new THREE.MeshBasicMaterial({ visible: false });
  const wallMat = pinkMat.clone(); wallMat.side = THREE.DoubleSide; wallMat.color.multiplyScalar(0.86);
  const slotWall = new THREE.Mesh(wallGeo, [hidden, wallMat]);
  slotWall.castShadow = true;
  group.add(slotWall);

  // front-face height field (analytic, matches pillowGeometry)
  const rhoE = 1 - SCR.edge;
  const faceZ = (x, y) => {
    const r = out.rho(x, y);
    return r <= rhoE ? SCR.thick / 2 + SCR.dome * (1 - (r / rhoE) ** 2) : null;
  };

  // grip knob with debossed wordmark
  const K = SCR.knob;
  const kOut = makeOutline(K.a, K.b, K.n, 0);
  const tc = document.createElement('canvas'); tc.width = 1024; tc.height = 576;
  const tg = tc.getContext('2d');
  tg.fillStyle = '#fff'; tg.fillRect(0, 0, tc.width, tc.height);
  tg.filter = 'blur(3px)'; tg.fillStyle = '#000';
  tg.font = '500 150px Inter'; tg.textAlign = 'center'; tg.textBaseline = 'middle';
  tg.fillText('taurra', tc.width / 2, tc.height / 2 + 6);
  const bump = new THREE.CanvasTexture(tc);
  const knobMat = pinkMat.clone(); knobMat.bumpMap = bump; knobMat.bumpScale = 1.4;
  const knob = new THREE.Mesh(pillowGeometry(kOut, { thick: K.thick, dome: K.dome, edge: K.edge, segA: 160, uvW: K.a * 2, uvH: K.b * 2 }), knobMat);
  knob.position.set(0, K.y, faceZ(0, 0) + K.thick / 2 - 0.03);
  knob.castShadow = knob.receiveShadow = true;
  group.add(knob);

  // chevron bristle ridges: instanced short capsule segments laid on the domed face
  const RR = 0.0105, SPACING = 0.056, STEP = 0.004, SEG = 0.07;
  const allowed = (x, y) => {
    if (out.rho(x, y) > rhoE - 0.075) return false;
    if (kOut.rho(x, y - K.y) < 1.16) return false;
    if (x > -0.2 && x < 0.2 && y > 0.47 && y < 0.63) return false;
    return Math.abs(x) > 0.012;
  };
  const segs = [], caps = [];
  for (const side of [-1, 1]) {
    const dir = [-side / Math.SQRT2, -1 / Math.SQRT2]; // flows down toward the centre line: chevron points down
    for (let c = -1.6; c <= 1.6; c += SPACING * Math.SQRT2) {
      // line through (0, c) heading outward-up; walk from centre outwards
      let run = [];
      const flush = () => {
        if (run.length > 3) {
          caps.push(run[0], run[run.length - 1]);
          for (let i = 0; i < run.length - 1;) {
            const j = Math.min(run.length - 1, i + Math.round(SEG / STEP));
            segs.push([run[i], run[j]]); i = j;
          }
        }
        run = [];
      };
      for (let s = 0; s < 1.0; s += STEP) {
        const x = -dir[0] * s, y = c - dir[1] * s;
        if (allowed(x, y)) run.push([x, y]); else flush();
      }
      flush();
    }
  }
  const ridgeGeo = new THREE.CylinderGeometry(RR, RR, 1, 10, 1); ridgeGeo.rotateZ(Math.PI / 2);
  const ridges = new THREE.InstancedMesh(ridgeGeo, pinkMat, segs.length);
  const capGeo = new THREE.SphereGeometry(RR, 10, 8);
  const capMesh = new THREE.InstancedMesh(capGeo, pinkMat, caps.length);
  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), sc = new THREE.Vector3();
  const zAxis = new THREE.Vector3(0, 0, 1);
  segs.forEach(([p0, p1], i) => {
    const mx = (p0[0] + p1[0]) / 2, my = (p0[1] + p1[1]) / 2;
    const len = Math.hypot(p1[0] - p0[0], p1[1] - p0[1]) + 0.003;
    q.setFromAxisAngle(zAxis, Math.atan2(p1[1] - p0[1], p1[0] - p0[0]));
    m4.compose(v.set(mx, my, faceZ(mx, my) + 0.002), q, sc.set(len, 1, 0.75));
    ridges.setMatrixAt(i, m4);
  });
  caps.forEach(([x, y], i) => { m4.compose(v.set(x, y, faceZ(x, y) + 0.002), q.identity(), sc.set(1, 1, 0.75)); capMesh.setMatrixAt(i, m4); });
  ridges.castShadow = ridges.receiveShadow = capMesh.castShadow = capMesh.receiveShadow = true;
  group.add(ridges, capMesh);

  // pose: floats above the sweep, spin axis leaning slightly right of vertical
  const tilt = new THREE.Group();
  tilt.position.set(OBJ.x, OBJ.y, OBJ.z);
  tilt.rotation.z = OBJ.lean;
  tilt.add(group);
  scene.add(tilt);
  // knob surface height field (matches its pillowGeometry profile), for pinning the grip callout
  const knobZ = (x, y) => {
    const r = kOut.rho(x, y - K.y), re = 1 - K.edge;
    const z = r <= re ? K.thick / 2 + K.dome * (1 - (r / re) ** 2) : (K.thick / 2) * Math.cos(Math.asin(clamp((r - re) / K.edge)));
    return knob.position.z + z;
  };
  return { tilt, spin: group, faceZ, outline: out, rhoE, kOut, knobZ };
}

// ---------- object motion: exactly one revolution over the film ----------
const OBJ = { x: 0, y: 0.8, z: 0, lean: -0.06 };
// phase -165deg: each feature's anchor already faces camera when its quarter begins (slot, grip, chevrons, rim)
const theta = t => (-165 / 180) * Math.PI + (2 * Math.PI * t) / DURATION;
const _mT = new THREE.Matrix4(), _mR = new THREE.Matrix4();
const objMatrix = (t, out = new THREE.Matrix4()) =>
  out.makeTranslation(OBJ.x, OBJ.y, OBJ.z).multiply(_mT.makeRotationZ(OBJ.lean)).multiply(_mR.makeRotationY(theta(t)));

// ---------- water: sparse, slow droplets; bead on the faces, slide along the chevrons, drip off the bottom ----------
const RIDGE_TOP = 0.0105 * 0.75, DROP_G = 4.2;
function flowPath(S, side, x, y) {
  // front: follow the chevron grooves down toward the centre line, wrapping round the grip; back: straight down
  const ok = (px, py) => S.outline.rho(px, py) < S.rhoE - 0.05 && (side < 0 || S.kOut.rho(px, py - SCR.knob.y) > 1.12)
    && !(Math.abs(px) < 0.2 && py > 0.47);
  const pts = [[x, y]], STEP = 0.004;
  for (let n = 0; n < 600; n++) {
    const [px, py] = pts[pts.length - 1], sx = Math.sign(px) || 1;
    const tries = side > 0 && Math.abs(px) > 0.03
      ? [[-sx * 0.7071, -0.7071], [0, -1], [sx * 0.7071, -0.7071]] : [[0, -1]];
    const d = tries.find(([dx, dy]) => ok(px + dx * STEP, py + dy * STEP));
    if (!d) break;
    pts.push([px + d[0] * STEP, py + d[1] * STEP]);
  }
  const cum = [0];
  for (let i = 1; i < pts.length; i++) cum.push(cum[i - 1] + STEP);
  const at = s => { const i = clamp(Math.floor(s / STEP), 0, pts.length - 1), j = Math.min(pts.length - 1, i + 1), f = clamp(s / STEP - i);
    return [lerp(pts[i][0], pts[j][0], f), lerp(pts[i][1], pts[j][1], f)]; };
  const end = pts[pts.length - 1];
  return { at, len: cum[cum.length - 1], edge: S.outline.rho(end[0], end[1]) > S.rhoE - 0.07 && end[1] < -0.3 };
}

function buildDrops(S) {
  const mat = new THREE.MeshPhysicalMaterial({ color: 0xffffff, roughness: 0.03, metalness: 0, transmission: 1,
    thickness: 0.05, ior: 1.33, clearcoat: 1, clearcoatRoughness: 0.02, envMap: envTex, envMapIntensity: 1.8,
    specularIntensity: 1, attenuationColor: new THREE.Color(0xE6DCD6), attenuationDistance: 0.2 });
  const geo = new THREE.SphereGeometry(1, 24, 16);
  const rnd = mulberry32(31);
  const drops = [];
  const spot = side => { // a free spot on a face
    for (;;) {
      const x = (rnd() * 2 - 1) * 0.4, y = (rnd() * 2 - 1) * 0.56;
      if (S.outline.rho(x, y) > S.rhoE - 0.1 || (Math.abs(x) < 0.22 && y > 0.45)) continue;
      if (side > 0 && S.kOut.rho(x, y - SCR.knob.y) < 1.2) continue;
      return [x, y];
    }
  };
  const bead = (side, x, y, r, tLand, hold, slide) => {
    const path = flowPath(S, side, x, y);
    // most beads cling; a few let go and run the groove, some of those drip off the bottom edge
    const stop = slide === 'drip' && path.edge ? path.len : slide ? Math.min(path.len, 0.08 + rnd() * 0.16) : 0;
    drops.push({ kind: 'bead', side, r, tLand, hold, path, stop, drip: slide === 'drip' && path.edge });
  };
  // already-wet surface at t=0
  for (let i = 0; i < 26; i++) {
    const side = i < 16 ? 1 : -1, [x, y] = spot(side);
    bead(side, x, y, 0.011 + rnd() * 0.012, -10, 0.6 + rnd() * 9, i % 5 === 1 ? 'drip' : i % 3 === 0 ? 'slide' : null);
  }
  // a sparse sheet keeps falling; drops that meet the turning paddle land on whichever face is toward camera
  for (let i = 0; i < 16; i++) {
    const tLand = 0.6 + i * 0.68 + rnd() * 0.3, c = Math.cos(theta(tLand));
    const side = c > 0.25 ? 1 : c < -0.25 ? -1 : 0;
    if (side) {
      const [x, y] = spot(side);
      const r = 0.015 + rnd() * 0.01;
      bead(side, x, y, r, tLand, 0.25 + rnd() * 0.5, rnd() < 0.55 ? 'drip' : 'slide');
      drops[drops.length - 1].fall = true;
    } else {
      // passes beside the paddle and lands on the sweep
      let x, z;
      do { x = -1.5 + rnd() * 2.3; z = -0.9 + rnd() * 1.6; } while (Math.hypot(x - OBJ.x, z - OBJ.z) < 0.75);
      drops.push({ kind: 'miss', x, z, r: 0.012 + rnd() * 0.006, tLand });
    }
  }
  for (const d of drops) {
    d.mesh = new THREE.Mesh(geo, mat);
    d.mesh.matrixAutoUpdate = false;
    d.mesh.renderOrder = 2;
    scene.add(d.mesh);
  }
  return drops;
}

const FALL_V = 1.5, TOP_Y = 3.4;   // slow-motion fall speed (units/s), spawn height
const _M = new THREE.Matrix4(), _L = new THREE.Matrix4(), _p = new THREE.Vector3(), _q = new THREE.Quaternion(),
  _s = new THREE.Vector3(), _n = new THREE.Vector3(), _e = new THREE.Vector3();
function beadLocal(S, d, x, y, out) {
  const z = d.side > 0 ? (S.faceZ(x, y) ?? SCR.thick / 2) + RIDGE_TOP + d.r * 0.5 : -SCR.thick / 2 - d.r * 0.5;
  return out.set(x, y, z);
}
function fallTo(m, target, normal, r, tau) {
  // straight, slightly slanted fall that arrives on the face from the camera side
  const H = TOP_Y - target.y, T = H / FALL_V, k = clamp(1 + tau / T);   // tau<0 before landing
  if (k <= 0) { m.visible = false; return; }
  _p.copy(target).addScaledVector(normal, 0.32 * (1 - k)); _p.y += H * (1 - k);
  m.matrix.compose(_p, _q.identity(), _s.set(r * 0.85, r * 1.35, r * 0.85));
  m.visible = true;
}
function splash(m, at, r, w) {
  // a drop meets the sweep: brief flat spread, then drains away
  const k = easeOut(w / 0.35);
  if (k >= 0.999) { m.visible = false; return; }
  m.matrix.compose(_p.set(at.x, 0.003, at.z), _q.identity(), _s.set(r * (1 + 0.8 * easeOut(w / 0.08)) * (1 - k), r * 0.2 * (1 - k), r * (1 + 0.8 * easeOut(w / 0.08)) * (1 - k)));
  m.visible = true;
}
function updateDrop(d, t, S) {
  const m = d.mesh;
  if (d.kind === 'miss') {
    const tau = t - d.tLand;
    if (tau < 0) fallTo(m, _e.set(d.x, d.r, d.z), _n.set(0, 0, 0), d.r, tau);
    else splash(m, _e.set(d.x, 0, d.z), d.r * 1.4, tau);
    return;
  }
  const u = t - d.tLand;
  objMatrix(t, _M);
  const p0 = d.path.at(0);
  if (u < 0) {
    if (!d.fall) { m.visible = false; return; }
    const tl = objMatrix(d.tLand, new THREE.Matrix4());
    const target = beadLocal(S, d, p0[0], p0[1], new THREE.Vector3()).applyMatrix4(tl);
    _n.set(0, 0, d.side).transformDirection(tl);
    fallTo(m, target, _n, d.r, u);
    return;
  }
  // bead: impact wobble, cling, then slide along the groove
  const wob = d.fall ? Math.exp(-u * 12) * Math.cos(u * 40) : 0;
  const su = Math.max(0, u - d.hold);
  let s, v;
  if (d.drip) { s = Math.min(d.stop, 0.5 * 0.9 * su * su); v = Math.min(0.6, 0.9 * su); }
  else { s = d.stop * (1 - Math.exp(-su * 2.2)); v = d.stop * 2.2 * Math.exp(-su * 2.2); }
  if (!d.drip || s < d.stop) {
    const [x, y] = d.path.at(s);
    const st = clamp(v * 0.9, 0, 0.45);   // elongates while it runs
    beadLocal(S, d, x, y, _p);
    _L.compose(_p, _q.identity(), _s.set(d.r * (1 + 0.3 * wob), d.r * (1 + 0.3 * wob) * (1 + st), d.r * (0.55 - 0.2 * wob)));
    m.matrix.multiplyMatrices(_M, _L);
    m.visible = true;
    return;
  }
  // drip: leaves the bottom edge, falls to the sweep, drains away
  const tEdge = d.hold + Math.sqrt(2 * d.stop / 0.9), w = u - tEdge;
  const [ex, ey] = d.path.at(d.stop);
  const te = objMatrix(d.tLand + tEdge, new THREE.Matrix4());
  const edge = beadLocal(S, d, ex, ey - 0.02, new THREE.Vector3()).applyMatrix4(te);
  const tFall = Math.sqrt(2 * edge.y / DROP_G);
  if (w < tFall) {
    // hangs for a beat, then falls
    _p.copy(edge); _p.y -= 0.5 * DROP_G * w * w;
    m.matrix.compose(_p, _q.identity(), _s.set(d.r * 0.85, d.r * (1.1 + 0.6 * clamp(w * 4)), d.r * 0.85));
    m.visible = true;
    return;
  }
  splash(m, edge, d.r * 1.4, w - tFall);
}

// ---------- camera: one locked-off shot, 5% dolly-in, returns in the last second ----------
const TARGET = new THREE.Vector3(0.56, 0.84, 0), D0 = 5.0, EL = 0.07;
function updateCamera(t) {
  const k = ssstep(0, DURATION - 1, t) * (1 - ssstep(DURATION - 1, DURATION, t));
  const dist = D0 * (1 - 0.05 * k);
  camera.position.set(TARGET.x, TARGET.y + Math.sin(EL) * dist, TARGET.z + Math.cos(EL) * dist);
  camera.lookAt(TARGET);
  camera.updateMatrixWorld();
}

// ---------- feature callouts: 3D anchors projected to the SVG layer every frame ----------
const $ = id => document.getElementById(id);
const FEATURES = [ // anchor + outward normal in scrubber-local space; offset = where the number circle sits (px)
  { p: [0, 0.548, 0], n: null, off: [190, -70] },
  { p: [0.15, -0.105, 'knob'], n: [0, 0, 1], off: [250, 40] },
  { p: [-0.25, -0.34, 'face'], n: [0, 0, 1], off: [-210, 80], face: [-0.32, -0.08] },  // ridges still read on a grazing face
  { p: ['rim', -0.12, 0], n: [-1, 0, 0], off: [230, 120], face: [-0.4, -0.15] },  // rounded edge stays visible on the silhouette
];
function anchorsLocal(S) {
  for (const f of FEATURES) {
    let [x, y, z] = f.p;
    if (z === 'knob') z = S.knobZ(x, y) + 0.002;
    if (z === 'face') z = S.faceZ(x, y) + RIDGE_TOP * 2;
    if (x === 'rim') x = -S.outline.radius(Math.atan2(y, -1)) * 1.0;
    f.local = new THREE.Vector3(x, y, z);
  }
}
const toScreen = v => { const p = v.clone().project(camera); return [(p.x * 0.5 + 0.5) * W, (-p.y * 0.5 + 0.5) * H]; };
const FEAT_T = i => [i * 3, i * 3 + 3];   // each feature owns one quarter of the revolution

function updateOverlays(t, S) {
  // opening title: enters, then drifts up and out by 2.5s
  const tIn = sstep(0.1, 0.7, t), tOut = sstep(1.7, 2.5, t);
  $('title').style.opacity = (tIn * (1 - tOut)).toFixed(4);
  $('title').style.transform = `translateY(${((1 - tIn) * 14 - tOut * 40).toFixed(2)}px)`;

  const M = objMatrix(t), camDir = new THREE.Vector3();
  FEATURES.forEach((f, i) => {
    const [a, b] = FEAT_T(i);
    const on = sstep(a + (i ? 0.05 : 0.35), a + (i ? 0.25 : 0.55), t);   // ~200ms pop
    const active = on * (i === 3 ? 1 : 1 - sstep(b - 0.05, b + 0.15, t));
    const past = i < 3 ? sstep(b - 0.05, b + 0.15, t) : 0;
    const w = f.local.clone().applyMatrix4(M);
    // facing: fade a callout when its anchor turns away from camera
    let face = 1;
    if (f.n) {
      const n = new THREE.Vector3(...f.n).transformDirection(M);
      face = sstep(...(f.face ?? [-0.05, 0.25]), n.dot(camDir.copy(camera.position).sub(w).normalize()));
    }
    const [x, y] = toScreen(w), cx = x + f.off[0], cy = y + f.off[1];
    const g = $(`c${i}`);
    const vis = on * face * (1 - sstep(b + 0.15, b + 0.7, t) * (i < 3));
    g.style.opacity = vis.toFixed(4);
    const line = g.querySelector('line'), len = Math.hypot(f.off[0], f.off[1]) - 19;
    const ux = f.off[0] / Math.hypot(...f.off), uy = f.off[1] / Math.hypot(...f.off);
    line.setAttribute('x1', x.toFixed(1)); line.setAttribute('y1', y.toFixed(1));
    line.setAttribute('x2', (x + ux * len).toFixed(1)); line.setAttribute('y2', (y + uy * len).toFixed(1));
    line.style.strokeDasharray = len.toFixed(1);
    line.style.strokeDashoffset = (len * (1 - easeOut(clamp((t - a - (i ? 0.05 : 0.35)) / 0.45)))).toFixed(1);
    const dot = g.querySelector('.dot');
    dot.setAttribute('cx', x.toFixed(1)); dot.setAttribute('cy', y.toFixed(1));
    const pop = easeOut(clamp((t - a - (i ? 0.25 : 0.55)) / 0.2));
    const num = g.querySelector('.num');
    num.setAttribute('transform', `translate(${cx.toFixed(1)} ${cy.toFixed(1)}) scale(${(0.6 + 0.4 * pop).toFixed(3)})`);
    num.style.opacity = pop.toFixed(3);
    num.classList.toggle('dim', past > 0.5);

    // caption row: appears with its feature, highlights while active, recedes after
    const row = $(`r${i}`);
    const rowIn = sstep(a + (i ? 0 : 0.3), a + (i ? 0.4 : 0.7), t);
    row.style.opacity = (rowIn * (0.55 + 0.45 * active)).toFixed(4);
    row.style.transform = `translateY(${((1 - rowIn) * 10 - 4 * active).toFixed(2)}px)`;
    row.style.setProperty('--act', active.toFixed(4));
  });

  const eIn = sstep(10.0, 10.6, t);
  $('price').style.opacity = eIn.toFixed(4);
  $('price').style.transform = `translateY(${((1 - eIn) * 10).toFixed(2)}px)`;
}

// ---------- build + public API ----------
buildStudio();
let S, drops;
async function init() {
  await document.fonts.load('500 150px Inter');
  await document.fonts.load('600 22px Inter');
  await document.fonts.load('60px "Libre Caslon Display"');
  await document.fonts.ready;
  S = buildScrubber();
  anchorsLocal(S);
  contactShadow(OBJ.x, OBJ.z, 0.62, 0.3, 0.32);
  drops = buildDrops(S);
  window.setTime(0);
}
window.setTime = (t) => {
  t = clamp(t, 0, DURATION);
  updateCamera(t);
  S.spin.rotation.y = theta(t);
  scene.updateMatrixWorld(true);
  for (const d of drops) updateDrop(d, t, S);
  updateOverlays(t, S);
  renderer.render(scene, camera);
  return t;
};
window.__ready = init().then(() => true);
