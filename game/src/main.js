// Punto d'ingresso: carica, tiene il tempo, passa da una schermata all'altra.
import { initGPU, device, opts } from './gpu.js';
import { Renderer } from './renderer.js';
import { Dynamic } from './dynamic.js';
import { Effects } from './fx.js';
import { loadPack } from './pack.js';
import { World } from './world.js';
import { Game, PACE } from './game.js';
import { Camera } from './camera.js';
import { Input, padName } from './input.js';
import { Sound } from './sound.js';
import { Stage } from './stage.js';
import { UI, time } from './ui.js';
import { assist } from './assist.js';
import { Prof } from './prof.js';
import { MAPPE, unisci } from './mappe.js';
import { SUOLI } from './suoli.js';
import { TEAMS, DI_CASA } from './carpose.js';
import { SceltaPosto } from './posto.js';
import { Banco } from './banco.js';
import { DI_SERIE, PEZZI, MACCHINE } from './assetti.js';
import { giri, giro } from './giri.js';
import { CAPITOLI, tappe, aperto, fatta, fatte, superata, vinci, premio, doveSiVince } from './campionato.js';
import { BOSS } from './boss.js';
const VUOTA = [{ pos: [0, 0, 0], right: [1, 0, 0] }], POSTI = ['Primo!', 'Secondo', 'Terzo', 'Quarto', 'Quinto', 'Ultimo'];
const Q = new URLSearchParams(location.search), clamp = (x, a, b) => x < a ? a : x > b ? b : x, KEY = 'battiscopa3';
const LEVELS = { low: { px: 1.0e6, smin: .5, smax: .72, dof: false, shafts: false, dust: 250, mirror: .34 }, mid: { px: 2.1e6, smin: .5, smax: .85, dof: true, shafts: true, dust: 600, mirror: .42 }, high: { px: 3.8e6, smin: .67, smax: 1, dof: true, shafts: true, dust: 900, mirror: .5 }, auto: { px: 2.4e6, smin: .45, smax: 1, dof: true, shafts: true, dust: 800, mirror: .45 } };
const ATTESA = [[0, 'Apro le finestre…'], [.2, 'Passo la cera sul pavimento…'], [.45, 'Appendo le tende…'], [.68, 'Sistemo i libri…'], [.86, 'Carico le pile…']];
const unb64 = t => { const s = atob(JSON.parse(t)), a = new Uint8Array(s.length); for (let i = 0; i < a.length; i++) a[i] = s.charCodeAt(i); return a; };
// una vista larga e bassa, o stretta e alta, vuole un altro obiettivo
const largo = (f, a) => { const k = a / 1.7; return 2 * Math.atan(clamp(Math.tan(f / 2) / (k > 1.25 ? (k / 1.25) ** .8 : k < .75 ? (k / .75) ** .6 : 1), .2, 1.1)); };
class App {
  constructor() { this.o = { team: 0, level: 1, laps: 5, quality: 'auto', motion: !matchMedia('(prefers-reduced-motion: reduce)').matches, volume: .8, musica: .7, solo: false, due: false, team2: 1, dir: 'o', help: true, rumble: true, mappa: 'casa', best: {}, kit: [{}, {}], posti: {}, giro: {}, vinti: [], fatte: [], tutto: false }; try { Object.assign(this.o, JSON.parse(localStorage.getItem(KEY) ?? '{}')); } catch { } this.o.solo = this.o.due = false; { const b = this.o.best; if (!b || b.t) this.o.best = {}; else if (b[0] || b[1] || b[2]) this.o.best = { casa: b }; } // i primi record erano solo dell'appartamento
    this.mode = 'load'; this.back = 'menu'; this.gms = 8; this.scale = .75; this.hz = 60; this.slow = 0; this.ui = new UI(this); this.input = new Input(); this.snd = new Sound(); this.prof = new Prof(); this.P = new SceltaPosto(this); this.B = new Banco(this); this.snd.vol = this.o.volume; this.snd.mus = this.o.musica; this.ui.choices(this.o); this.ui.device('k'); const I = this.input; I.rumble = this.o.rumble; I.ondev = d => { this.ui.device(d); this.ui.comandi(I); }; I.onpad = (on, d, mio) => { this.ui.toast(padName(d) + (on ? ' collegato' : ' scollegato')); if (on) I.use(d.fam); if (this.mode === 'box' && this.o.due) this.assegna(); else if (!on && mio && this.mode === 'gioco') this.act('pausa'); this.ui.comandi(I); }; }
  // in due: chi usa quale comando
  assegna() { this.input.assegna(this.o.due, this.scambio); this.ui.comandi(this.input); }
  get best() { return this.o.best[this.G.id]?.[this.o.level]; } set best(b) { (this.o.best[this.G.id] ??= {})[this.o.level] = b; }
  // che cosa c'e nel garage: pezzi e macchine vinti
  get aperto() { return this.o.tutto && !this.camp; }
  premioDi(k, v) { return doveSiVince(k + ':' + v, MAPPE); }
  ha(k, v) { return DI_SERIE[k] === v || this.aperto || this.o.vinti.includes(k + ':' + v); }
  pezzi(k) { return Object.keys(PEZZI[k]).filter(v => this.ha(k, v)); }
  garage() { return Object.keys(MACCHINE).filter(m => m === 'buggy' || this.aperto || this.o.vinti.includes('auto:' + m)); }
  livree() { return TEAMS.map((_, i) => i).filter(i => i < DI_CASA || this.aperto || this.o.vinti.includes('vernice:' + i)); }
  // cio che va scaricato per disegnare la macchinina del giocatore i
  serve(i) { const m = this.kit(i).macchina, t = this.o[i ? 'team2' : 'team']; return m !== 'buggy' ? m : t >= DI_CASA ? 'v' + t : null; }
  // chi si vede in casa: chi gioca, e il padrone di casa se c'e
  gente(...L) { return this.D.gente(L).catch(e => console.error(e)); }
  // cio che sta sul banco del giocatore i: quello che non e ancora suo torna di serie
  kit(i) { const k = this.o.kit[i] ?? {}, pezzi = { ...DI_SERIE, ...k.pezzi }; for (const q in pezzi) if (!PEZZI[q]?.[pezzi[q]] || !this.ha(q, pezzi[q])) pezzi[q] = DI_SERIE[q]; return { macchina: this.garage().includes(k.macchina) ? k.macchina : 'buggy', pezzi }; }
  // macchina, pezzi e posto di chi gioca, da dare alla gara
  umani() { const { o } = this, P = o.posti[this.M.id] ?? []; return Array.from({ length: o.due ? 2 : 1 }, (_, i) => ({ ...this.kit(i), posto: P[i] ?? this.M.posti[i] })); }
  save() { try { localStorage.setItem(KEY, JSON.stringify(this.o)); } catch { } }
  async boot() {
    const { ui } = this; this.snd.prepara();
    if (!navigator.gpu) { ui.fail('Serve WebGPU', 'Questo gioco disegna con WebGPU e questo browser non ce l’ha, o lo tiene spento. Funziona con Chrome ed Edge aggiornati, Safari 26 e Firefox recente su un computer con scheda grafica.'); return false; }
    try { await initGPU(); } catch (e) { ui.fail('Niente scheda grafica', 'Il browser ha WebGPU ma non trova una scheda grafica da usare. Prova a chiudere altre schede pesanti, o un altro browser.'); console.error(e); return false; }
    device.lost.then(i => { if (i.reason !== 'destroyed') { this.dead = true; ui.fail('Scheda grafica persa', 'Il sistema ha interrotto la grafica. Ricarica la pagina per ripartire.'); } });
    opts.half = matchMedia('(pointer: coarse)').matches && Math.min(screen.width, screen.height) < 900; if (opts.half && this.o.quality === 'auto') this.o.quality = 'low';
    this.R = new Renderer(document.getElementById('c')); this.D = new Dynamic(); this.F = new Effects(); this.R.parts.push(this.D, this.F); this.gio = [0, 1].map(() => ({ split: [], delta: null, over: 0 })); this.nv = 1; if (!await this.apri(this.o.mappa)) return false;
    addEventListener('resize', () => this.fit()); document.addEventListener('visibilitychange', () => { if (document.hidden && this.mode === 'gioco') this.act('pausa'); }); addEventListener('pointerdown', () => this.snd.start(), { once: false }); this.input.any = c => { this.snd.start(); if (c === 'KeyT') { this.prof.toggle(); document.getElementById('prof').hidden = !this.prof.on; } if (c === 'KeyM') { this.mute = !this.mute; this.snd.zitto(this.mute); this.ui.toast(this.mute ? 'Audio spento' : 'Audio acceso'); } if (c === 'KeyG' && this.mode === 'gioco') { const m = this.G.cars[0]; m.auto = !m.auto; m.skill = PACE[this.G.level].skill + .06; this.robot = true; this.ui.toast(m.auto ? 'Guida da sola' : 'Guidi tu'); } if (this.mode !== 'gioco' && this.mode !== 'posto' && /^Arrow/.test(c) && !(document.activeElement?.type === 'range' && /Left|Right/.test(c))) this.ui.nav(c.slice(5).toLowerCase()); }; ui.comandi(this.input); this.go('menu'); return true;
  }
  // apre una casa: dati, solidi, disegno. Durante l'attesa si vede solo la schermata di caricamento
  async apri(id, percorso = this.o.giro[id]) {
    const { ui, R, D, F, o } = this, M0 = MAPPE.find(m => m.id === id) ?? MAPPE[0]; if (this.M?.id === M0.id) return true; this.ferma = true; this.go('load'); ui.load(0, 'Accendo la luce…'); ui.casa(M0.nome); let got = 0, all = M0.peso ?? 42.4e6; const SAY = M0.attesa ?? ATTESA;
    const say = n => { got += n; const p = Math.min(1, got / all); ui.load(p * .92, SAY.findLast(s => p >= s[0])[1]); };
    // i dati binari viaggiano come testo base64 (*.bin.json); le foto dei materiali come normali jpg
    const get = async u => { const bin = u.endsWith('.bin'), r = await fetch(bin ? u + '.json' : u); if (!r.ok) throw new Error(`${r.status} ${u}`); if (!bin || !r.body) { const b = await r.blob(); say(b.size); return new Response(bin ? unb64(await b.text()) : b); } const q = r.body.getReader(), C = []; for (;;) { const { done, value } = await q.read(); if (done) break; C.push(value); say(value.length); } return new Response(unb64(await new Blob(C).text())); };
    try {
      const J = await (await get(M0.dati + 'casa.json')).json(), M = unisci(M0, J), P = loadPack(M.dati + 'urti.bin', get); if (!D.vb) await Promise.all([D.load(R, 'assets/', get), F.load(R)]); await device.queue.onSubmittedWorkDone(); await R.load(M, () => { }, get); D.chiudi(); await Promise.all([D.mappa(M, get), F.mappa(M, get)]); ui.load(.97, 'Tutti in griglia…'); this.W = World.from(await P, M); this.snd.casa(M);
    } catch (e) { ui.fail('Il caricamento si è fermato', 'Un file della casa non è arrivato. Controlla la connessione e ricarica la pagina.'); console.error(e); return false; }
    this.pista(percorso); for (const g of this.gio) { const v = g.C?.view ?? 0; g.C = new Camera(this.W); g.C.view = v; } this.C = this.gio[0].C; this.cam = null; o.mappa = M0.id; this.save(); this.quality(); this.demo(); ui.load(1); this.ferma = false; return true;
  }
  // il percorso dentro la casa aperta: stessa casa, altra gara (giri.js)
  pista(id = '') { const g = giro(this.W.M, id); this.G = new Game(this.W, 1 + Math.floor(Math.random() * 1e6), g.giro); this.G.nome = g.nome; this.M = this.G.M; this.S = new Stage(this.G, this.D, this.F, this.R); this.R.senzaSegni = !!g.giro && id !== 'boss'; this.ui.mappa(this.G); }
  quality() { const q = this.q = LEVELS[this.o.quality] ?? LEVELS.auto, R = this.R; Object.assign(R.opt, { dof: q.dof, shafts: q.shafts, mirror: q.mirror, motion: this.o.motion }); this.F.dust = q.dust; this.scale = clamp(this.scale, q.smin, q.smax); this.fit(); }
  fit() { if (!this.R || !this.M) return; const w = innerWidth, h = innerHeight; let d = Math.min(devicePixelRatio || 1, 2); d = Math.min(d, Math.sqrt(this.q.px / (w * h))); this.R.opt.scale = this.scale; this.R.layout(Math.round(w * d), Math.round(h * d), this.nv, this.o.dir); }
  // quante viste servono adesso
  viste(n) { if (this.nv !== n || (n > 1 && this.dir !== this.o.dir)) { this.nv = n; this.dir = this.o.dir; this.fit(); } this.ui.viste(n, this.o.dir); this.taglia(); }
  taglia() { this.R.cutAll(); this.F.wipe = true; }
  // risoluzione che segue la scheda grafica: conta i fotogrammi arrivati tardi. Se vanno lisci prova a salire, se inciampa scende e per un po' non ci riprova.
  // I ritardi contano solo se la scheda e davvero piena: un singhiozzo del sistema non deve costare nitidezza.
  adapt(dt) {
    const q = this.q, cap = 1000 / (this.hz > 90 && !this.half ? this.hz : 60); this.at = (this.at ?? 0) + dt; this.fn = (this.fn ?? 0) + 1; this.fb = (this.fb ?? 0) + (dt * 1000 > cap * 1.5 ? 1 : 0); if (this.at < 1.2) return; const bad = this.fb / this.fn, now = performance.now(); this.at = this.fn = this.fb = 0; this.half = this.hz > 90 && this.o.quality !== 'low'; let s = this.scale;
    if (this.mode !== 'foto' && !((this.wait2 = (this.wait2 ?? 3) - 1) > 0)) { const g = this.gms / cap; if (bad > .30 && g > .85) s *= .86; else if (bad > .12 && g > .95) { if ((this.nb = (this.nb ?? 0) + 1) > 1) s *= .93; } else { this.nb = 0; if (g < .97 && (bad < .05 || g < .8)) { if ((this.ng = (this.ng ?? 0) + 1) > 1) s *= 1.08; } else this.ng = 0; } if (s < this.scale) { this.top = this.scale - .02; this.topN = Math.min(5, (this.topN ?? 0) + 1); this.topT = now + 15000 * 2 ** this.topN; } s = clamp(Math.round(s * 32) / 32, q.smin, now < (this.topT ?? 0) ? Math.max(q.smin, Math.min(q.smax, this.top)) : q.smax); }
    if (Math.abs(s - this.scale) > .015) { this.scale = s; this.wait2 = 2; this.ng = this.nb = 0; this.fit(); } const fps = (1000 / Math.max(this.fms, 1)).toFixed(0); if (this.prof.on) this.ui.put('prof', `${this.nv > 1 ? '2 viste da ' : ''}${this.R.w} × ${this.R.h} → ${this.R.W} × ${this.R.H}   ${fps} al secondo   triangoli ${(this.R.tri / 1e3).toFixed(0)} mila   ` + this.prof.text()); this.ui.put('stat', `${this.R.w} × ${this.R.h} punti portati a ${this.R.W} × ${this.R.H}, ${fps} fotogrammi al secondo`);
  }
  demo() { const G = this.G; G.setup(this.o.team, 50, 1, false, null, { umani: this.umani().slice(0, 1) }); G.gente = []; G.cars[0].auto = true; G.cars[0].skill = .9; G.ev.length = 0; this.wait = 7; this.C.shot = 0; this.C.st = 0; this.viste(1); }
  go(m) { if (m === 'guida') { let ok = true; try { const P = document.permissionsPolicy ?? document.featurePolicy; ok = P?.allowsFeature?.('gamepad') ?? true; } catch { } this.input.list(); this.ui.padNote(this.input.blocked || !ok || !navigator.getGamepads); } this.mode = m; if (m === 'gioco') document.activeElement?.blur?.(); this.ui.screen(m); this.input.lock = m === 'gioco'; this.ui.choices(this.o); }
  act(a, v) {
    this.snd.start(); this.snd.event({ t: 'ui' }, this.G, this.cam ?? VUOTA); const { o, G, C } = this; switch (a) {
      case 'giro': if (v !== (G.M.id2 ?? '')) { o.giro[G.M.id] = v; this.save(); this.pista(v); } this.box(); break;
      case 'campionato': this.camp = true; this.tappa = null; o.solo = o.due = false; this.assegna(); if (this.mode === 'fine') this.demo(); this.ui.capitoli(CAPITOLI.map((c, i) => ({ casa: c.casa, nome: MAPPE.find(m => m.id === c.casa).nome, boss: BOSS[c.boss].n, aperto: aperto(o, i), prima: i ? BOSS[CAPITOLI[i - 1].boss].n : '', fatte: fatte(o, c) })), this.cap ?? Math.max(0, CAPITOLI.findIndex((c, i) => aperto(o, i) && fatte(o, c) < 4))); this.go('camp'); break; case 'capitolo': this.capitolo(v); break; case 'tappa': this.apriTappa(+v); break; case 'accetta': this.posto(); break; case 'lascia': if (this.tappa) this.capitolo(); else this.box(); break; case 'esci': if (this.tappa) this.capitolo(); else this.act('menu'); break;
      case 'gara': case 'prova': case 'due': if (a === 'due' && this.input.touch.on && this.input.pads.size < 2) { this.ui.toast('Per giocare in due servono due controller'); break; } o.solo = a === 'prova'; o.due = a === 'due'; this.assegna(); this.dove(); break; case 'dove': this.dove(); break; case 'mappa': this.apri(v).then(ok => ok && this.box()); break; case 'scambia': this.scambio = !this.scambio; this.assegna(); break; case 'guida': case 'opzioni': this.back = this.mode; this.go(a); break; case 'indietro': this.go(this.back); break; case 'menu': if (this.camp) { this.camp = false; this.tappa = null; if (G.M.id2) this.pista(); } this.demo(); this.go('menu'); break;
      case 'squadra': { const [p, d] = v.split(':').map(Number), L = this.livree(), N = L.length, k = p ? 'team2' : 'team', z = o[p ? 'team' : 'team2'], gira = () => { o[k] = L[(Math.max(0, L.indexOf(o[k])) + d + N) % N]; }; gira(); if (o.due && o[k] === z) gira(); this.save(); this.box(); break; } case 'pick': { const [k, x] = v.split(':'); o[k] = k === 'quality' || k === 'dir' ? x : x === 'true' ? true : x === 'false' ? false : +x; this.save(); this.ui.choices(o); if (k === 'quality' || k === 'motion') this.quality(); if (k === 'dir' && this.nv > 1) this.viste(this.nv); this.input.rumble = o.rumble; if (k === 'rumble' && o.rumble) this.input.shock(.6, 200); break; } case 'tasti': this.ui.guide(v); break; case 'set': { const [k, x] = v.split(':'); o[k] = +x; this.mute = false; this.save(); this.snd.zitto(false); this.snd.volumi(o.volume, o.musica); break; }
      case 'via': case 'sposta': this.posto(); break; case 'parti': this.parti(); break; case 'onda': { const [p, k] = v.split(':'); this.P.onda(+p, k); break; } case 'box': this.box(); break; case 'banco': this.dietro = this.mode; this.B.apri().then(() => this.go('banco')); break; case 'fatto': if (this.dietro === 'box') this.box(); else if (this.dietro === 'posto' || this.dietro === 'fine') this.posto(); else if (this.dietro === 'boss') this.apriTappa(3); else this.go(this.dietro ?? 'menu'); break; case 'monta': this.B.monta(...v.split(':')); break; case 'auto': this.B.macchina(+v); break; case 'vernice': this.B.vernice(v); break; case 'chibanco': this.B.p = +v; this.B.mostra(); break; case 'altropiano': for (let p = 0; p < this.P.U.length; p++) this.P.piano(p); break; case 'rifai': G.restart(); this.begin(); break; case 'pausa': if (this.mode === 'gioco' && G.state !== 'end') { this.back = 'pausa'; this.go('pausa'); } break; case 'pausa2': this.scale = this.was ?? this.scale; this.nv = G.nh; this.fit(); this.ui.viste(this.nv, o.dir); this.R.cutAll(); this.go('pausa'); break; case 'riprendi': this.go('gioco'); break; case 'foto': { const g = this.S.view[0], o = g.pt([0, 0, 0], [0, 0, 0]), p = this.cam[0].pos; C.ph = { a: Math.atan2(p[1] - o[1], p[0] - o[0]), h: .10, r: .45, f: 42, ap: 5, x: 0 }; this.was = this.scale; this.scale = 1; this.nv = 1; this.fit(); this.ui.viste(1); this.R.cutAll(); this.go('foto'); break; } case 'pieno': try { const e = document.documentElement, q = document.fullscreenElement ? document.exitFullscreen() : (e.requestFullscreen ?? e.webkitRequestFullscreen).call(e); q?.catch?.(() => this.ui.toast('Qui lo schermo intero non è permesso')); } catch { this.ui.toast('Qui lo schermo intero non è permesso'); } break;
    }
  }
  // scelta della casa
  dove() { if (this.mode === 'box') this.demo(); this.ui.case(MAPPE, this.o); this.go('mappa'); }
  box() {
    const { G, o } = this, U = this.umani(); for (const k of ['team', 'team2']) if (!this.livree().includes(o[k])) o[k] %= DI_CASA; if (o.due && o.team2 === o.team) o.team2 = (o.team + 1) % DI_CASA; this.D.auto(U.map((_, i) => this.serve(i))); G.setup(o.team, 3, 1, true, o.due ? o.team2 : null, { umani: U }); G.gente = []; const [bx, by, a, bz, bs] = this.M.box; G.cars.forEach((c, i) => { const d = G.nh > 1 ? i ? .13 : -.13 : 0; c.place(bx + Math.cos(a) * d, by + Math.sin(a) * d, a, bz); for (let k = 0; k < 16; k++) c.pt([0, 0, .04], c.sph[k]); c.s = bs; }); if (this.mode !== 'box') this.C.orb = 0; this.S.hide = false; this.viste(1); this.ui.percorsi(giri(this.W.M), G.M.id2 ?? ''); this.go('box');
  }
  // un capitolo del campionato: la casa con le sue quattro tappe
  async capitolo(id) {
    const { o } = this, i = id ? CAPITOLI.findIndex(c => c.casa === id) : this.cap ?? 0, C = CAPITOLI[i]; if (!aperto(o, i)) { this.ui.toast('Prima batti ' + BOSS[CAPITOLI[i - 1].boss].n); return; } this.cap = i; this.camp = true; this.tappa = null;
    if (this.M.id !== C.casa) { if (!await this.apri(C.casa, '')) return; } else { if (this.G.M.id2) this.pista(); this.demo(); } const T = tappe(C, this.W.M); this.ui.capitolo(this.M.nome, T.map((t, k) => ({ ...t, fatta: fatta(o, t.id), aperta: !k || fatta(o, T[k - 1].id) })), premio); this.go('capitolo');
  }
  apriTappa(k) { const t = this.tappa = tappe(CAPITOLI[this.cap], this.W.M)[k]; this.pista(t.giro); if (t.boss) { const B = BOSS[t.boss]; this.D.auto([B.macchina, this.serve(0)]); this.gente(t.boss); this.snd.brano(B.musica ?? 'boss'); this.ui.boss(B, MACCHINE[B.macchina]); this.scena(B); this.go('boss'); } else this.posto(); }
  // il boss si presenta: la sua macchinina ferma davanti a lui, un po' di lato se c'e posto, che si vedano le scarpe
  scena(B) { const { G, o } = this; G.setup(o.team, 3, 1, false, null, { umani: this.umani(), boss: B }); G.gente = G.gente.filter(g => g.c.boss); const c = G.cars[1], W = this.W, [bx, by, bz, bg] = B.posto, a = bg * Math.PI / 180, qui = k => [bx - Math.sin(a) * .56 - Math.cos(a) * k, by + Math.cos(a) * .56 - Math.sin(a) * k], [x, y] = qui([.25, -.25, 0].find(k => { const q = qui(k); return W.sdf(...q, bz + .09) > .10 && Math.abs(W.ground(...q, bz + .2, {}).z - bz) < .03; }) ?? 0); c.place(x, y, a + .9, bz); G.props = G.props.filter(p => Math.hypot(p.p[0] - x, p.p[1] - y) > 1.3); for (let k = 0; k < 16; k++) c.pt([0, 0, .04], c.sph[k]); this.S.hide = false; this.C.orb = 0; this.viste(1); }
  // dove ci si mette col telecomando
  posto() { const { o, tappa: t } = this; if (this.mode === 'fine') this.demo(); this.viste(1); this.U = this.umani(); const B = t?.boss && BOSS[t.boss], fisso = t?.tipo === 'sfida'; if (fisso) this.U[0].posto = [...t.posto]; this.gente('io', t?.boss); this.go('posto'); this.P.apri(this.G, this.U, B ? [{ nome: B.n, posto: B.posto, a: (B.posto[3] + 90) * Math.PI / 180, col: '#d8574a' }] : [], fisso); }
  async parti() { const { o, G, U } = this; if (this.parte) return; this.parte = true; const piano = setTimeout(() => this.ui.toast('Un attimo: si mettono le scarpe…'), 600); try { await Promise.all([this.D.auto([...U.map((_, i) => this.serve(i)), this.tappa?.boss && BOSS[this.tappa.boss].macchina]), this.gente('io', this.tappa?.boss)]); } finally { this.parte = false; clearTimeout(piano); } if (this.mode !== 'posto') return; const t = this.tappa; if (t?.tipo !== 'sfida') o.posti[this.M.id] = U.map((u, i) => u.posto.map(v => +v.toFixed(2))).concat(U.length < 2 ? [(o.posti[this.M.id] ?? [])[1] ?? this.M.posti[1]] : []); U.forEach((u, i) => { o.kit[i] = { ...o.kit[i], pezzi: { ...o.kit[i]?.pezzi, radio: u.pezzi.radio } }; }); this.save(); G.setup(o.team, t ? t.giri : o.solo ? 999 : o.laps, o.level, t ? t.tipo === 'sfida' : o.solo, o.due ? o.team2 : null, { umani: U, boss: t?.boss ? BOSS[t.boss] : null }); this.begin(); }
  // fine di una tappa: superata o no, e il premio
  verdetto() { const { G, o, tappa: t } = this; if (!t) { this.ui.esito(null); return; } const ok = superata(t, G, o.level), c = G.cars[0], B = t.boss && BOSS[t.boss], nuovo = ok && vinci(o, t), m = Math.min(...c.laps); if (ok) this.save(); const i = this.cap + 1, apre = nuovo && B && CAPITOLI[i] ? `Si apre una casa nuova: ${MAPPE.find(q => q.id === CAPITOLI[i].casa).nome}.` : '';
    this.ui.esito({ ok, nuovo, premio: ok ? premio(t.premio) : null, detto: B ? B.dice[ok ? 'perde' : 'vince'] : '', titolo: ok ? B ? 'Battuto!' : t.tipo === 'sfida' ? time(m) : ['Primo!', 'Secondo', 'Terzo'][c.pos - 1] : B ? 'Vince ' + B.n : t.tipo === 'sfida' ? 'Non basta' : ['', '', '', 'Quarto', 'Quinto', 'Ultimo'][c.pos - 1], nota: ok ? apre.trim() : t.tipo === 'sfida' ? `Il tuo giro migliore è ${time(m)}, serviva ${time(t.tempo[o.level])}.` : B ? B.battere : 'Servono i primi tre posti.' }); }
  // il boss dice la sua
  parla(k, forza = false) { const B = this.G.boss; if (!B || (!forza && this.G.time - (this.detto ?? -9) < 5.5)) return; this.detto = this.G.time; const L = B.dice[k]; let i = Math.floor(Math.random() * L.length); if (L.length > 1 && L[i] === this.frase) i = (i + 1) % L.length; this.frase = L[i]; this.ui.H[0].dice(B.n, L[i]); }
  begin() { const { G, ui } = this; this.S.hide = true; G.start(); G.ev.length = 0; for (const g of this.gio) { Object.assign(g.C, { cut: true, orb: 0, shake: 0, back: false, side: 0 }); g.split = []; g.delta = null; g.over = 0; } this.isRecord = false; this.robot = false; this.detto = -9; this.davanti = null; for (const h of ui.H) h.azzera(); this.viste(G.nh); this.go('gioco'); if (this.input.touch.on && innerHeight > innerWidth) ui.toast('Gira il telefono: si vede molto meglio'); }
  // giri: tempi intermedi ogni metro, confronto col migliore
  splits(p) { const { G } = this, g = this.gio[p], c = G.cars[p], T = G.T, u = Math.floor((((c.s - this.M.via) % T.L) + T.L) % T.L), t = G.time - c.last; if (g.split[u] === undefined && !(u > T.L * .7 && t < 3)) { g.split[u] = +t.toFixed(3); const b = this.best?.sp?.[u]; g.delta = b != null ? t - b : null; } }
  events() {
    const { G, S, ui, snd } = this, play = this.mode === 'gioco'; for (const e of G.ev) {
      if (play || this.mode === 'fine') snd.event(e, G, this.cam ?? VUOTA); const p = e.c?.human ? e.c.id : -1, g = this.gio[p], H = play && g ? ui.H[p] : null, shock = (v, ms) => { if (g) this.input.shock(v, ms, p); }; switch (e.t) {
        case 'beep': if (play) for (let i = 0; i < G.nh; i++) ui.H[i].msg(String(e.n), .9, true); break; case 'go': if (play) { for (let i = 0; i < G.nh; i++) ui.H[i].msg('Via!', .8, true); this.parla('via', true); } break;
        case 'hit': if (g && e.v > .7) { g.C.hit(Math.min(1, e.v * .22)); shock(e.v * .26, 120); } if (e.v > 1.6) S.bits(e.p, 4, [.5, .48, .44], .7); break; case 'land': if (g) { g.C.hit(Math.min(1, e.v * 1.4)); shock(clamp(e.v * 2.4, .2, 1), 170); } break; case 'bump': for (const c of [e.c, e.d]) if (c.human) { this.gio[c.id].C.hit(Math.min(.7, e.v * .25)); this.input.shock(e.v * .35, 110, c.id); } break;
        case 'buio': if (play) for (let i = 0; i < G.nh; i++) ui.H[i].msg('Si spengono le candele', 2.4); break; case 'tela': S.bits(e.p, 10, [.6, .6, .58], .5); shock(.35, 160); break; case 'pick': S.bits([e.p[0], e.p[1], e.p[2] + .05], 7, [.95, .62, .05], .8); break; case 'use': if (play && e.k === 'radio') for (let i = 0; i < G.nh; i++) if (G.cars[i] !== e.c && G.cars[i].jam > 0) ui.H[i].msg('Interferenza!', 1.2); break;
        case 'lap': if (g) { const t = e.time, b = this.best?.t ?? Infinity; if (t < b && play && !this.robot) { this.best = { t: +t.toFixed(3), sp: g.split }; this.isRecord = true; this.save(); if (G.solo && b < Infinity) ui.toast('Giro migliore: ' + time(t)); } g.split = []; if (play && this.tappa?.tipo === 'sfida' && t <= this.tappa.tempo[this.o.level]) { G.chiudi(e.c); break; } if (H && e.n < G.laps) H.msg(e.n === G.laps - 1 ? 'Ultimo giro' : time(t), 1.6); } break; case 'finish': if (g) { const t = this.tappa, ok = t ? superata(t, G, this.o.level) : true; g.over = 2.4; if (ok) S.confetti(e.c.p); H?.msg(t?.tipo === 'sfida' ? ok ? 'Superata!' : 'Non basta' : t?.boss ? ok ? 'Battuto!' : 'Secondo' : POSTI[e.pos - 1], 2.2, true); } break;
      }
    } G.ev.length = 0;
  }
  // comandi di chi guida
  guida(p, dt) {
    const { G, input, o } = this, me = G.cars[p], C = this.gio[p].C, i = input.read(Math.max(dt, .001), p); if (!me.done) { const rev = i.brk > .1 && me.fwd < .25 && i.thr < .1; me.inp.thr = G.state === 'race' ? (rev ? -i.brk : i.thr) : 0; me.inp.brk = rev ? 0 : i.brk; me.inp.hb = i.hb ? 1 : 0; me.inp.str = me.auto ? me.inp.str : assist(me, this.W, G.T, i.str, o.help && !i.hb && !me.dr ? PACE[G.level].help : 0); }
    if (i.use) G.use(me); if (i.cam) C.view = (C.view + 1) % 3; if (i.reset && G.state === 'race') { G.respawn(me, 'mano'); C.cut = true; } C.back = i.back; C.side = i.look; if (i.pause) this.act('pausa');
  }
  menu(rd) {
    const { input, ui } = this, i = input.pressed('Escape', 'KeyP'), n = input.menu(rd), m = this.mode, bk = () => { if (m === 'foto') this.act('pausa2'); else if (m === 'pausa') this.act('riprendi'); else if (m === 'box') this.act('dove'); else if (m === 'posto') this.act('lascia'); else if (m === 'banco') this.act('fatto'); else if (m === 'fine') this.act('esci'); else if (m === 'mappa' || m === 'camp') this.act('menu'); else if (m === 'capitolo') this.act('campionato'); else if (m === 'boss') this.act('capitolo'); else if (m === 'guida' || m === 'opzioni') this.act('indietro'); };
    if (n.start && m === 'pausa') this.act('riprendi'); else if (n.start && m === 'box') this.act('via'); else if (m === 'posto' && (n.start || (n.ok && this.input.dev !== 'k'))) this.act('parti'); else if (n.back || i) bk(); else if (m === 'posto') this.P.frame(rd, this.U.map((_, p) => input.muovi(p))); else if (n.ok) { const e = document.activeElement; if (e && e !== document.body) e.click(); else ui.nav('down'); } else if (m === 'box' && (n.lato[0] || n.lato[1])) for (const p of [0, 1]) { if (n.lato[p]) this.act('squadra', p + ':' + n.lato[p]); } else for (const d of ['up', 'down', 'left', 'right']) if (n[d]) ui.nav(d);
  }
  // la ripresa del giocatore p in questo momento
  ripresa(p, dt, rd) {
    const { G, S, mode: m } = this, C = this.gio[p].C, g = S.view[p], me = G.cars[p]; if (m === 'foto') return C.photo(g, this.input, rd); if (dt === 0 && this.cam?.[p]) return { ...this.cam[p], shutter: 0 }; if (m === 'box') return C.garage(g, dt, G.nh > 1 ? S.view[1] : null); if (m === 'fine') return C.finish(g, dt); if (m === 'boss') return C.padrone(S.view[1], dt, this.G.boss.posto, this.D.persone.get(this.G.boss.id)?.m.alto); if (m !== 'gioco') return C.tour(dt); const c = me.done && this.gio[p].over < 1.2 ? C.finish(g, dt) : C.chase(g, dt); if (this.nv > 1) c.fov = largo(c.fov, this.R.views[p].W / this.R.views[p].H); return c;
  }
  tick(dt) { // un fotogramma di gioco: ritorna le riprese, una per vista
    const { G, S, ui } = this, play = this.mode === 'gioco', still = this.mode === 'pausa' || this.mode === 'foto' || (this.back === 'pausa' && (this.mode === 'opzioni' || this.mode === 'guida')); if (still) dt = 0; const rd = dt || 1 / 60; this.input.poll();
    if (play) for (let p = 0; p < G.nh && this.mode === 'gioco'; p++) this.guida(p, dt); else this.menu(rd);
    if ((this.mode === 'menu' || this.mode === 'capitolo') && G.state === 'menu' && (this.wait -= dt) < 0) G.start(); G.update(dt); if (this.mode === 'box' || this.mode === 'boss') for (const c of G.cars) c.v = [0, 0, 0]; this.events(); S.update(dt); this.F.tick(dt);
    const cams = []; for (let v = 0; v < this.nv; v++) { const c = this.ripresa(v, dt, rd); if (c.cutNow) this.R.views[v].cut = true; const giro = this.mode === 'menu' || this.mode === 'load' || (!play && this.back === 'menu' && this.mode !== 'box' && this.mode !== 'fine'); c.fuoco = c.at ?? (giro ? c.pos : S.view[v].p); cams.push(c); } this.cam = cams;
    if (play) { const s = { record: this.best?.t, meta: this.tappa?.tipo === 'sfida' ? this.tappa.tempo[this.o.level] : null }; if (G.boss && G.state === 'race' && G.time > 2) { const d = G.cars[0].prog - G.cars[1].prog, v = d > .5 ? 1 : d < -.5 ? -1 : 0; if (v && v !== this.davanti) { if (this.davanti) this.parla(v > 0 ? 'passato' : 'passa'); this.davanti = v; } } for (let p = 0; p < G.nh; p++) { const c = G.cars[p], g = this.gio[p]; if (G.state === 'race' && !c.done) this.splits(p); ui.H[p].update(G, dt, { ...s, delta: g.delta, zone: c.via?.nome ?? this.M.zone.findLast(q => c.s >= q[1])?.[0] ?? '' }); if (c.done) g.over -= dt; } if (G.state === 'end' && G.time - G.over > 4) { this.viste(1); ui.results(G, { record: this.best?.t, isRecord: this.isRecord, tappa: !!this.tappa }); this.verdetto(); this.go('fine'); } } if (this.mode === 'fine' && (this.rt = (this.rt ?? 0) + dt) > .5) { this.rt = 0; ui.results(G, { record: this.best?.t, isRecord: this.isRecord, tappa: !!this.tappa }); }
    this.snd.update(G, cams, rd, play || still || this.mode === 'fine', this.mode, still); for (let p = 0; p < G.nh; p++) this.feel(rd, play && dt > 0 ? G.cars[p] : null, p); return cams;
  }
  // disegna tutte le viste
  draw(cams, dt, target) { const { R, D, S, G, M } = this, t = R.time; R.luceB = G.luceB * (M.tremola ? 1 + M.tremola * (.42 * Math.sin(t * 9.1) + .33 * Math.sin(t * 14.7 + 1.3) + .25 * Math.sin(t * 5.3 + .7)) : 1); cams.forEach((c, v) => { R.use(v); R.look.fade = c.fade ?? 1; D.focus = R.focusPt = c.fuoco; S.scena(v); R.frame(c, dt, target); }); R.use(0); }
  // cio che le mani sentono: fughe del pavimento, slittamento, scarica, colpi
  feel(dt, c, p) { let lo = 0, hi = 0; if (c && !c.done) { let sl = 0, k = 0; for (const w of c.wheels) if (w.on) { sl = Math.max(sl, w.slip, w.side); k = w.k; } const v = Math.min(1, c.speed / 5); if (c.on) { hi = v * SUOLI[k].vib; lo = clamp((sl - 1) * .10, 0, .28); hi = Math.max(hi, lo * .9); } if (c.boost > 0) { lo = Math.max(lo, .22); hi = Math.max(hi, .55); } if (c.jam > 0) hi = Math.max(hi, .5 * (Math.sin(this.G.t * 60) > 0)); } this.input.shake(dt, lo, hi, p); }
  loop() {
    let last = performance.now(), prev = last, busy = 0, n = 0; const D = []; const f = now => {
      if (this.dead) return; requestAnimationFrame(f); const gap = now - prev; prev = now; if (D.length < 90 && gap > 2 && gap < 60) { D.push(gap); if (D.length === 90) { D.sort((a, b) => a - b); this.hz = 1000 / D[30]; } } n++; if (this.ferma) { last = now; return; } if ((this.half && n & 1) || busy > 1) return; const ms = Math.min(250, now - last); last = now; this.fms = (this.fms ?? 16) * .94 + ms * .06;
      const c0 = performance.now(), dt = clamp(ms / 1000, .001, .05), cams = this.tick(dt); this.adapt(ms / 1000); if (this.mode === 'banco' || this.mode === 'posto') { if ((this.fermo = (this.fermo ?? 0) + 1) > 3) return; } else this.fermo = 0; const t0 = performance.now(); busy++; this.prof.begin(); this.draw(cams, dt); this.prof.end(performance.now() - c0); device.queue.onSubmittedWorkDone().then(() => { busy--; if (!busy) this.gms = this.gms * .92 + (performance.now() - t0) * .08; }, () => { busy--; });
    }; requestAnimationFrame(f);
  }
}
const app = window.app = new App(); if (!Q.has('prova')) app.boot().then(ok => ok && app.loop());
