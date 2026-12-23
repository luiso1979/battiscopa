// Tastiera, controller (PlayStation, Xbox e simili) e dita. Il gioco vede sempre gli stessi comandi.
const clamp = (x, a, b) => x < a ? a : x > b ? b : x;
// Alcuni browser non riordinano i tasti ("mapping" vuoto): qui si rimettono nell'ordine standard.
// b: tasto standard -> tasto vero; a: assi delle due levette; l, r: asse del grilletto; hat: croce su un asse solo; dx, dy: croce su due assi
const RAW = { sony: { b: [1, 2, 0, 3, 4, 5, 6, 7, 8, 9, 10, 11], a: [0, 1, 2, 5], l: 3, r: 4, hat: 9 }, xbox: { b: [0, 1, 2, 3, 4, 5, -1, -1, 6, 7, 9, 10], a: [0, 1, 3, 4], l: 2, r: 5, dx: 6, dy: 7 } };
export const family = id => /054c|sony|dualshock|dualsense|playstation|^wireless controller/i.test(id) ? 'ps' : 'xb';
export class Input {
  constructor() {
    this.k = new Set(); this.hitk = new Set(); this.touch = { str: 0, thr: 0, brk: 0, hb: 0, use: false, on: false }; this.str = 0; this.any = null; this.dev = 'k'; this.ondev = null; this.onpad = null; this.old = []; this.v = []; this.ax = [0, 0, 0, 0]; this.rep = {}; this.seen = {}; this.pads = new Map(); this.blocked = false; this.rumble = true; this.rt = 0; this.kick = []; this.rumbling = false;
    addEventListener('keydown', e => { this.use('k'); if (e.repeat) { if (this.lock && /^(Arrow|Space)/.test(e.code)) e.preventDefault(); return; } this.k.add(e.code); this.hitk.add(e.code); if (this.lock && /^(Arrow|Space|Tab)/.test(e.code)) e.preventDefault(); this.any?.(e.code); });
    addEventListener('keyup', e => { this.k.delete(e.code); if (e.key === 'Meta') this.k.clear(); }); addEventListener('blur', () => this.k.clear()); this.drag = [0, 0]; this.wheel = 0; addEventListener('pointermove', e => { if (e.buttons && e.target.id === 'c') { this.drag[0] += e.movementX; this.drag[1] += e.movementY; } }); addEventListener('wheel', e => { this.wheel += e.deltaY; }, { passive: true });
  }
  use(d) { if (this.dev !== d) { this.dev = d; this.ondev?.(d); } }
  pressed(...c) { let r = false; for (const x of c) if (this.hitk.delete(x)) r = true; return r; }
  // ---------------------------------------------------------------- controller
  list() { try { return [...(navigator.getGamepads?.() ?? [])].filter(p => p && p.connected && p.axes.length > 1); } catch { this.blocked = true; return []; } }
  // porta tasti e assi nell'ordine standard: 0 croce/A, 1 cerchio/B, 2 quadrato/X, 3 triangolo/Y, 4-5 dorsali, 6-7 grilletti, 8 share/view, 9 options/menu, 10-11 levette, 12-15 croce
  norm(p) {
    const v = new Float32Array(16); if (p.mapping === 'standard') { for (let i = 0; i < 16; i++) v[i] = p.buttons[i]?.value ?? 0; return [v, [0, 1, 2, 3].map(i => p.axes[i] ?? 0)]; }
    const M = RAW[family(p.id) === 'ps' ? 'sony' : 'xbox'], A = p.axes; M.b.forEach((b, i) => { v[i] = b < 0 ? 0 : p.buttons[b]?.value ?? 0; }); for (const [i, a] of [[6, M.l], [7, M.r]]) { const k = p.index + ':' + a; if (A[a]) this.seen[k] = 1; if (this.seen[k] && A.length > a) v[i] = Math.max(v[i], (A[a] + 1) / 2); } // un grilletto mai toccato legge 0, non -1
    if (M.hat && A[M.hat] !== undefined && Math.abs(A[M.hat]) <= 1.01) { const h = Math.round((A[M.hat] + 1) * 3.5); v[12] = +(h === 7 || h === 0 || h === 1); v[15] = +(h >= 1 && h <= 3); v[13] = +(h >= 3 && h <= 5); v[14] = +(h >= 5 && h <= 7); if (!this.seen[p.index + ':h']) { if (A[M.hat] !== 0) this.seen[p.index + ':h'] = 1; else v[12] = v[13] = v[14] = v[15] = 0; } } if (M.dx) { v[14] = +(A[M.dx] < -.5); v[15] = +(A[M.dx] > .5); v[12] = +(A[M.dy] < -.5); v[13] = +(A[M.dy] > .5); } return [v, M.a.map(i => A[i] ?? 0)];
  }
  poll() {
    const L = this.list(), now = new Set(); for (const p of L) { const id = p.index + p.id; now.add(id); if (!this.pads.has(id)) { this.pads.set(id, p.id); this.onpad?.(true, p.id, family(p.id)); } } for (const [id, n] of this.pads) if (!now.has(id)) { this.pads.delete(id); this.onpad?.(false, n, family(n), this.cur === id); if (this.cur === id) { this.cur = null; this.v = []; this.old = []; this.ax = [0, 0, 0, 0]; } }
    if (!L.length) return null; let p = L.find(q => q.index + q.id === this.cur); for (const q of L) { const [v, a] = this.norm(q); if (v.some(x => x > .5) || Math.abs(a[0]) > .5 || Math.abs(a[1]) > .5) { if (this.cur !== q.index + q.id) { this.cur = q.index + q.id; this.old = []; } p = q; this.use(family(q.id)); break; } } p ??= L[0]; const [v, a] = this.norm(p); this.old = this.v; this.v = v; this.ax = a; this.p = p; return p;
  }
  down(i) { return (this.v[i] ?? 0) > .5; } edge(i) { return this.down(i) && !((this.old[i] ?? 0) > .5); }
  // menu: frecce della croce o levetta, con ripetizione
  menu(dt) { const a = this.ax, d = { up: this.down(12) || a[1] < -.6, down: this.down(13) || a[1] > .6, left: this.down(14) || a[0] < -.6, right: this.down(15) || a[0] > .6 }, r = { ok: this.edge(0), back: this.edge(1), start: this.edge(9), l: this.edge(4), r: this.edge(5) }; for (const k in d) { if (!d[k]) { this.rep[k] = 0; continue; } const t = this.rep[k] ?? 0; r[k] = !t; this.rep[k] = t + dt; if (this.rep[k] > .42) { r[k] = true; this.rep[k] = .30; } } return r; }
  read(dt) {
    const k = this.k, h = (...c) => c.some(x => k.has(x)), t = this.touch, p = this.poll(), o = { thr: h('ArrowUp', 'KeyW') ? 1 : 0, brk: h('ArrowDown', 'KeyS') ? 1 : 0, hb: h('Space') ? 1 : 0, str: (h('ArrowRight', 'KeyD') ? 1 : 0) - (h('ArrowLeft', 'KeyA') ? 1 : 0), use: this.pressed('ShiftLeft', 'ShiftRight', 'KeyX', 'Enter'), cam: this.pressed('KeyC'), back: h('KeyV', 'KeyB'), reset: this.pressed('KeyR'), pause: this.pressed('Escape', 'KeyP'), look: 0 };
    if (p) o.str = clamp(o.str + (this.down(15) ? 1 : 0) - (this.down(14) ? 1 : 0), -1, 1);
    // un tasto non e un angolo: sale in un decimo di secondo, torna piu in fretta
    const r = (o.str === 0 || Math.sign(o.str) !== Math.sign(this.str) ? 11 : 7.5) * dt; this.str += clamp(o.str - this.str, -r, r); o.str = this.str;
    if (p) { const v = this.v, a = this.ax, x = Math.abs(a[0]) < .08 ? 0 : (Math.abs(a[0]) - .08) / .90; if (x > Math.abs(o.str)) o.str = Math.sign(a[0]) * Math.min(1, x) ** 1.45; o.thr = Math.max(o.thr, v[7] < .04 ? 0 : v[7], this.down(0) ? 1 : 0); o.brk = Math.max(o.brk, v[6] < .04 ? 0 : v[6]); if (this.down(5) || this.down(1)) o.hb = 1; if (this.edge(4) || this.edge(2)) o.use = true; if (this.edge(3)) o.cam = true; if (this.edge(8)) o.reset = true; if (this.edge(9)) o.pause = true; if (this.down(11) || a[3] > .75) o.back = true; o.look = Math.abs(a[2]) > .15 ? a[2] : 0; }
    if (t.on) { if (Math.abs(t.str) > .02) o.str = t.str; o.thr = Math.max(o.thr, t.thr); o.brk = Math.max(o.brk, t.brk); o.hb = o.hb || t.hb; if (t.use) { o.use = true; t.use = false; } } return o;
  }
  // ---------------------------------------------------------------- vibrazione: un fondo continuo piu i colpi
  shock(v, ms = 130) { this.kick.push({ v: Math.min(1, v), t: ms / 1000 }); }
  shake(dt, low, high) { let lo = low, hi = high; for (const k of this.kick) { lo = Math.max(lo, k.v); hi = Math.max(hi, k.v * .6); k.t -= dt; } this.kick = this.kick.filter(k => k.t > 0); this.rt -= dt; if (this.rt > 0 && !(lo > (this.lo ?? 0) + .25)) return; const on = this.rumble && (lo > .02 || hi > .02) && this.dev !== 'k'; const m = this.p?.vibrationActuator; if (!m || (!on && !this.rumbling)) return; this.rt = .07; this.lo = on ? lo : 0; try { const q = on ? m.playEffect('dual-rumble', { startDelay: 0, duration: 130, strongMagnitude: clamp(lo, 0, 1), weakMagnitude: clamp(hi, 0, 1) }) : m.reset(); q?.catch?.(() => { }); } catch { } this.rumbling = on; }
}
