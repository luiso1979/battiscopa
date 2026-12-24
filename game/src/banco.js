// Il banco da lavoro: una foto dall'alto con i pezzi appoggiati. Si tocca un pezzo e si monta; il foglio a destra dice che cosa cambia.
import { PEZZI, MACCHINE, DI_SERIE, FREQUENZE, scheda } from './assetti.js';
import { TEAMS, DI_CASA } from './carpose.js';
const $ = s => document.querySelector(s), K = Object.keys(PEZZI), hex = c => '#' + c.map(v => Math.round(255 * Math.min(1, v * 1.35) ** (1 / 2.2)).toString(16).padStart(2, '0')).join('');
const CORTO = { motore: { serie: 'Di serie', spinto: 'Spinto', schermato: 'Schermato' }, telaio: { serie: 'Di serie', zavorra: 'Zavorrato', forato: 'Alleggerito' }, gomme: { serie: 'Miste', lisce: 'Lisce', tasselli: 'Tassellate', chiodi: 'Chiodate' }, antenna: { serie: 'Di serie', lunga: 'A frusta', corta: 'Corta' }, radio: { media: '868 MHz', bassa: '27 MHz', alta: '2,4 GHz' } };
// righe del foglio: nome, valore della scheda, valori che corrispondono a barra vuota e piena
const RIGHE = [['Velocità', q => q.vel, .80, 1.62], ['Stabilità', q => q.stab, .30, 1.90], ['Raggio', q => q.raggio, .55, 1.50]], PRESA = [['Liscio', 'liscio', .72, 1.14], ['Tappeti', 'morbido', .72, 1.14], ['Terra', 'sciolto', .72, 1.44], ['Ghiaccio', 'gelo', .72, 2.4]];
// un cerchio fatto a pennarello attorno al pezzo montato
const CERCHIO = '<svg class="segno" viewBox="0 0 100 100" preserveAspectRatio="none"><path d="M58 5C28 1 4 20 4 50c0 32 24 46 48 45 28-1 45-20 44-47C95 22 74 4 44 7"/></svg>';
export class Banco {
  constructor(app) { this.app = app; this.p = 0; const B = $('#banco'); B.addEventListener('pointerover', e => this.spiega(e.target.closest('.pezzo'))); B.addEventListener('focusin', e => this.spiega(e.target.closest('.pezzo'))); }
  async apri() { this.P ??= await (await fetch('assets/banco/posti.json')).json(); if (!this.app.o.due) this.p = 0; if (!this.fatto) this.costruisci(); this.mostra(); }
  posto(e, n) { const [x, y, w, h] = this.P[n]; Object.assign(e.style, { left: x + '%', top: y + '%', width: w + '%', height: h + '%' }); }
  costruisci() {
    this.fatto = true; const B = $('#pezzi'); for (const k of K) for (const v in PEZZI[k]) { const n = (k === 'radio' ? 'radio_' : k + '_') + v; if (!this.P[n]) continue; const b = document.createElement('button'); b.className = 'pezzo p-' + k; b.dataset.do = 'monta'; b.dataset.v = k + ':' + v; b.setAttribute('aria-label', PEZZI[k][v].n + ': ' + PEZZI[k][v].d); b.innerHTML = `<img src="assets/banco/${n}.webp" alt="" draggable="false">${CERCHIO}<span></span>`; b.lastChild.textContent = CORTO[k][v]; this.posto(b, n); B.append(b); }
    $('#vernici').replaceChildren(...TEAMS.map((t, i) => { const b = document.createElement('button'); b.dataset.do = 'vernice'; b.dataset.v = i; b.style.setProperty('--c', hex(t.acc)); b.setAttribute('aria-label', 'Livrea ' + t.n); b.title = t.n; return b; }));
  }
  get kit() { return this.app.kit(this.p); }
  set kit(k) { this.app.o.kit[this.p] = k; this.app.save(); this.mostra(); }
  monta(k, v) { if (!this.app.ha(k, v)) { this.app.ui.toast('Questo pezzo va ancora vinto'); return; } const q = this.kit; if (k === 'radio' && MACCHINE[q.macchina].freq) { this.app.ui.toast(`${MACCHINE[q.macchina].n} ha la sua radio, a ${FREQUENZE[MACCHINE[q.macchina].freq].n}`); return; } this.kit = { ...q, pezzi: { ...q.pezzi, [k]: v } }; }
  macchina(d) { const L = this.app.garage(), q = this.kit, i = L.indexOf(q.macchina); this.kit = { ...q, macchina: L[(i + d + L.length) % L.length] }; }
  vernice(i) { const o = this.app.o, k = this.p ? 'team2' : 'team'; o[k] = +i; if (o.due && o.team === o.team2) o[this.p ? 'team' : 'team2'] = (+i + 1) % DI_CASA; this.app.save(); this.mostra(); }
  spiega(b) { const e = $('#f-pezzo'); if (!b) return; const [k, v] = b.dataset.v.split(':'), p = PEZZI[k][v]; e.innerHTML = '<b></b><span></span>'; e.children[0].textContent = p.n; e.children[1].textContent = this.app.ha(k, v) ? p.d : 'Ancora da vincere: ' + (this.app.premioDi?.(k, v) ?? 'nel campionato'); }
  mostra() {
    const { app } = this, { macchina, pezzi } = this.kit, M = MACCHINE[macchina], q = scheda(macchina, pezzi), team = app.o[this.p ? 'team2' : 'team'], n = macchina === 'buggy' ? 'buggy_' + team : macchina, A = $('#b-auto');
    if (A.dataset.n !== n) { A.dataset.n = n; A.src = `assets/banco/${n}.webp`; this.posto(A, n); } document.querySelectorAll('#pezzi .pezzo').forEach(b => { const [k, v] = b.dataset.v.split(':'), su = k === 'radio' && M.freq ? false : pezzi[k] === v; b.classList.toggle('montato', su); b.classList.toggle('manca', !app.ha(k, v)); b.setAttribute('aria-pressed', su); });
    $('#vernici').hidden = macchina !== 'buggy'; const mie = app.livree(); [...$('#vernici').children].forEach((b, i) => { b.hidden = !mie.includes(i); b.setAttribute('aria-pressed', i === team); }); const uno = app.garage().length < 2; document.querySelectorAll('#s-banco [data-do=auto]').forEach(b => { b.hidden = uno; });
    document.querySelectorAll('#chibanco button').forEach((b, i) => { b.setAttribute('aria-pressed', i === this.p); }); $('#chibanco').hidden = !app.o.due;
    $('#f-nome').textContent = M.n; $('#f-di').textContent = M.di ? 'di ' + M.di.replace(/^il /, '').replace(/^/, M.di.startsWith('il ') ? '' : '') : TEAMS[team].n; const pd = $('#f-pd'); pd.replaceChildren(...(M.pregio ? [['+', M.pregio], ['−', M.difetto]] : []).map(([s, t]) => { const li = document.createElement('li'); li.dataset.s = s; li.textContent = t; return li; }));
    const riga = ([nome, v, a, b], c = '') => { const u = Math.min(1, Math.max(.04, (v - a) / (b - a))), z = Math.min(1, Math.max(.04, (1 - a) / (b - a))); return `<li class="${c}"><span>${nome}</span><i style="--u:${(u * 100).toFixed(1)}%;--z:${(z * 100).toFixed(1)}%" class="${v > 1.004 ? 'su' : v < .996 ? 'giu' : ''}"></i></li>`; };
    $('#f-righe').innerHTML = RIGHE.map(([n, f, a, b]) => riga([n, f(q), a, b])).join('') + '<li class="tit">Presa</li>' + PRESA.map(([n, k, a, b]) => riga([n, q.presa[k], a, b], 'pic')).join(''); const F = q.F; $('#f-freq').innerHTML = '<b></b><span></span>'; $('#f-freq').children[0].textContent = F.n; $('#f-freq').children[1].textContent = q.freq === 'bassa' ? 'passa i muri, picco basso' : q.freq === 'media' ? 'un po’ di tutto' : q.freq === 'alta' ? 'picco pieno, teme i muri' : 'picco pieno, i muri la spengono';
  }
}
