// Il cartello delle curve, fatto qui e non dalla pipeline: un cartoncino in piedi su due mollette, con tre frecce. Due nodi: curva_dx e curva_sx.
// Misure in metri; davanti e verso -y, cioe verso chi arriva guardando +y
export function cartello(pal) {
  const V = [], I = [], nodes = [], tinta = pal.indexOf('tinta'), nero = pal.indexOf('nero'), legno = pal.indexOf('legno'); let f = 0;
  const quad = (P, n, m, ao = 255) => { const [a, b, c] = P, u = b.map((v, i) => v - a[i]), w = c.map((v, i) => v - a[i]), x = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]], k = V.length; if (x[0] * n[0] + x[1] * n[1] + x[2] * n[2] < 0) P = [...P].reverse(); for (const p of P) V.push([p, n, m, ao]); I.push(k, k + 1, k + 2, k, k + 2, k + 3); };
  const scatola = ([x0, y0, z0], [x1, y1, z1], m) => { for (let a = 0; a < 3; a++) for (const s of [0, 1]) { const b = (a + 1) % 3, c = (a + 2) % 3, L = [x0, y0, z0], H = [x1, y1, z1], P = [[0, 0], [1, 0], [1, 1], [0, 1]].map(([i, j]) => { const p = []; p[a] = s ? H[a] : L[a]; p[b] = i ? H[b] : L[b]; p[c] = j ? H[c] : L[c]; return p; }), n = [0, 0, 0]; n[a] = s ? 1 : -1; quad(P, n, m, a === 2 && !s ? 60 : 255); } };
  for (const [nome, s] of [['curva_dx', 1], ['curva_sx', -1]]) {
    const i0 = I.length; scatola([-.115, 0, .016], [.115, .003, .118], tinta); for (const x of [-.075, .075]) scatola([x - .007, -.024, 0], [x + .007, .027, .020], legno); // orlo nero e tre frecce, un pelo davanti al cartoncino
    const y = -.0005, front = [0, -1, 0], fascia = (x0, z0, x1, z1) => quad([[x0, y, z0], [x1, y, z0], [x1, y, z1], [x0, y, z1]], front, nero); fascia(-.115, .016, .115, .0205); fascia(-.115, .1135, .115, .118); fascia(-.115, .0205, -.1105, .1135); fascia(.1105, .0205, .115, .1135);
    for (let k = 0; k < 3; k++) for (const [z0, z1] of [[.026, .067], [.108, .067]]) { const u = -.092 + k * .060, t = .030, w = .034; quad([[u, z0], [u + t, z0], [u + t + w, z1], [u + w, z1]].map(([x, z]) => [x * s, y, z]), front, nero); }
    nodes.push({ n: nome, f: i0, c: I.length - i0 });
  }
  const nv = V.length, vb = new ArrayBuffer(nv * 24), F = new Float32Array(vb), i8 = new Int8Array(vb), u8 = new Uint8Array(vb); V.forEach(([p, n, m, ao], i) => { F.set(p, i * 6); for (let k = 0; k < 3; k++) i8[i * 24 + 12 + k] = n[k] * 127; u8[i * 24 + 20] = ao; u8[i * 24 + 21] = m; }); return { u8, i: Uint32Array.from(I), nodes, meta: {} };
}
