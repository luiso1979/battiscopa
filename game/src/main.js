// Punto d'ingresso: carica, tiene il tempo, passa da una schermata all'altra.
import { initGPU, device, opts } from './gpu.js';
import { Renderer } from './renderer.js';
import { Dynamic } from './dynamic.js';
import { Effects } from './fx.js';
import { loadPack } from './pack.js';
import { World } from './world.js';
import { Game, PACE } from './game.js';
import { Camera } from './camera.js';
import { Input } from './input.js';
import { Sound } from './sound.js';
import { Stage } from './stage.js';
import { UI, time } from './ui.js';
import { assist } from './assist.js';
import { Prof } from './prof.js';
import { ZONES } from './track.js';
import { TEAMS } from './carpose.js';
const Q = new URLSearchParams(location.search), clamp = (x, a, b) => x < a ? a : x > b ? b : x, KEY = 'battiscopa3';
const LEVELS = { low: { px: 1.0e6, smin: .5, smax: .72, dof: false, shafts: false, dust: 250, mirror: .34 }, mid: { px: 2.1e6, smin: .5, smax: .85, dof: true, shafts: true, dust: 600, mirror: .42 }, high: { px: 3.8e6, smin: .67, smax: 1, dof: true, shafts: true, dust: 900, mirror: .5 }, auto: { px: 2.4e6, smin: .45, smax: 1, dof: true, shafts: true, dust: 800, mirror: .45 } };
const unb64 = t => { const s = atob(JSON.parse(t)), a = new Uint8Array(s.length); for (let i = 0; i < a.length; i++) a[i] = s.charCodeAt(i); return a; };
class App {
  constructor() { this.o = { team: 0, level: 1, laps: 5, quality: 'auto', motion: !matchMedia('(prefers-reduced-motion: reduce)').matches, volume: .8, solo: false, help: true, rumble: true, best: {} }; try { Object.assign(this.o, JSON.parse(localStorage.getItem(KEY) ?? '{}')); } catch { } this.o.solo = false; if (!this.o.best || this.o.best.t) this.o.best = {}; this.mode = 'load'; this.back = 'menu'; this.gms = 8; this.scale = .75; this.hz = 60; this.slow = 0; this.ui = new UI(this); this.input = new Input(); this.snd = new Sound(); this.prof = new Prof(); this.snd.vol = this.o.volume; this.ui.choices(this.o); this.ui.device('k'); const I = this.input; I.rumble = this.o.rumble; I.ondev = d => this.ui.device(d); I.onpad = (on, id, f, mine) => { const n = /dualsense/i.test(id) ? 'DualSense' : f === 'ps' ? 'Controller PlayStation' : /xbox|xinput|045e/i.test(id) ? 'Controller Xbox' : 'Controller'; if (on) { this.ui.toast(n + ' collegato'); this.ui.device(f); I.dev = f; } else { this.ui.toast(n + ' scollegato'); if (mine && this.mode === 'gioco') this.act('pausa'); } }; }
  get best() { return this.o.best[this.o.level]; } set best(b) { this.o.best[this.o.level] = b; }
  save() { try { localStorage.setItem(KEY, JSON.stringify(this.o)); } catch { } }
  async boot() {
    const { ui } = this, ALL = 42.4e6, SAY = [[0, 'Apro le finestre…'], [.2, 'Passo la cera sul parquet…'], [.45, 'Appendo le tende…'], [.68, 'Sistemo i libri…'], [.86, 'Carico le pile…']]; let got = 0;
    const say = n => { got += n; const p = Math.min(1, got / ALL); ui.load(p * .92, SAY.findLast(s => p >= s[0])[1]); };
    // i dati binari viaggiano come testo base64 (assets/*.bin.json); le foto dei materiali come normali jpg
    const get = async u => { const bin = u.endsWith('.bin'), r = await fetch(bin ? u + '.json' : u); if (!r.ok) throw new Error(`${r.status} ${u}`); if (!bin || !r.body) { const b = await r.blob(); say(b.size); return new Response(bin ? unb64(await b.text()) : b); } const q = r.body.getReader(), C = []; for (;;) { const { done, value } = await q.read(); if (done) break; C.push(value); say(value.length); } return new Response(unb64(await new Blob(C).text())); };
    if (!navigator.gpu) { ui.fail('Serve WebGPU', 'Questo gioco disegna con WebGPU e questo browser non ce l’ha, o lo tiene spento. Funziona con Chrome ed Edge aggiornati, Safari 26 e Firefox recente su un computer con scheda grafica.'); return false; }
    try { await initGPU(); } catch (e) { ui.fail('Niente scheda grafica', 'Il browser ha WebGPU ma non trova una scheda grafica da usare. Prova a chiudere altre schede pesanti, o un altro browser.'); console.error(e); return false; }
    device.lost.then(i => { if (i.reason !== 'destroyed') { this.dead = true; ui.fail('Scheda grafica persa', 'Il sistema ha interrotto la grafica. Ricarica la pagina per ripartire.'); } });
    try {
      opts.half = matchMedia('(pointer: coarse)').matches && Math.min(screen.width, screen.height) < 900; if (opts.half && this.o.quality === 'auto') this.o.quality = 'low'; const R = this.R = new Renderer(document.getElementById('c')), b = 'assets/', W = loadPack(b + 'urti.bin', get); await R.load(b, () => { }, get); const [D, F, P] = await Promise.all([new Dynamic().load(R, b, get), new Effects().load(R, b, get), W]); ui.load(.97, 'Tutti in griglia…'); this.D = D; this.F = F; R.parts.push(D, F); this.W = World.from(P);
    } catch (e) { ui.fail('Il caricamento si è fermato', 'Un file della casa non è arrivato. Controlla la connessione e ricarica la pagina.'); console.error(e); return false; }
    this.G = new Game(this.W, 1 + Math.floor(Math.random() * 1e6)); this.S = new Stage(this.G, this.D, this.F, this.R); this.C = new Camera(this.W); this.quality(); addEventListener('resize', () => this.fit()); this.fit(); document.addEventListener('visibilitychange', () => { if (document.hidden && this.mode === 'gioco') this.act('pausa'); }); addEventListener('pointerdown', () => this.snd.start(), { once: false }); this.input.any = c => { this.snd.start(); if (c === 'KeyT') { this.prof.toggle(); document.getElementById('prof').hidden = !this.prof.on; } if (c === 'KeyM') { this.mute = !this.mute; this.snd.volume(this.mute ? 0 : this.o.volume); this.ui.toast(this.mute ? 'Audio spento' : 'Audio acceso'); } if (c === 'KeyG' && this.mode === 'gioco') { const m = this.G.cars[0]; m.auto = !m.auto; m.skill = PACE[this.G.level].skill + .06; this.robot = true; this.ui.toast(m.auto ? 'Guida da sola' : 'Guidi tu'); } if (this.mode !== 'gioco' && /^Arrow/.test(c) && !(document.activeElement?.type === 'range' && /Left|Right/.test(c))) this.ui.nav(c.slice(5).toLowerCase()); }; this.demo(); ui.load(1); this.go('menu'); return true;
  }
  quality() { const q = this.q = LEVELS[this.o.quality] ?? LEVELS.auto, R = this.R; Object.assign(R.opt, { dof: q.dof, shafts: q.shafts, mirror: q.mirror, motion: this.o.motion }); this.F.dust = q.dust; this.scale = clamp(this.scale, q.smin, q.smax); this.fit(); }
  fit() { if (!this.R) return; const w = innerWidth, h = innerHeight; let d = Math.min(devicePixelRatio || 1, 2); d = Math.min(d, Math.sqrt(this.q.px / (w * h))); this.R.opt.scale = this.scale; this.R.resize(Math.round(w * d), Math.round(h * d)); }
  // risoluzione che segue la scheda grafica: conta i fotogrammi arrivati tardi. Se vanno lisci prova a salire, se inciampa scende e per un po' non ci riprova.
  // I ritardi contano solo se la scheda e davvero piena: un singhiozzo del sistema non deve costare nitidezza.
  adapt(dt) {
    const q = this.q, cap = 1000 / (this.hz > 90 && !this.half ? this.hz : 60); this.at = (this.at ?? 0) + dt; this.fn = (this.fn ?? 0) + 1; this.fb = (this.fb ?? 0) + (dt * 1000 > cap * 1.5 ? 1 : 0); if (this.at < 1.2) return; const bad = this.fb / this.fn, now = performance.now(); this.at = this.fn = this.fb = 0; this.half = this.hz > 90 && this.o.quality !== 'low'; let s = this.scale;
    if (this.mode !== 'foto' && !((this.wait2 = (this.wait2 ?? 3) - 1) > 0)) { const g = this.gms / cap; if (bad > .30 && g > .85) s *= .86; else if (bad > .12 && g > .95) { if ((this.nb = (this.nb ?? 0) + 1) > 1) s *= .93; } else { this.nb = 0; if (g < .97 && (bad < .05 || g < .8)) { if ((this.ng = (this.ng ?? 0) + 1) > 1) s *= 1.08; } else this.ng = 0; } if (s < this.scale) { this.top = this.scale - .02; this.topN = Math.min(5, (this.topN ?? 0) + 1); this.topT = now + 15000 * 2 ** this.topN; } s = clamp(Math.round(s * 32) / 32, q.smin, now < (this.topT ?? 0) ? Math.max(q.smin, Math.min(q.smax, this.top)) : q.smax); }
    if (Math.abs(s - this.scale) > .015) { this.scale = s; this.wait2 = 2; this.ng = this.nb = 0; this.fit(); } const fps = (1000 / Math.max(this.fms, 1)).toFixed(0); if (this.prof.on) this.ui.put('prof', `${this.R.w} × ${this.R.h} → ${this.R.W} × ${this.R.H}   ${fps} al secondo   triangoli ${(this.R.tri / 1e3).toFixed(0)} mila   ` + this.prof.text()); this.ui.put('stat', `${this.R.w} × ${this.R.h} punti portati a ${this.R.W} × ${this.R.H}, ${fps} fotogrammi al secondo`);
  }
  demo() { const G = this.G; G.setup(this.o.team, 50, 1); G.cars[0].auto = true; G.cars[0].skill = .9; G.ev.length = 0; this.wait = 7; this.C.shot = 0; this.C.st = 0; this.R.cut = true; this.F.wipe = true; }
  go(m) { if (m === 'guida') { let ok = true; try { const P = document.permissionsPolicy ?? document.featurePolicy; ok = P?.allowsFeature?.('gamepad') ?? true; } catch { } this.input.list(); this.ui.padNote(this.input.blocked || !ok || !navigator.getGamepads); } this.mode = m; if (m === 'gioco') document.activeElement?.blur?.(); this.ui.screen(m); this.input.lock = m === 'gioco'; this.ui.choices(this.o); }
  act(a, v) {
    this.snd.start(); this.snd.event({ t: 'ui' }, this.G, this.cam ?? { pos: [0, 0, 0] }); const { o, G, C } = this; switch (a) {
      case 'gara': case 'prova': o.solo = a === 'prova'; this.box(); break; case 'guida': case 'opzioni': this.back = this.mode; this.go(a); break; case 'indietro': this.go(this.back); break; case 'menu': this.demo(); this.go('menu'); break;
      case 'squadra': o.team = (o.team + +v + TEAMS.length) % TEAMS.length; this.save(); this.box(); break; case 'pick': { const [k, x] = v.split(':'); o[k] = k === 'quality' ? x : x === 'true' ? true : x === 'false' ? false : +x; this.save(); this.ui.choices(o); if (k === 'quality' || k === 'motion') this.quality(); this.input.rumble = o.rumble; if (k === 'rumble' && o.rumble) this.input.shock(.6, 200); break; } case 'tasti': this.ui.guide(v); break; case 'set': { const [k, x] = v.split(':'); o[k] = +x; this.mute = false; this.save(); this.snd.volume(o.volume); break; }
      case 'via': G.setup(o.team, o.solo ? 999 : o.laps, o.level, o.solo); this.begin(); break; case 'rifai': G.setup(o.team, G.laps, o.level, o.solo); this.begin(); break; case 'pausa': if (this.mode === 'gioco' && G.state !== 'end') { this.back = 'pausa'; this.go('pausa'); } break; case 'pausa2': this.scale = this.was ?? this.scale; this.fit(); this.go('pausa'); break; case 'riprendi': this.go('gioco'); break; case 'foto': { const g = this.S.view[0], o = g.pt([0, 0, 0], [0, 0, 0]), p = this.cam.pos; C.ph = { a: Math.atan2(p[1] - o[1], p[0] - o[0]), h: .10, r: .45, f: 42, ap: 5, x: 0 }; this.was = this.scale; this.scale = 1; this.fit(); this.go('foto'); break; } case 'pieno': try { const e = document.documentElement, q = document.fullscreenElement ? document.exitFullscreen() : (e.requestFullscreen ?? e.webkitRequestFullscreen).call(e); q?.catch?.(() => this.ui.toast('Qui lo schermo intero non è permesso')); } catch { this.ui.toast('Qui lo schermo intero non è permesso'); } break;
    }
  }
  box() { const G = this.G, o = this.o; G.setup(o.team, 3, 1, true); const c = G.cars[0]; c.place(6.46, .96, -.75, .012); for (let i = 0; i < 16; i++) c.pt([0, 0, .04], c.sph[i]); c.s = 28; this.R.cut = true; this.F.wipe = true; if (this.mode !== 'box') this.C.orb = 0; this.go('box'); }
  begin() { const { G, C } = this; G.start(); G.ev.length = 0; C.cut = true; C.orb = 0; C.shake = 0; this.R.cut = true; this.F.wipe = true; this.split = []; this.zone = ''; this.over = 0; this.isRecord = false; this.robot = false; this.ui.zone = 'x'; this.ui.msgT = 0; this.go('gioco'); if (this.input.touch.on && innerHeight > innerWidth) this.ui.toast('Gira il telefono: si vede molto meglio'); }
  // giri: tempi intermedi ogni metro, confronto col migliore
  splits() { const { G, o } = this, c = G.cars[0], T = G.T, u = Math.floor((((c.s - 1.05) % T.L) + T.L) % T.L), t = G.time - c.last; if (this.split[u] === undefined && !(u > 30 && t < 3)) { this.split[u] = +t.toFixed(3); const b = this.best?.sp?.[u]; this.delta = b != null ? t - b : null; } }
  events() {
    const { G, S, C, ui, snd, o } = this, cam = this.cam ?? { pos: [0, 0, 0] }, play = this.mode === 'gioco'; for (const e of G.ev) {
      if (play || this.mode === 'fine') snd.event(e, G, cam); const me = e.c === G.cars[0]; switch (e.t) {
        case 'beep': if (play) ui.msg(String(e.n), .9, true); break; case 'go': if (play) ui.msg('Via!', .8, true); break;
        case 'hit': if (me && e.v > .7) { C.hit(Math.min(1, e.v * .22)); this.input.shock(e.v * .26, 120); } if (e.v > 1.6) S.bits(e.p, 4, [.5, .48, .44], .7); break; case 'land': if (me) { C.hit(Math.min(1, e.v * 1.4)); this.input.shock(clamp(e.v * 2.4, .2, 1), 170); } break; case 'bump': if (me || e.d === G.cars[0]) { C.hit(Math.min(.7, e.v * .25)); this.input.shock(e.v * .35, 110); } break;
        case 'pick': S.bits([e.p[0], e.p[1], e.p[2] + .05], 7, [.95, .62, .05], .8); break; case 'use': if (play && !me && e.k === 'radio' && G.cars[0].jam > 0) ui.msg('Interferenza!', 1.2); break;
        case 'lap': if (me) { const t = e.time, b = this.best?.t ?? Infinity; if (t < b && play && !this.robot) { this.best = { t: +t.toFixed(3), sp: this.split }; this.isRecord = true; this.save(); if (play && G.solo && b < Infinity) ui.toast('Giro migliore: ' + time(t)); } this.split = []; if (play && e.n < G.laps) ui.msg(e.n === G.laps - 1 ? 'Ultimo giro' : time(t), 1.6); } break; case 'finish': if (me) { this.over = 2.4; S.confetti(e.c.p); if (play) ui.msg(['Primo!', 'Secondo', 'Terzo', 'Quarto', 'Quinto', 'Ultimo'][e.pos - 1], 2.2, true); } break;
      }
    } G.ev.length = 0;
  }
  tick(dt) { // un fotogramma di gioco: ritorna la camera
    const { G, C, S, input, ui, o } = this, me = G.cars[0]; let cam; const play = this.mode === 'gioco', still = this.mode === 'pausa' || this.mode === 'foto' || (this.back === 'pausa' && (this.mode === 'opzioni' || this.mode === 'guida')); if (still) dt = 0;
    const i = input.read(Math.max(dt, .001)), rd = dt || 1 / 60; if (play) {
      if (!me.done) { const rev = i.brk > .1 && me.fwd < .25 && i.thr < .1; me.inp.thr = G.state === 'race' ? (rev ? -i.brk : i.thr) : 0; me.inp.brk = rev ? 0 : i.brk; me.inp.hb = i.hb ? 1 : 0; me.inp.str = me.auto ? me.inp.str : assist(me, this.W, G.T, i.str, o.help && !i.hb && !me.dr ? PACE[G.level].help : 0); } if (i.use) G.use(me); if (i.cam) C.view = (C.view + 1) % 3; if (i.reset && G.state === 'race') { G.respawn(me, 'mano'); C.cut = true; } C.back = i.back; C.side = i.look; if (i.pause) this.act('pausa');
    } else {
      const n = input.menu(rd), m = this.mode, bk = () => { if (m === 'foto') this.act('pausa2'); else if (m === 'pausa') this.act('riprendi'); else if (m === 'box' || m === 'fine') this.act('menu'); else if (m === 'guida' || m === 'opzioni') this.act('indietro'); }; if (n.start && m === 'pausa') this.act('riprendi'); else if (n.start && m === 'box') this.act('via'); else if (n.back || (i.pause && !n.start)) bk(); else if (n.ok) { const e = document.activeElement; if (e && e !== document.body) e.click(); else ui.nav('down'); } else if (m === 'box' && (n.l || n.r)) this.act('squadra', n.l ? '-1' : '1'); else for (const d of ['up', 'down', 'left', 'right']) if (n[d]) ui.nav(d);
    }
    if (this.mode === 'menu' && G.state === 'menu' && (this.wait -= dt) < 0) G.start(); if (this.mode !== 'box' || true) G.update(dt); if (this.mode === 'box') { me.v = [0, 0, 0]; } this.events();
    S.update(dt); const g = S.view[0]; if (this.mode === 'foto') cam = C.photo(g, input, rd); else if (dt === 0 && this.cam) cam = { ...this.cam, shutter: 0 }; else if (this.mode === 'box') cam = C.garage(g, dt); else if (play) { if (me.done && this.over < 1.2) cam = C.finish(g, dt); else cam = C.chase(g, dt); } else if (this.mode === 'fine') cam = C.finish(g, dt); else cam = C.tour(dt); if (cam.cutNow) this.R.cut = true; this.R.look.fade = cam.fade ?? 1; this.D.focus = this.mode === 'menu' || this.mode === 'load' || (!play && this.back === 'menu' && this.mode !== 'box' && this.mode !== 'fine') ? cam.at ?? cam.pos : g.p; this.R.focusPt = this.D.focus; this.cam = cam;
    if (play) { if (G.state === 'race') this.splits(); const z = ZONES.findLast(q => me.s >= q[1])?.[0] ?? ''; ui.hud(G, dt, { record: this.best?.t, delta: this.delta, zone: z }); if (me.done && (this.over -= dt) < -1.6) { ui.results(G, { record: this.best?.t, isRecord: this.isRecord }); this.go('fine'); } } if (this.mode === 'fine' && (this.rt = (this.rt ?? 0) + dt) > .5) { this.rt = 0; ui.results(G, { record: this.best?.t, isRecord: this.isRecord }); }
    this.snd.update(G, cam, dt, play || this.mode === 'fine'); this.feel(rd, play && dt > 0 ? me : null); return cam;
  }
  // cio che le mani sentono: fughe del pavimento, slittamento, scarica, colpi
  feel(dt, c) { let lo = 0, hi = 0; if (c && !c.done) { let sl = 0, k = 0; for (const w of c.wheels) if (w.on) { sl = Math.max(sl, w.slip, w.side); k = w.k; } const v = Math.min(1, c.speed / 5); if (c.on) { hi = v * [.05, .10, .06, .13, .05][k]; lo = clamp((sl - 1) * .10, 0, .28); hi = Math.max(hi, lo * .9); } if (c.boost > 0) { lo = Math.max(lo, .22); hi = Math.max(hi, .55); } if (c.jam > 0) hi = Math.max(hi, .5 * (Math.sin(this.G.t * 60) > 0)); } this.input.shake(dt, lo, hi); }
  loop() {
    let last = performance.now(), prev = last, busy = 0, n = 0; const D = []; const f = now => {
      if (this.dead) return; requestAnimationFrame(f); const gap = now - prev; prev = now; if (D.length < 90 && gap > 2 && gap < 60) { D.push(gap); if (D.length === 90) { D.sort((a, b) => a - b); this.hz = 1000 / D[30]; } } n++; if ((this.half && n & 1) || busy > 1) return; const ms = Math.min(250, now - last); last = now; this.fms = (this.fms ?? 16) * .94 + ms * .06;
      const c0 = performance.now(), dt = clamp(ms / 1000, .001, .05), cam = this.tick(dt); this.adapt(ms / 1000); const t0 = performance.now(); busy++; this.prof.begin(); this.R.frame(cam, dt); this.prof.end(performance.now() - c0); device.queue.onSubmittedWorkDone().then(() => { busy--; if (!busy) this.gms = this.gms * .92 + (performance.now() - t0) * .08; }, () => { busy--; });
    }; requestAnimationFrame(f);
  }
}
const app = window.app = new App(); if (!Q.has('prova')) app.boot().then(ok => ok && app.loop());
