// Tastiera, controller (PlayStation, Xbox e simili) e dita. Il gioco vede sempre gli stessi comandi, una serie per giocatore.
const clamp = (x, a, b) => x < a ? a : x > b ? b : x;
// Alcuni browser non riordinano i tasti ("mapping" vuoto): qui si rimettono nell'ordine standard.
// b: tasto standard -> tasto vero; a: assi delle due levette; l, r: asse del grilletto; hat: croce su un asse solo; dx, dy: croce su due assi
const RAW = { sony: { b: [1, 2, 0, 3, 4, 5, 6, 7, 8, 9, 10, 11], a: [0, 1, 2, 5], l: 3, r: 4, hat: 9 }, xbox: { b: [0, 1, 2, 3, 4, 5, -1, -1, 6, 7, 9, 10], a: [0, 1, 3, 4], l: 2, r: 5, dx: 6, dy: 7 } };
export const family = id => /054c|sony|dualshock|dualsense|playstation|^wireless controller/i.test(id) ? 'ps' : 'xb';
export const padName = d => /dualsense/i.test(d.id) ? 'DualSense' : d.fam === 'ps' ? 'Controller PlayStation' : /xbox|xinput|045e/i.test(d.id) ? 'Controller Xbox' : 'Controller';
// tastiera intera (k) o divisa fra due persone: meta sinistra (ka), frecce (kb)
const TASTI = {
  k: { su: ['ArrowUp', 'KeyW'], giu: ['ArrowDown', 'KeyS'], sx: ['ArrowLeft', 'KeyA'], dx: ['ArrowRight', 'KeyD'], hb: ['Space'], usa: ['ShiftLeft', 'ShiftRight', 'KeyX', 'Enter'], vista: ['KeyC'], dietro: ['KeyV', 'KeyB'], rimetti: ['KeyR'], onda: ['KeyF'], piano: ['KeyE'] },
  ka: { su: ['KeyW'], giu: ['KeyS'], sx: ['KeyA'], dx: ['KeyD'], hb: ['Space'], usa: ['ShiftLeft', 'KeyQ'], vista: ['KeyC'], dietro: ['KeyV'], rimetti: ['KeyR'], onda: ['KeyF'], piano: ['KeyE'] },
  kb: { su: ['ArrowUp'], giu: ['ArrowDown'], sx: ['ArrowLeft'], dx: ['ArrowRight'], hb: ['ShiftRight'], usa: ['Enter'], vista: ['Period'], dietro: ['Comma'], rimetti: ['Backspace'], onda: ['Period'], piano: ['Comma'] } };
const giu = (d, i) => (d?.v[i] ?? 0) > .5, scatto = (d, i) => giu(d, i) && !((d.old[i] ?? 0) > .5);
export class Input {
  constructor() {
    this.k = new Set(); this.hitk = new Set(); this.touch = { str: 0, thr: 0, brk: 0, hb: 0, use: false, on: false }; this.sm = [0, 0]; this.any = null; this.dev = 'k'; this.ondev = null; this.onpad = null; this.rep = {}; this.seen = {}; this.pads = new Map(); this.cur = null; this.chi = null; this.blocked = false; this.rumble = 2;
    addEventListener('keydown', e => { this.use('k'); if (e.repeat) { if (this.lock && /^(Arrow|Space|Backspace)/.test(e.code)) e.preventDefault(); return; } this.k.add(e.code); this.hitk.add(e.code); if (this.lock && /^(Arrow|Space|Tab|Backspace)/.test(e.code)) e.preventDefault(); this.any?.(e.code); });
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
  // legge tutti i controller, una volta per fotogramma; cur e l'ultimo toccato. Il browser fa vedere un controller solo quando si preme un tasto: quel primo tasto lo sveglia e basta
  poll() {
    const now = new Set(); for (const p of this.list()) { const key = p.index + p.id; now.add(key); let d = this.pads.get(key); const nuovo = !d; if (nuovo) { d = { key, id: p.id, fam: family(p.id), v: [], old: [], ax: [0, 0, 0, 0], kick: [], rt: 0, lo: 0, on: false }; this.pads.set(key, d); this.onpad?.(true, d, true); } const [v, a] = this.norm(p); d.p = p; d.old = nuovo ? v : d.v; d.v = v; d.ax = a; if (v.some(x => x > .5) || Math.abs(a[0]) > .5 || Math.abs(a[1]) > .5) { this.cur = key; this.use(d.fam); } }
    for (const [key, d] of this.pads) if (!now.has(key)) { this.pads.delete(key); const mio = this.chi ? this.chi.includes(key) : this.cur === key || this.cur === null; if (this.cur === key) this.cur = null; this.onpad?.(false, d, mio); }
  }
  // due giocatori: con due controller uno a testa, con uno solo l'altro prende la tastiera, senza controller si divide la tastiera
  assegna(due, scambia = false) { if (!due) { this.chi = null; return; } const P = [...this.pads.keys()], c = P.length > 1 ? P.slice(0, 2) : P.length ? this.dev === 'k' ? ['k', P[0]] : [P[0], 'k'] : ['ka', 'kb']; this.chi = scambia ? c.reverse() : c; }
  pad(p = 0) { return this.chi ? this.pads.get(this.chi[p]) : this.pads.get(this.cur) ?? this.pads.values().next().value; }
  // k, ka, kb, ps, xb: serve a mostrare i tasti giusti a ciascuno
  comandi(p = 0) { const c = this.chi?.[p]; return !this.chi ? this.dev : c[0] === 'k' ? c : this.pads.get(c)?.fam ?? 'k'; }
  get ax() { return this.pad()?.ax ?? [0, 0, 0, 0]; }
  // menu: croce o levetta di qualunque controller, con ripetizione. croce: solo la croce, perche la levetta serve ad altro
  // b, x, y, start: tasti appena premuti, da chiunque; lato: dorsali di ciascun giocatore; grilli: i due grilletti; scorri: levetta destra
  menu(dt, croce = false) {
    const D = [...this.pads.values()], any = f => D.some(f), l = croce ? 9 : .6, d = { up: any(q => giu(q, 12) || q.ax[1] < -l), down: any(q => giu(q, 13) || q.ax[1] > l), left: any(q => giu(q, 14) || q.ax[0] < -l), right: any(q => giu(q, 15) || q.ax[0] > l) }, r = { ok: any(q => scatto(q, 0)), b: any(q => scatto(q, 1)), x: any(q => scatto(q, 2)), y: any(q => scatto(q, 3)), start: any(q => scatto(q, 9)), grilli: any(q => scatto(q, 7)) - any(q => scatto(q, 6)), scorri: D.reduce((a, q) => Math.abs(q.ax[3] ?? 0) > Math.max(.25, Math.abs(a)) ? q.ax[3] : a, 0), lato: [0, 1].map(p => { const q = this.pad(p); return !q || (p && !this.chi) ? 0 : scatto(q, 5) - scatto(q, 4); }) };
    for (const k in d) { if (!d[k]) { this.rep[k] = 0; continue; } const t = this.rep[k] ?? 0; r[k] = !t; this.rep[k] = t + dt; if (this.rep[k] > .42) { r[k] = true; this.rep[k] = .30; } } return r;
  }
  // spostarsi sulla pianta: tasti o levetta sinistra, senza filtri; la croce resta ai bottoni. onda: avanti o indietro di una frequenza
  muovi(p = 0) { const K = TASTI[this.chi ? this.chi[p] : 'k'], d = this.pad(p), h = q => K?.[q].some(x => this.k.has(x)) ? 1 : 0, a = x => Math.abs(x) < .16 ? 0 : x, o = { x: h('dx') - h('sx'), y: h('su') - h('giu'), onda: K && this.pressed(...K.onda) ? 1 : 0, piano: K ? this.pressed(...K.piano) : false }; if (d) { o.x = clamp(o.x + a(d.ax[0]), -1, 1); o.y = clamp(o.y - a(d.ax[1]), -1, 1); o.onda += scatto(d, 5) - scatto(d, 4); o.piano ||= scatto(d, 3); } return o; }
  read(dt, p = 0) {
    const g = this.chi ? this.chi[p] : 'k', K = TASTI[g], h = q => K ? q.some(x => this.k.has(x)) : false, e = q => K ? this.pressed(...q) : false, t = this.touch, d = this.pad(p), o = { thr: 0, brk: 0, hb: 0, str: 0, use: false, cam: false, back: false, reset: false, pause: this.pressed('Escape', 'KeyP'), look: 0 };
    if (K) { o.thr = h(K.su) ? 1 : 0; o.brk = h(K.giu) ? 1 : 0; o.hb = h(K.hb) ? 1 : 0; o.str = (h(K.dx) ? 1 : 0) - (h(K.sx) ? 1 : 0); o.use = e(K.usa); o.cam = e(K.vista); o.back = h(K.dietro); o.reset = e(K.rimetti); }
    if (d) o.str = clamp(o.str + (giu(d, 15) ? 1 : 0) - (giu(d, 14) ? 1 : 0), -1, 1);
    // un tasto non e un angolo: sale in un decimo di secondo, torna piu in fretta
    const r = (o.str === 0 || Math.sign(o.str) !== Math.sign(this.sm[p]) ? 11 : 7.5) * dt; this.sm[p] += clamp(o.str - this.sm[p], -r, r); o.str = this.sm[p];
    if (d) { const v = d.v, a = d.ax, x = Math.abs(a[0]) < .08 ? 0 : (Math.abs(a[0]) - .08) / .90; if (x > Math.abs(o.str)) o.str = Math.sign(a[0]) * Math.min(1, x) ** 1.45; o.thr = Math.max(o.thr, v[7] < .04 ? 0 : v[7], giu(d, 0) ? 1 : 0); o.brk = Math.max(o.brk, v[6] < .04 ? 0 : v[6]); if (giu(d, 5) || giu(d, 1)) o.hb = 1; if (scatto(d, 4) || scatto(d, 2)) o.use = true; if (scatto(d, 3)) o.cam = true; if (scatto(d, 8)) o.reset = true; if (scatto(d, 9)) o.pause = true; if (giu(d, 11) || a[3] > .75) o.back = true; o.look = Math.abs(a[2]) > .15 ? a[2] : 0; }
    if (t.on && !this.chi) { if (Math.abs(t.str) > .02) o.str = t.str; o.thr = Math.max(o.thr, t.thr); o.brk = Math.max(o.brk, t.brk); o.hb = o.hb || t.hb; if (t.use) { o.use = true; t.use = false; } } return o;
  }
  // ---------------------------------------------------------------- vibrazione: un fondo continuo piu i colpi. rumble: 0 niente, 1 leggera, 2 forte
  // sotto un sesto della forza i motorini non si sentono: chi vibra parte da li. Quelli di PlayStation sono piu deboli
  shock(v, ms = 130, p = 0) { this.pad(p)?.kick.push({ v: Math.min(1, v), t: ms / 1000 }); }
  shake(dt, low, high, p = 0) { const d = this.pad(p); if (!d) return; const g = (this.rumble > 1 ? 1 : .55) * (d.fam === 'ps' ? 1.25 : 1), fondo = x => x < .05 ? 0 : Math.min(.8, (.12 + 2 * (x - .05)) * g); let lo = fondo(low), hi = fondo(high); for (const k of d.kick) { lo = Math.max(lo, Math.min(1, k.v * g)); hi = Math.max(hi, Math.min(1, k.v * g * .85)); k.t -= dt; } d.kick = d.kick.filter(k => k.t > 0); d.rt -= dt; if (d.rt > 0 && !(lo > d.lo + .25)) return; const on = this.rumble && (lo > .02 || hi > .02) && (this.chi || this.dev !== 'k'), m = d.p?.vibrationActuator; if (!m || (!on && !d.on)) return; d.rt = .07; d.lo = on ? lo : 0; try { const q = on ? m.playEffect('dual-rumble', { startDelay: 0, duration: 130, strongMagnitude: clamp(lo, 0, 1), weakMagnitude: clamp(hi, 0, 1) }) : m.reset(); q?.catch?.(() => { }); } catch { } d.on = on; }
}
