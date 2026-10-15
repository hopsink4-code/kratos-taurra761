// The Mold Race v2 — one continuous Three.js scene, driven entirely by window.setTime(t).
// No requestAnimationFrame loop: every frame is a pure function of t (deterministic).
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

const W = 1920, H = 1080, DURATION = 10;
const PAL = {
  sand: 0xF5E6D8, surface: 0xFBF1E5, taupe: 0x9E7B6E, ink: 0x1F1410, accent: 0xD97B5A,
  pink: 0xECA3B5, loofah: 0xEAD9C4, damp: 0xB09C86, mildew: 0x7A7562,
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

// ---------- studio: sandstone wall + shelf, 3 lights ----------
const WALL_Z = -1.6;
function buildStudio() {
  const wall = new THREE.Mesh(new THREE.PlaneGeometry(40, 16),
    new THREE.MeshStandardMaterial({ color: PAL.sand, roughness: 0.95 }));
  wall.position.set(0, 4, WALL_Z);
  wall.receiveShadow = true;
  scene.add(wall);

  const shelfGeo = new THREE.BoxGeometry(40, 0.32, 3.4);
  const shelf = new THREE.Mesh(shelfGeo, new THREE.MeshStandardMaterial({ color: PAL.surface, roughness: 0.88 }));
  shelf.position.set(0, -0.16, WALL_Z + 1.7);
  shelf.receiveShadow = true;
  scene.add(shelf);

  const hemi = new THREE.HemisphereLight(0xFFFBF6, 0xEAD8C8, 1.25);
  scene.add(hemi);
  const key = new THREE.DirectionalLight(0xFFF8F0, 2.4);
  key.position.set(-3.2, 5.2, 4.2);
  key.target.position.set(0, 0.4, -1.0);
  key.castShadow = true;
  key.shadow.mapSize.set(2048, 2048);
  Object.assign(key.shadow.camera, { left: -3.2, right: 3.2, top: 3.2, bottom: -3.2, near: 1, far: 16 });
  key.shadow.radius = 14;
  key.shadow.blurSamples = 24;
  key.shadow.bias = -0.0004;
  scene.add(key, key.target);
  const fill = new THREE.DirectionalLight(0xFFF4EE, 0.6);
  fill.position.set(4.5, 2.2, 5);
  scene.add(fill);
}

// soft contact shadow (fake AO) under an object
function contactShadow(x, z, rx, rz, opacity) {
  const c = document.createElement('canvas'); c.width = c.height = 256;
  const g = c.getContext('2d');
  const grd = g.createRadialGradient(128, 128, 0, 128, 128, 128);
  grd.addColorStop(0, 'rgba(255,255,255,1)'); grd.addColorStop(0.45, 'rgba(255,255,255,.55)');
  grd.addColorStop(1, 'rgba(255,255,255,0)');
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

  // pose: lean back against the wall, slight yaw toward centre, resting on its bottom edge
  group.rotation.set(-0.25, -0.2, 0, 'YXZ');
  group.position.set(0.86, 0, 0);
  group.updateMatrixWorld(true);
  const box = new THREE.Box3().setFromObject(body);
  group.position.y -= box.min.y;
  group.position.z += (WALL_Z + 0.01) - box.min.z;
  group.updateMatrixWorld(true);
  scene.add(group);
  return { group, faceZ, outline: out, rhoE };
}

// ---------- THE LOOFAH: ruffled net fins radiating from a gathered core ----------
const LF = { x: -0.9, R: 0.6, flat: 0.84 };
function netTexture() {
  const c = document.createElement('canvas'); c.width = c.height = 256;
  const g = c.getContext('2d');
  g.fillStyle = '#000'; g.fillRect(0, 0, 256, 256);
  g.strokeStyle = '#fff'; g.lineWidth = 9; g.lineCap = 'round';
  const cell = 21.333;
  for (let k = -24; k <= 24; k++) {
    g.beginPath(); g.moveTo(k * cell, 0); g.lineTo(k * cell + 256, 256); g.stroke();
    g.beginPath(); g.moveTo(k * cell + 256, 0); g.lineTo(k * cell, 256); g.stroke();
  }
  const t = new THREE.CanvasTexture(c);
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8;
  return t;
}

function buildLoofah(sx) {
  const rnd = mulberry32(7);
  const FINS = 210, NS = 20, NW = 18;
  const pos = [], uv = [], idx = [], seedArr = [];
  const golden = Math.PI * (3 - Math.sqrt(5));
  const tmpU = new THREE.Vector3(), tmpN = new THREE.Vector3(), d = new THREE.Vector3();
  let base = 0;
  for (let f = 0; f < FINS; f++) {
    const yy = 1 - (f + 0.5) / FINS * 2, rr = Math.sqrt(1 - yy * yy), th = f * golden + rnd() * 0.3;
    d.set(Math.cos(th) * rr, yy, Math.sin(th) * rr).normalize();
    // random tangent inside the sphere's tangent plane
    tmpU.set(rnd() - 0.5, rnd() - 0.5, rnd() - 0.5).cross(d).normalize();
    tmpN.copy(d).cross(tmpU).normalize();
    const R = LF.R * (0.88 + rnd() * 0.16), r0 = 0.06, half = 0.17 + rnd() * 0.07;
    const k1 = 3.2 + rnd() * 2.2, ph1 = rnd() * 6.28, k2 = 3 + rnd() * 3, ph2 = rnd() * 6.28, amp = 0.07 + rnd() * 0.04;
    const fseed = rnd();
    for (let j = 0; j <= NS; j++) {
      const s = j / NS;
      for (let i = 0; i <= NW; i++) {
        const w = i / NW * 2 - 1;
        const rad = lerp(r0, R, s) * Math.sqrt(1 - 0.72 * w * w); // rounded folded rim, not a point
        const lat = w * half * (0.35 + 0.65 * s);
        const ruf = amp * s * s * Math.sin(w * k1 + ph1 + s * 2.5) + 0.03 * s * Math.sin(s * k2 * 2.0 + ph2 + w * 1.5)
          + 0.018 * s * Math.sin(w * k1 * 2.3 + ph2);
        const p = d.clone().multiplyScalar(rad).addScaledVector(tmpU, lat).addScaledVector(tmpN, ruf);
        pos.push(p.x, p.y, p.z);
        uv.push(lat / 0.14, rad / 0.14);
        seedArr.push(fseed);
      }
    }
    for (let j = 0; j < NS; j++) for (let i = 0; i < NW; i++) {
      const a = base + j * (NW + 1) + i, b = a + 1, c = a + NW + 1, e = c + 1;
      idx.push(a, c, b, b, c, e);
    }
    base += (NS + 1) * (NW + 1);
  }
  // flatten + seat on the shelf with a squashed contact patch
  const cy = LF.R * LF.flat * 0.93;
  for (let i = 0; i < pos.length; i += 3) {
    let y = pos[i + 1] * LF.flat + cy;
    if (y < 0.06) y = 0.06 - (0.06 - y) * 0.15;
    pos[i + 1] = y;
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  const col = new Float32Array(pos.length); g.setAttribute('color', new THREE.BufferAttribute(col, 3));
  g.setIndex(idx); g.computeVertexNormals();
  // faint emissive fakes light passing through thin net (thin-fabric translucency); fades as it soaks
  const mat = new THREE.MeshStandardMaterial({ color: 0xffffff, vertexColors: true, roughness: 0.92, emissive: 0x857563,
    alphaMap: netTexture(), alphaTest: 0.35, alphaToCoverage: true, side: THREE.DoubleSide });
  const fins = new THREE.Mesh(g, mat);
  fins.castShadow = true; // no self-shadow: VSM on 200 thin layers muddies the cream

  const coreMat = new THREE.MeshStandardMaterial({ color: 0xF0E2CE, roughness: 1 });
  const core = new THREE.Mesh(new THREE.SphereGeometry(LF.R * 0.6, 48, 32), coreMat);
  core.scale.y = LF.flat; core.position.y = cy; core.receiveShadow = true;

  // cord loop at the gathered top
  const cord = new THREE.Mesh(new THREE.TorusGeometry(0.12, 0.011, 10, 64),
    new THREE.MeshStandardMaterial({ color: 0xE3D0B8, roughness: 0.8 }));
  cord.position.set(0.05, cy + LF.R * LF.flat * 0.98 + 0.07, -0.1); cord.rotation.set(0.5, 0.6, 0.15);
  cord.castShadow = true;

  const group = new THREE.Group();
  group.add(core, fins, cord);
  group.position.set(sx.x, 0, sx.z);
  group.rotation.y = 0.35;
  group.updateMatrixWorld(true);
  scene.add(group);

  // per-vertex static data for the damp/mildew field (world space)
  const n = pos.length / 3, world = new Float32Array(n * 3), noise = new Float32Array(n);
  const v = new THREE.Vector3(), nr = mulberry32(99);
  for (let i = 0; i < n; i++) {
    v.fromArray(pos, i * 3).applyMatrix4(group.matrixWorld); v.toArray(world, i * 3);
    noise[i] = nr() * 0.6 + seedArr[i] * 0.4;
  }
  return { group, fins, coreMat, col, world, noise, cy, n };
}

// top of the loofah envelope at world (x,z)
function loofahTop(L, x, z) {
  const dx = x - L.group.position.x, dz = z - L.group.position.z, R = LF.R * 0.97;
  return L.cy + Math.sqrt(Math.max(0, 1 - (dx * dx + dz * dz) / (R * R))) * R * LF.flat;
}

// ---------- droplets: deterministic schedule ----------
const DROP_R = 0.046, FALL_T = 0.5, FALL_H = 2.6;
function buildDrops(S, L) {
  const mat = new THREE.MeshPhysicalMaterial({ color: 0xffffff, roughness: 0.03, metalness: 0, transmission: 1,
    thickness: 0.12, ior: 1.33, clearcoat: 1, clearcoatRoughness: 0.02, envMap: envTex, envMapIntensity: 1.8,
    specularIntensity: 1, attenuationColor: new THREE.Color(0xCFE0E8), attenuationDistance: 0.18 });
  const geo = new THREE.SphereGeometry(DROP_R, 32, 20);
  const rnd = mulberry32(2024);
  const drops = [];
  // scrubber: two side lanes beside the knob, landing on the upper face
  for (let i = 0; i < 10; i++) {
    const side = i % 2 ? 1 : -1;
    drops.push({ kind: 'S', ts: 2.05 + i * 0.5 + rnd() * 0.16,
      x: side * (0.315 + rnd() * 0.035), y: 0.2 + rnd() * 0.22, acc: 2.0 + rnd() * 0.7 });
  }
  // loofah: crown hits, front-biased so the absorption reads to camera
  for (let i = 0; i < 10; i++) {
    const a = rnd() * Math.PI * 2, r = 0.1 + rnd() * 0.3;
    const x = L.group.position.x + Math.cos(a) * r * 0.9, z = L.group.position.z + 0.12 + Math.sin(a) * r * 0.55;
    drops.push({ kind: 'L', ts: 2.3 + i * 0.5 + rnd() * 0.16, x, z, y: loofahTop(L, x, z) + DROP_R * 0.4 });
  }
  for (const d of drops) {
    d.mesh = new THREE.Mesh(geo, mat);
    d.mesh.matrixAutoUpdate = false;
    d.mesh.renderOrder = 2;
    scene.add(d.mesh);
  }
  return drops;
}

const _p = new THREE.Vector3(), _q = new THREE.Quaternion(), _s = new THREE.Vector3(), _n = new THREE.Vector3();
function updateDrop(d, t, S) {
  const tau = t - d.ts;
  const m = d.mesh;
  if (tau < 0) { m.visible = false; return; }
  m.visible = true;
  if (d.kind === 'S') {
    const zf = S.faceZ(d.x, d.y);
    const hit = new THREE.Vector3(d.x, d.y, zf + 0.0105 * 0.75 + DROP_R * 0.5).applyMatrix4(S.group.matrixWorld);
    if (tau < FALL_T) { // ease-in fall (constant g), stretched along velocity
      const k = tau / FALL_T;
      _p.set(hit.x, hit.y + FALL_H * (1 - k * k), hit.z);
      m.matrix.compose(_p, _q.identity(), _s.set(0.86, 1.18 + 0.2 * k, 0.86));
      return;
    }
    const u = tau - FALL_T;
    S.group.getWorldQuaternion(_q);
    // impact squash -> bead (damped wobble), then slide straight down the fall line
    const wob = Math.exp(-u * 14) * Math.cos(u * 46);
    const hold = 0.12, su = Math.max(0, u - hold);
    const slide = 0.5 * d.acc * su * su;
    const ly = d.y - slide;
    const yEnd = d.yEnd ??= (() => { let y = d.y; while (S.outline.rho(d.x, y - 0.005) < S.rhoE - 0.08) y -= 0.005; return y; })();
    if (ly > yEnd) {
      const z = S.faceZ(d.x, ly) ?? SCR.thick / 2;
      _p.set(d.x, ly, z + 0.0105 * 0.75 + DROP_R * 0.5 * (0.62 - 0.25 * wob)).applyMatrix4(S.group.matrixWorld);
      const stretch = Math.min(0.35, slide * 0.0 + Math.max(0, d.acc * su) * 0.12);
      m.matrix.compose(_p, _q, _s.set(1.05 + 0.35 * wob, (1.05 + 0.35 * wob) * (1 + stretch), 0.62 - 0.3 * wob));
      return;
    }
    // run off the bottom edge: short ballistic drop onto the shelf, then drain away to nothing
    const tEdge = hold + Math.sqrt(2 * (d.y - yEnd) / d.acc);
    const w = u - tEdge;
    const edge = new THREE.Vector3(d.x, yEnd, SCR.thick / 2 + DROP_R * 0.5).applyMatrix4(S.group.matrixWorld);
    const vEdge = Math.min(0.45, d.acc * (tEdge - hold));
    const down = new THREE.Vector3(0, -1, 0).applyQuaternion(_q).multiplyScalar(vEdge);
    const g = 9.0;
    const tLand = (-down.y + Math.sqrt(down.y * down.y + 2 * g * Math.max(0, edge.y - DROP_R * 0.3))) / g;
    if (w < tLand) {
      _p.copy(edge).addScaledVector(down, w); _p.y -= 0.5 * g * w * w;
      m.matrix.compose(_p, _q.identity(), _s.set(0.9, 1.2, 0.9));
      return;
    }
    const z = w - tLand, k = easeOut(z / 0.24);
    _p.copy(edge).addScaledVector(down, tLand); _p.y = 0.004;
    const spread = 1 + 0.5 * easeOut(z / 0.08);
    const shrink = 1 - k;
    if (shrink <= 0.001) { m.visible = false; return; }
    m.matrix.compose(_p, _q.identity(), _s.set(spread * shrink, 0.18 * shrink, spread * shrink));
    return;
  }
  // loofah: fall, squash on contact, then sink into the mesh and vanish
  if (tau < FALL_T) {
    const k = tau / FALL_T;
    _p.set(d.x, d.y + FALL_H * (1 - k * k), d.z);
    m.matrix.compose(_p, _q.identity(), _s.set(0.86, 1.18 + 0.2 * k, 0.86));
    return;
  }
  const u = tau - FALL_T;
  const squash = Math.exp(-u * 16);
  const k = easeOut(u / 0.42);
  if (k >= 0.999) { m.visible = false; return; }
  _p.set(d.x, d.y - 0.055 * k, d.z);
  const sc = 1 - k;
  m.matrix.compose(_p, _q.identity(), _s.set((1 + 0.3 * squash) * sc, (1 - 0.4 * squash) * sc, (1 + 0.3 * squash) * sc));
}

// ---------- loofah damp field ----------
const cCream = new THREE.Color(PAL.loofah).convertSRGBToLinear().multiplyScalar(1.08);
const cDamp = new THREE.Color(PAL.damp).convertSRGBToLinear();
const cMil = new THREE.Color(PAL.mildew).convertSRGBToLinear();
const cCore = new THREE.Color(0xE6D4BC), cCoreWet = new THREE.Color(0xA58E76);
function updateLoofah(L, drops, t) {
  const src = drops.filter(d => d.kind === 'L' && t > d.ts + FALL_T).map(d => {
    const age = t - d.ts - FALL_T;
    return [d.x, d.y - 0.05, d.z, 0.06 + 0.3 * (1 - Math.exp(-age / 1.1))];
  });
  const day = sstep(4.0, 7.2, t);             // Day 1 -> Day 3 soak-in
  const mold = sstep(5.6, 7.4, t);            // mottling appears late
  const W = L.world, col = L.col;
  const topY = L.cy * 2;
  for (let i = 0; i < L.n; i++) {
    const x = W[i * 3], y = W[i * 3 + 1], z = W[i * 3 + 2];
    let wet = 0;
    for (const s of src) {
      const dx = x - s[0], dz = z - s[2], dy = y - s[1];
      const dist = Math.sqrt(dx * dx + dz * dz + dy * dy * (dy < 0 ? 0.35 : 1.4)); // soaks downward
      wet = Math.max(wet, 1 - sstep(s[3] * 0.55, s[3], dist));
    }
    wet = Math.max(wet, day * (0.45 + 0.4 * (1 - y / topY)));     // pools toward the base over "days"
    wet = clamp(wet) * (0.82 + 0.18 * L.noise[i]);
    const c = _tmpC.copy(cCream).lerp(cDamp, wet * 0.85);
    const spot = mold * sstep(0.62, 0.9, L.noise[i]) * clamp(wet * 1.4);
    c.lerp(cMil, spot * 0.6);
    col[i * 3] = c.r; col[i * 3 + 1] = c.g; col[i * 3 + 2] = c.b;
  }
  L.fins.geometry.attributes.color.needsUpdate = true;
  L.fins.material.emissiveIntensity = 1 - 0.8 * day;
  L.coreMat.color.copy(cCore).lerp(cCoreWet, clamp(day + src.length * 0.03));
}
const _tmpC = new THREE.Color();

// ---------- camera: one continuous move (wide -> dolly in -> pull back to the same wide) ----------
const TARGET_W = new THREE.Vector3(-0.08, 0.5, -1.0), TARGET_C = new THREE.Vector3(0.0, 0.62, -1.0);
function updateCamera(t) {
  const k = ssstep(2.0, 4.0, t) * (1 - ssstep(7.5, 9.7, t));
  const breathe = Math.sin(Math.PI * t / DURATION);
  const az = -0.05 + 0.07 * breathe;             // slow orbit, returns exactly to the opening angle
  const el = lerp(0.1, 0.075, k);
  const dist = lerp(6.3, 4.6, k) * (1 - 0.012 * breathe);
  const tgt = TARGET_W.clone().lerp(TARGET_C, k);
  camera.position.set(tgt.x + Math.sin(az) * Math.cos(el) * dist, tgt.y + Math.sin(el) * dist, tgt.z + Math.cos(az) * Math.cos(el) * dist);
  camera.lookAt(tgt);
  camera.updateMatrixWorld();
}

// ---------- HTML overlays ----------
const $ = id => document.getElementById(id);
const TITLE = 'Two scrubbers. Same shower.';
function setOv(el, o, dy = 0) { el.style.opacity = o.toFixed(4); el.style.transform = (el.classList.contains('tag') ? 'translate(-50%,-100%) ' : '') + `translateY(${dy.toFixed(2)}px)`; }
function anchor(el, v3) {
  const p = v3.clone().project(camera);
  el.style.left = ((p.x * 0.5 + 0.5) * W).toFixed(1) + 'px';
  el.style.top = ((-p.y * 0.5 + 0.5) * H).toFixed(1) + 'px';
}
function updateOverlays(t, S, L) {
  // opening title types in, fades by 2s
  const n = Math.round(clamp((t - 0.25) / 1.0) * TITLE.length);
  $('typed').textContent = TITLE.slice(0, n);
  $('caret').style.opacity = t < 1.35 ? 1 : 0;
  const tIn = sstep(0.0, 0.3, t), tOut = 1 - sstep(1.6, 2.0, t);
  setOv($('title'), tIn * tOut, (1 - tIn) * 10 - (1 - tOut) * 8);

  // race tags, anchored above each object in 3D
  const rIn = sstep(4.0, 4.4, t), rOut = 1 - sstep(7.2, 7.6, t);
  anchor($('tagL'), new THREE.Vector3(L.group.position.x, L.cy * 2 + 0.32, L.group.position.z));
  anchor($('tagR'), new THREE.Vector3(0, SCR.b + 0.16, 0).applyMatrix4(S.group.matrixWorld));
  setOv($('tagL'), rIn * rOut, (1 - rIn) * 8);
  setOv($('tagR'), sstep(4.2, 4.6, t) * rOut, (1 - sstep(4.2, 4.6, t)) * 8);
  const dayIdx = sstep(5.0, 5.3, t) + sstep(6.2, 6.5, t); // 0..2 rolling digit
  $('rollIn').style.transform = `translateY(${(-dayIdx * 40).toFixed(2)}px)`;

  // end card
  const eIn = sstep(8.0, 8.6, t);
  setOv($('end'), eIn, (1 - eIn) * 12);
}

// ---------- build + public API ----------
buildStudio();
let S, L, drops;
async function init() {
  await document.fonts.load('500 150px Inter');
  await document.fonts.load('60px "Libre Caslon Display"');
  await document.fonts.ready;
  S = buildScrubber();
  L = buildLoofah({ x: LF.x, z: S.group.position.z + 0.05 });
  contactShadow(L.group.position.x, L.group.position.z, 0.5, 0.32, 0.26);
  contactShadow(S.group.position.x, S.group.position.z - 0.16, 0.62, 0.28, 0.36);
  drops = buildDrops(S, L);
  window.setTime(0);
}
window.setTime = (t) => {
  t = clamp(t, 0, DURATION);
  updateCamera(t);
  scene.updateMatrixWorld(true);
  for (const d of drops) updateDrop(d, t, S);
  updateLoofah(L, drops, t);
  updateOverlays(t, S, L);
  renderer.render(scene, camera);
  return t;
};
window.__ready = init().then(() => true);
