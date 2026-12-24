// Dallo stato dell'auto alle matrici dei suoi pezzi.
import { V, mul } from './math.js';
import { MACCHINE } from './assetti.js';
export const WB = .086, TR = .066, WR = .032;
export const T = (x, y, z) => new Float32Array([1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, x, y, z, 1]);
export const RZ = a => { const c = Math.cos(a), s = Math.sin(a); return new Float32Array([c, s, 0, 0, -s, c, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]); };
export const RY = a => { const c = Math.cos(a), s = Math.sin(a); return new Float32Array([c, 0, -s, 0, 0, 1, 0, 0, s, 0, c, 0, 0, 0, 0, 1]); };
export const RX = a => { const c = Math.cos(a), s = Math.sin(a); return new Float32Array([1, 0, 0, 0, 0, c, s, 0, 0, -s, c, 0, 0, 0, 0, 1]); };
export const chain = (...m) => m.reduce((a, b) => mul(a, b));
export function fromQuat(p, q, s = 1) { const [x, y, z, w] = q, a = x + x, b = y + y, c = z + z; return new Float32Array([(1 - y * b - z * c) * s, (x * b + w * c) * s, (x * c - w * b) * s, 0, (x * b - w * c) * s, (1 - x * a - z * c) * s, (y * c + w * a) * s, 0, (x * c + w * b) * s, (y * c - w * a) * s, (1 - x * a - y * b) * s, 0, p[0], p[1], p[2], 1]); }
export const SIDES = [[1, 1], [-1, 1], [1, -1], [-1, -1]]; // destra/sinistra, davanti/dietro
// c: { M, steer, wheels:[{dz, spin, blur}], flex:[x,y], lights, team (strato della carrozzeria), acc, auto, gomme, antenna, spia: [r, g, b, forza], X (dati del pacco dell'auto) }
const UNO = [1, 1, 1], DIETRO = RZ(Math.PI), FERMA = T(0, 0, 0);
export function poseCar(D, c, key) {
  const { M } = c, L = c.team, A = c.acc, N = c.auto ?? 'buggy', X = c.X, base = N === 'buggy', g = 'gomma_' + (c.gomme ?? 'serie') + '_', pa = base ? [.020, -.052, .045] : X.antenna ?? [0, -.1, .08];
  D.add(base ? 'corpo' : 'corpo_' + N, M, key + 'c', L, A, UNO, c.lights ?? 1); D.add('antenna_' + (c.antenna ?? 'serie'), chain(M, T(...pa), RX(c.flex?.[1] ?? 0), RY(c.flex?.[0] ?? 0)), key + 'a', L, A); if (c.spia) { const p = base ? [-.004, -.064, .0700] : [pa[0] - .013, pa[1], pa[2] - .0006]; D.add('spia', mul(M, T(...p)), key + 'q', L, A, c.spia, c.spia[3]); }
  if (N === 'ruspa') { const w = c.wheels, f = (((w[0].spin + w[1].spin) / 2 * WR / .01157) % 1 + 1) % 1; D.add(f < .5 ? 'cingolo_a' : 'cingolo_b', M, key + 'g', L, A); return; }
  for (let i = 0; i < 4; i++) {
    const [sx, sy] = SIDES[i], w = c.wheels[i], y = sy * WB, z = WR + w.dz, H = sx > 0 ? FERMA : DIETRO, k = key + i, st = sy > 0 ? RZ(-c.steer) : FERMA; if (X?.tre && sy > 0) { if (sx < 0) continue; const hub = chain(M, T(0, y, WR + (w.dz + c.wheels[1].dz) / 2), st, RX(-w.spin)); D.add(g + 's', hub, k + 'w', L, A); D.add(`cerchio_${N}_s`, hub, k + 'r', L, A, UNO, -(w.blur ?? 0)); continue; }
    const hub = chain(M, T(sx * TR, y, z), st, H), rota = chain(hub, RX(sx > 0 ? -w.spin : w.spin)), l = X?.stretta ? 's' : sy > 0 ? 'a' : 'p'; D.add(g + l, rota, k + 'w', L, A); D.add(`cerchio_${N}_${l}`, rota, k + 'r', L, A, UNO, -(w.blur ?? 0)); if (!base) continue;
    const th = Math.atan2(w.dz, .030), arm = chain(M, T(sx * .022, y, .0195), H, RY(-th)); D.add('braccio', arm, k + 'b', L, A); D.add('mozzo', hub, k + 'm', L, A); D.add('albero', chain(M, T(sx * .020, y, WR), H, RY(-th), T(.046, 0, 0)), k + 'd', L, A);
    const yo = sy > 0 ? .0195 : -.0215, a = [sx * (.022 + .022 * Math.cos(th)), y + yo, .0195 + .022 * Math.sin(th) + .004], b = [sx * .0295, y + yo, .0705], d = V.sub(b, a), n = V.len(d), zz = V.mul(d, 1 / n), x = V.norm(V.cross([0, 1, 0], zz)), yy = V.cross(zz, x), s = n / .046; D.add('ammo', mul(M, new Float32Array([...x, 0, ...yy, 0, zz[0] * s, zz[1] * s, zz[2] * s, 0, ...a, 1])), k + 's', L, A);
  }
}
// colore e nome di chi corre: la macchinina vinta o quella del boss hanno i loro
export const colore = c => MACCHINE[c.a?.macchina]?.acc ?? TEAMS[c.team].acc, nomeDi = c => c.boss?.n ?? TEAMS[c.team].n;
export const TEAMS = [{ n: 'Salotto', num: 7, acc: [.62, .06, .05] }, { n: 'Moka', num: 12, acc: [.70, .22, .03] }, { n: 'Battiscopa', num: 4, acc: [.72, .43, .02] }, { n: 'Pantofola', num: 23, acc: [.05, .34, .13] }, { n: 'Telecomando', num: 88, acc: [.62, .14, .02] }, { n: 'Latte Più', num: 1, acc: [.05, .20, .62] },
  // da qui in poi si vincono nel campionato (pipeline/livree_premio.py)
  { n: 'Tovaglia', num: 3, acc: [.60, .05, .05] }, { n: 'Champagne', num: 75, acc: [.70, .48, .15] }, { n: 'Girasole', num: 18, acc: [.75, .47, .02] }, { n: 'Segnaletica', num: 50, acc: [.80, .20, .01] }, { n: 'Progetto', num: 2, acc: [.05, .20, .58] }, { n: 'Fiocco', num: 25, acc: [.72, .70, .64] }, { n: 'Abete', num: 24, acc: [.04, .24, .09] }, { n: 'Zucca', num: 31, acc: [.05, .28, .06] }, { n: 'Ragnatela', num: 13, acc: [.45, .03, .03] }, { n: 'Mezzanotte', num: 0, acc: [.20, .08, .52] }];
export const DI_CASA = 6; // quante livree ci sono dall'inizio, e quante macchinine in griglia
