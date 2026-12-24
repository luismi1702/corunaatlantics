// Tela bajo el agua (XPBD). node simular.mjs  -> tmp/tela.bin (int16, cm*200) por fotograma
import fs from 'fs';
const D = new URL('./tmp/', import.meta.url), m = JSON.parse(fs.readFileSync(new URL('malla.json', D)));
const FPS = 30, DUR = 9.4, SUB = 10, dt = 1 / FPS / SUB, WARM = 2.5, YC = 40;
const n = m.p.length, tris = [...m.tf, ...m.tb];
const x = new Float64Array(n * 3), v = new Float64Array(n * 3), q = new Float64Array(n * 3), rest = new Float64Array(n * 3);
// media sección de la manga: distancia al eje del brazo, en la dirección del puño
function brazo(a, b) { const ax = Math.abs(a), u = (ax - 36.75) * .827 + (b - 44.75) * .562, l = (ax - 36.75) * -.562 + (b - 44.75) * .827; return l > 14 || Math.abs(u) > 7.5 ? 0 : 4.3 * Math.sqrt(1 - (u / 7.55) ** 2) * Math.min(1, (14 - l) / 5); }
for (let i = 0; i < n; i++) {
  const [a, b] = m.p[i]; const ax = Math.abs(a);
  const w = ax < 27 ? Math.sqrt(Math.max(0, 1 - (a / 27.2) ** 2)) : 0;       // tronco
  const s = Math.max(0, 1 - Math.abs(ax - 32) / 14) * 3;                       // mangas
  const br = brazo(a, b);
  const top = Math.min(1, Math.max(0, (75 - b) / 16));
  // la manga redonda es más estrecha que plana: se encoge hacia el eje del brazo
  const sg = Math.sign(a), uu = (ax - 36.75) * .827 + (b - 44.75) * .562, ll = (ax - 36.75) * -.562 + (b - 44.75) * .827;
  const kk = -.27 * uu * Math.min(1, Math.max(0, (ax - 25) / 5)) * Math.min(1, Math.max(0, (16 - ll) / 8));
  rest[3*i] = a * .95 + sg * kk * .827; rest[3*i+1] = b - YC + kk * .562; rest[3*i+2] = m.lado[i] * Math.max(Math.max(9 * w, s) * (0.25 + .75 * top) + .3, br);
}
// aristas y flexión
const e = new Map(), key = (a, b) => a < b ? a * 1e6 + b : b * 1e6 + a, E = [], B = [];
const dist2 = (a, b) => Math.hypot(m.p[a][0] - m.p[b][0], m.p[a][1] - m.p[b][1]);
for (const t of tris) for (let k = 0; k < 3; k++) {
  const a = t[k], b = t[(k + 1) % 3], c = t[(k + 2) % 3], K = key(a, b);
  if (e.has(K)) { const o = e.get(K); if (m.lado[c] * m.lado[o] >= 0) B.push([c, o, dist2(c, o)]); } else { e.set(K, c); E.push([a, b, dist2(a, b)]); }
}
const mk = (L) => ({ i: Int32Array.from(L.flatMap(l => [l[0], l[1]])), r: Float64Array.from(L.map(l => l[2])) });
// orden aleatorio: evita que el solver deje un sesgo diagonal
let sd = 5; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
for (const L of [E, B]) for (let i = L.length - 1; i > 0; i--) { const j = rnd() * (i + 1) | 0;[L[i], L[j]] = [L[j], L[i]]; }
const ce = mk(E), cb = mk(B);
const area = tris.map(([a, b, c]) => .5 * Math.abs((m.p[b][0]-m.p[a][0])*(m.p[c][1]-m.p[a][1])-(m.p[b][1]-m.p[a][1])*(m.p[c][0]-m.p[a][0])));
const mass = new Float64Array(n); tris.forEach((t, k) => t.forEach(i => mass[i] += area[k] / 3));
const ss = (t, a, b) => { t = Math.min(1, Math.max(0, (t - a) / (b - a))); return t * t * t * (t * (6 * t - 15) + 10); };
export const giro = t => .42 - .42 * ss(t, .6, 2.6) - .22 * ss(t, 2.4, 3.6) + (2 * Math.PI + .22) * ss(t, 3.2, 7.0) + .10 * Math.sin(t * 1.1);
const pos = t => [2.5 * Math.sin(t * .8), -55 * (1 - ss(t, -.3, 1.7)) + 2.2 * Math.sin(t * 1.3), 0];
const incl = t => [.10 * Math.sin(t * .9 + 1) - .12, .07 * Math.sin(t * .7)];
function marco(t) {
  const y = giro(t), [a, r] = incl(t), cy = Math.cos(y), sy = Math.sin(y), ca = Math.cos(a), sa = Math.sin(a), cr = Math.cos(r), sr = Math.sin(r), p = pos(t);
  // Ry * Rx * Rz
  return { R: [cy*cr+sy*sa*sr, -cy*sr+sy*sa*cr, sy*ca, ca*sr, ca*cr, -sa, -sy*cr+cy*sa*sr, sy*sr+cy*sa*cr, cy*ca], p };
}
const brz = m.p.map(([a, b]) => brazo(a, b));
const guia = new Float64Array(n);
for (let i = 0; i < n; i++) { const [a, b] = m.p[i], ax = Math.abs(a); const s = Math.max(0, Math.min(1, (b - 52) / 14)) * Math.max(0, Math.min(1, (30 - ax) / 8)); guia[i] = 6.5 + 55 * s + (ax > 27 ? 26 * Math.min(1, (ax - 27) / 4) * (m.lado[i] ? .5 : 1) : 0); }
function solve(c, al) {
  const I = c.i, R = c.r, A = al / (dt * dt);
  for (let k = 0, j = 0; k < R.length; k++, j += 2) {
    const a = I[j] * 3, b = I[j+1] * 3, wa = 1, wb = 1;
    const dx = q[a]-q[b], dy = q[a+1]-q[b+1], dz = q[a+2]-q[b+2], l = Math.sqrt(dx*dx+dy*dy+dz*dz) + 1e-9;
    const s = -(l - R[k]) / (wa + wb + A) / l;
    q[a] += dx*s; q[a+1] += dy*s; q[a+2] += dz*s; q[b] -= dx*s; q[b+1] -= dy*s; q[b+2] -= dz*s;
  }
}
function corriente(X, Y, Z, t, o) {
  o[0] = 11*Math.sin(.075*Y + 1.7*t + .05*Z) + 6*Math.sin(.17*Y - 2.3*t + .08*X);
  o[1] = 7*Math.sin(.08*X + 1.3*t) + 5*Math.sin(.15*Z + 1.9*t);
  o[2] = 20*Math.sin(.085*Y + .05*X + 1.9*t) + 15*Math.sin(.16*X - .09*Y + 2.6*t) + 10*Math.sin(.27*Y + .19*X - 3.1*t);
}
const nf = Math.round(DUR * FPS), out = new Int16Array(nf * n * 3), u = [0,0,0], F = new Float64Array(n * 3);
{ const { R, p } = marco(-WARM); for (let i = 0; i < n; i++) { const a = rest[3*i], b = rest[3*i+1], c = rest[3*i+2]; for (let k = 0; k < 3; k++) x[3*i+k] = R[3*k]*a+R[3*k+1]*b+R[3*k+2]*c+p[k]; } }
const T0 = Date.now();
for (let f = -WARM * FPS; f < nf; f++) {
  for (let s = 0; s < SUB; s++) {
    const t = f / FPS + s * dt, { R, p } = marco(t), p2 = marco(t + .01), om = .8 * (giro(t + .01) - giro(t)) / .01, vy = .8 * (p2.p[1] - p[1]) / .01; F.fill(0);
    for (let k = 0; k < tris.length; k++) {
      const [ia, ib, ic] = tris[k], a = ia*3, b = ib*3, c = ic*3;
      const ux=x[b]-x[a],uy=x[b+1]-x[a+1],uz=x[b+2]-x[a+2],wx=x[c]-x[a],wy=x[c+1]-x[a+1],wz=x[c+2]-x[a+2];
      let nx=uy*wz-uz*wy,ny=uz*wx-ux*wz,nz=ux*wy-uy*wx; const L=Math.hypot(nx,ny,nz)+1e-9; nx/=L;ny/=L;nz/=L;
      corriente((x[a]+x[b]+x[c])/3,(x[a+1]+x[b+1]+x[c+1])/3,(x[a+2]+x[b+2]+x[c+2])/3,t,u);
      const mx_=(x[a]+x[b]+x[c])/3-p[0], mz_=(x[a+2]+x[b+2]+x[c+2])/3; u[0]+=om*mz_; u[2]-=om*mx_; u[1]+=vy;   // el agua gira con ella
      const rx=u[0]-(v[a]+v[b]+v[c])/3, ry=u[1]-(v[a+1]+v[b+1]+v[c+1])/3, rz=u[2]-(v[a+2]+v[b+2]+v[c+2])/3;
      const vn=rx*nx+ry*ny+rz*nz, g=(L/2/3)*(5.5*vn+34);                       // arrastre normal + presión interior
      const h=(L/2/3)*.35;
      for (const i of [a,b,c]) { F[i]+=g*nx+h*rx; F[i+1]+=g*ny+h*ry; F[i+2]+=g*nz+h*rz; }
    }
    for (let i = 0; i < n; i++) {
      const a = rest[3*i], b = rest[3*i+1], c = rest[3*i+2];
      for (let k = 0; k < 3; k++) {
        const j = 3*i+k, tg = R[3*k]*a+R[3*k+1]*b+R[3*k+2]*c+p[k];
        // F entre masa, sumando implícito el arrastre para que no explote
        v[j] = (v[j] + dt * (F[j] / mass[i] + guia[i] * (tg - x[j]) + (k === 1 ? -10 : 0))) / (1 + dt * .6);
        q[j] = x[j] + v[j] * dt;
      }
    }
    solve(cb, 3e-4); solve(ce, 2e-8); solve(ce, 2e-8);
    // maniquí fino por dentro: el delante y el detrás no se cruzan
    for (let i = 0; i < n; i++) {
      const l = m.lado[i]; if (!l) continue; const j = 3*i, X=q[j]-p[0],Y=q[j+1]-p[1],Z=q[j+2]-p[2];
      const lx=R[0]*X+R[3]*Y+R[6]*Z, lz=R[2]*X+R[5]*Y+R[8]*Z, ax = Math.abs(m.p[i][0]);
      const mn = ax < 24 ? 5.2*Math.sqrt(1-(ax/24.5)**2)*Math.min(1,(76-m.p[i][1])/14) : .4;
      const d = Math.max(mn, ax > 25 ? brz[i] : 0) - l * lz; if (d > 0) { const g = l * d * .5; q[j]+=R[2]*g; q[j+1]+=R[5]*g; q[j+2]+=R[8]*g; }
    }
    for (let j = 0; j < n*3; j++) { v[j] = (q[j]-x[j])/dt; x[j] = q[j]; }
  }
  if (f >= 0) for (let j = 0; j < n*3; j++) out[f*n*3+j] = Math.round(x[j]*200);
}
let mx = 0; for (const w of x) mx = Math.max(mx, Math.abs(w));
fs.writeFileSync(new URL('tela.bin', D), Buffer.from(out.buffer));
console.log('fotogramas', nf, 'vértices', n, 'máx', mx.toFixed(1), (Date.now()-T0)/1000+'s');
