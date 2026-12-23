// Dallo stato dell'auto alle matrici dei suoi pezzi.
import { V, mul } from './math.js';
export const WB = .086, TR = .066, WR = .032;
export const T = (x, y, z) => new Float32Array([1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, x, y, z, 1]);
export const RZ = a => { const c = Math.cos(a), s = Math.sin(a); return new Float32Array([c, s, 0, 0, -s, c, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]); };
export const RY = a => { const c = Math.cos(a), s = Math.sin(a); return new Float32Array([c, 0, -s, 0, 0, 1, 0, 0, s, 0, c, 0, 0, 0, 0, 1]); };
export const RX = a => { const c = Math.cos(a), s = Math.sin(a); return new Float32Array([1, 0, 0, 0, 0, c, s, 0, 0, -s, c, 0, 0, 0, 0, 1]); };
export const chain = (...m) => m.reduce((a, b) => mul(a, b));
export function fromQuat(p, q, s = 1) { const [x, y, z, w] = q, a = x + x, b = y + y, c = z + z; return new Float32Array([(1 - y * b - z * c) * s, (x * b + w * c) * s, (x * c - w * b) * s, 0, (x * b - w * c) * s, (1 - x * a - z * c) * s, (y * c + w * a) * s, 0, (x * c + w * b) * s, (y * c - w * a) * s, (1 - x * a - y * b) * s, 0, p[0], p[1], p[2], 1]); }
export const SIDES = [[1, 1], [-1, 1], [1, -1], [-1, -1]]; // destra/sinistra, davanti/dietro
// c: { M, steer, wheels:[{dz, spin, blur}], flex:[x,y], brake, lights, team, acc }
export function poseCar(D, c, key) {
  const { M } = c, L = c.team, A = c.acc; D.add('corpo', M, key + 'c', L, A, [1, 1, 1], c.lights ?? 1); D.add('antenna', chain(M, T(.020, -.052, .045), RX(c.flex?.[1] ?? 0), RY(c.flex?.[0] ?? 0)), key + 'a', L, A);
  for (let i = 0; i < 4; i++) {
    const [sx, sy] = SIDES[i], w = c.wheels[i], y = sy * WB, z = WR + w.dz, th = Math.atan2(w.dz, .030), H = sx > 0 ? T(0, 0, 0) : RZ(Math.PI), k = key + i, st = sy > 0 ? RZ(-c.steer) : T(0, 0, 0);
    const arm = chain(M, T(sx * .022, y, .0195), H, RY(-th)); D.add('braccio', arm, k + 'b', L, A); const hub = chain(M, T(sx * TR, y, z), st, H); D.add('mozzo', hub, k + 'm', L, A); D.add('albero', chain(M, T(sx * .020, y, WR), H, RY(-th), T(.046, 0, 0)), k + 'd', L, A);
    D.add(sy > 0 ? 'ruota_a' : 'ruota_p', chain(hub, RX(sx > 0 ? -w.spin : w.spin)), k + 'w', L, A, [1, 1, 1], w.blur ?? 0);
    const yo = sy > 0 ? .0195 : -.0215, a = [sx * (.022 + .022 * Math.cos(th)), y + yo, .0195 + .022 * Math.sin(th) + .004], b = [sx * .0295, y + yo, .0705], d = V.sub(b, a), l = V.len(d), zz = V.mul(d, 1 / l), x = V.norm(V.cross([0, 1, 0], zz)), yy = V.cross(zz, x), s = l / .046; D.add('ammo', mul(M, new Float32Array([...x, 0, ...yy, 0, zz[0] * s, zz[1] * s, zz[2] * s, 0, ...a, 1])), k + 's', L, A);
  }
}
export const TEAMS = [{ n: 'Salotto', num: 7, acc: [.62, .06, .05] }, { n: 'Moka', num: 12, acc: [.70, .22, .03] }, { n: 'Battiscopa', num: 4, acc: [.72, .43, .02] }, { n: 'Pantofola', num: 23, acc: [.05, .34, .13] }, { n: 'Telecomando', num: 88, acc: [.62, .14, .02] }, { n: 'Latte Più', num: 1, acc: [.05, .20, .62] }];
