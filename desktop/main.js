// Battiscopa come programma per Windows, Mac e Linux: una finestra di Chromium a schermo intero che legge game/. Il gioco e lo stesso del sito, qui c'e solo la cornice.
// da riga di comando: --finestra parte in finestra; --prova=cartella apre il gioco senza bisogno di una scheda grafica, dice se il pacchetto e sano, lascia li una foto e si chiude
const { app, BrowserWindow, Menu, clipboard, ipcMain, net, powerSaveBlocker, protocol, shell } = require('electron');
const fs = require('node:fs'), path = require('node:path'), { pathToFileURL } = require('node:url');
const GIOCO = app.isPackaged ? path.join(process.resourcesPath, 'game') : path.join(__dirname, '..', 'game'), CASA = 'app://battiscopa/', PROVA = app.commandLine.hasSwitch('prova'), LINUX = process.platform === 'linux', MAC = process.platform === 'darwin';
// i tipi li diciamo noi: su Windows il registro a volte chiama testo semplice i .js, e i moduli non partono
const TIPI = { html: 'text/html; charset=utf-8', js: 'text/javascript; charset=utf-8', css: 'text/css; charset=utf-8', json: 'application/json', jpg: 'image/jpeg', png: 'image/png', webp: 'image/webp', svg: 'image/svg+xml', mp3: 'audio/mpeg', ogg: 'audio/ogg', m4a: 'audio/mp4', wav: 'audio/wav', woff2: 'font/woff2' };

// chi ha fatto le schede grafiche di questo computer (solo Linux)
function schede() { try { const D = '/sys/class/drm/'; return fs.readdirSync(D).filter(d => /^card\d+$/.test(d)).map(d => fs.readFileSync(D + d + '/device/vendor', 'utf8').trim()); } catch { return []; } }
// gli interruttori di Chromium valgono solo se accesi subito, prima di qualsiasi attesa
const acceso = (k, v) => { if (!app.commandLine.hasSwitch(k)) app.commandLine.appendSwitch(k, v); };
acceso('autoplay-policy', 'no-user-gesture-required'); // la musica parte senza aspettare un clic
acceso('force_high_performance_gpu'); // sui portatili con due schede, quella buona
acceso('host-resolver-rules', 'MAP * ~NOTFOUND , EXCLUDE github.com , EXCLUDE *.githubusercontent.com'); // si parla solo con GitHub, per gli aggiornamenti: di suo Chromium al primo avvio scarica un dizionario da Google
// su Linux WebGPU e acceso di suo per Intel e, sotto Wayland, per NVIDIA. Alle AMD vanno tolti i blocchi, e passano solo da X11
if (LINUX) { acceso('enable-unsafe-webgpu'); if (schede().includes('0x1002')) { acceso('ignore-gpu-blocklist'); acceso('ozone-platform', 'x11'); } }
if (PROVA && !MAC) { acceso('ignore-gpu-blocklist'); acceso('enable-unsafe-webgpu'); acceso('enable-unsafe-swiftshader'); acceso('use-webgpu-adapter', 'swiftshader'); acceso('disable-gpu-watchdog'); } // disegna il processore: piano, ma dappertutto
if (PROVA) app.setPath('userData', fs.mkdtempSync(path.join(app.getPath('temp'), 'battiscopa-prova-'))); // ogni prova e un primo avvio, e non tocca i progressi di chi gioca
protocol.registerSchemesAsPrivileged([{ scheme: 'app', privileges: { standard: true, secure: true, supportFetchAPI: true, stream: true, codeCache: true } }]);

let win = null;
// a schermo intero o in finestra: vale anche per la volta dopo
const memoria = () => path.join(app.getPath('userData'), 'finestra.json'), intero = () => { if (PROVA || app.commandLine.hasSwitch('finestra')) return false; try { return JSON.parse(fs.readFileSync(memoria(), 'utf8')).pieno !== false; } catch { return true; } };
const pieno = () => { if (!win) return; const v = !win.isFullScreen(); win.setFullScreen(v); try { fs.writeFileSync(memoria(), JSON.stringify({ pieno: v })); } catch { } };
// oltre i 1920x1080 si ingrandisce tutto in proporzione: su un televisore 4K le scritte si leggono dal divano. La nitidezza non cambia
const misura = () => { if (!win) return; const [w, h] = win.getContentSize(); win.webContents.setZoomFactor(Math.max(1, Math.min(w / 1920, h / 1080))); };

// serve i file di game/, e niente fuori da li
async function servi(q) {
  const f = path.normalize(path.join(GIOCO, decodeURIComponent(new URL(q.url).pathname))), p = f.endsWith(path.sep) ? f + 'index.html' : f;
  if (!p.startsWith(GIOCO + path.sep)) return new Response(null, { status: 403 });
  try { const r = await net.fetch(pathToFileURL(p).href), h = new Headers(r.headers), t = TIPI[path.extname(p).slice(1).toLowerCase()]; if (t) h.set('content-type', t); return new Response(r.body, { status: r.status, headers: h }); } catch { return new Response(null, { status: 404 }); }
}

function apri() {
  const tutto = intero(); // su Mac una finestra ancora nascosta non puo andare a schermo intero: ci va appena si vede
  win = new BrowserWindow({ width: PROVA ? 960 : 1280, height: PROVA ? 540 : 720, minWidth: 640, minHeight: 360, useContentSize: true, ...(tutto && !MAC ? { fullscreen: true } : {}), show: PROVA, title: 'Battiscopa', backgroundColor: '#14110d', ...(LINUX ? { icon: path.join(__dirname, 'icona.png') } : {}), webPreferences: { preload: path.join(__dirname, 'preload.js'), spellcheck: false, additionalArguments: ['--versione=' + app.getVersion()] } });
  const w = win.webContents; win.once('ready-to-show', () => { win.show(); win.focus(); if (tutto && MAC) win.setFullScreen(true); }); for (const e of ['resize', 'enter-full-screen', 'leave-full-screen']) win.on(e, misura); w.on('did-finish-load', () => { misura(); if (novita) w.send('novita', novita); }); win.on('closed', () => { win = null; });
  w.setWindowOpenHandler(({ url }) => { if (url.startsWith('https://')) shell.openExternal(url); return { action: 'deny' }; }); w.on('will-navigate', (e, u) => { if (!u.startsWith(CASA)) e.preventDefault(); });
  w.on('before-input-event', (e, i) => { if (i.type === 'keyDown' && (i.key === 'F11' || i.alt && i.key === 'Enter')) { e.preventDefault(); if (!i.isAutoRepeat) pieno(); } });
  win.loadURL(CASA).catch(e => console.error(e)); if (PROVA) prova(w);
}

// cerca una versione nuova fra le Release di GitHub, la scarica in silenzio e la installa all'uscita, o subito se lo chiede chi gioca.
// Su Mac si aggiornano da soli soltanto i programmi firmati da Apple: li il gioco avvisa e apre la pagina da cui scaricarla
const PAGINA = 'https://github.com/luiso1979/battiscopa/releases/latest'; let novita = null;
function aggiorna() {
  if (PROVA || !app.isPackaged || app.getVersion() === '0.0.0') return; // 0.0.0: pacchetto di prova, che nessuna versione pubblicata deve sostituire
  const avvisa = MAC || process.platform === 'win32' && !fs.existsSync(path.join(path.dirname(process.execPath), 'Uninstall Battiscopa.exe')); // idem per la copia dello .zip su Windows, che non e installata da nessuna parte
  const { autoUpdater: A } = require('electron-updater'), dice = i => { novita = { versione: i.version, pronta: !avvisa }; win?.webContents.send('novita', novita); }, cerca = () => A.checkForUpdates().catch(() => { }); // senza rete se ne riparla la prossima volta
  const diario = path.join(app.getPath('userData'), 'aggiornamenti.txt'), nota = m => { try { fs.appendFileSync(diario, new Date().toISOString() + ' ' + (m?.stack ?? m) + '\n'); } catch { } }; fs.rmSync(diario, { force: true }); // com'e andato l'ultimo controllo
  A.autoDownload = !avvisa; if (fs.existsSync(path.join(process.resourcesPath, 'package-type'))) A.autoInstallOnAppQuit = false; /* il .deb chiede la password: solo quando si preme il bottone, non uscendo dal gioco */ A.logger = { info: nota, warn: nota, error: nota }; A.on(avvisa ? 'update-available' : 'update-downloaded', dice); A.on('error', () => { }); ipcMain.on('aggiorna', () => { if (avvisa) shell.openExternal(PAGINA); else if (novita) A.quitAndInstall(true, true); }); setTimeout(cerca, 8000); setInterval(cerca, 6 * 3600e3);
}

// il pacchetto e sano se il gioco arriva al menu e disegna. Dove non c'e proprio modo di disegnare basta che la pagina sia arrivata intera e che WebGPU ci sia
async function prova(w) {
  const t0 = Date.now(), dove = app.commandLine.getSwitchValue('prova') || '.', errori = [], entro = (p, s) => Promise.race([p, new Promise((_, no) => setTimeout(() => no(new Error('non risponde')), s * 1000))]);
  const fine = r => { const t = JSON.stringify({ ...r, secondi: Math.round((Date.now() - t0) / 1000), sistema: process.platform + ' ' + process.arch, chromium: process.versions.chrome, errori }, null, 1); fs.mkdirSync(dove, { recursive: true }); fs.writeFileSync(path.join(dove, 'prova.json'), t); console.log(t); try { fs.rmSync(app.getPath('userData'), { recursive: true, force: true }); } catch { } app.exit(r.bene ? 0 : 1); };
  w.on('console-message', e => { if (e.level === 'error') errori.push(e.message.slice(0, 300)); }); w.on('render-process-gone', (_, d) => fine({ bene: false, caduta: d.reason }));
  const chiedi = () => entro(w.executeJavaScript(`({ modo: document.body.dataset.s, fotogrammi: window.app?.R?.n ?? 0, sicura: isSecureContext, webgpu: !!navigator.gpu, programma: !!window.programma, perche: document.body.dataset.s === 'fail' ? document.querySelector('#s-fail h2').textContent : undefined })`), 40).catch(e => ({ errore: e.message }));
  let r = {}, visto = 0; while (Date.now() - t0 < 200e3) { await new Promise(k => setTimeout(k, 1000)); r = await chiedi(); if (r.modo === 'menu' && !visto++) await entro(w.executeJavaScript(`app.o.quality = 'low'; app.quality()`), 40).catch(() => { }); if (r.modo === 'fail' || r.modo === 'menu' && (r.fotogrammi > 40 || visto > 45)) break; }
  try { const f = await entro(w.capturePage(), 60); fs.mkdirSync(dove, { recursive: true }); fs.writeFileSync(path.join(dove, 'prova.png'), f.toPNG()); } catch (e) { errori.push('foto: ' + e.message); }
  fine({ bene: !!(r.programma && r.sicura && r.webgpu && (r.modo === 'menu' || r.modo === 'fail' && r.perche === 'Niente scheda grafica')), ...r });
}

// Battiscopa.exe --esci chiude il gioco aperto: serve a Sunshine quando si stacca Moonlight, e alla prova degli aggiornamenti
if (!app.requestSingleInstanceLock() || app.commandLine.hasSwitch('esci')) app.quit(); else {
  app.on('second-instance', (_, a) => { if (a.includes('--esci')) return app.quit(); if (win) { if (win.isMinimized()) win.restore(); win.focus(); } }); app.on('window-all-closed', () => app.quit()); app.setAppUserModelId('io.github.luiso1979.battiscopa');
  app.whenReady().then(() => {
    protocol.handle('app', servi); ipcMain.on('esci', () => app.quit()); ipcMain.on('pieno', pieno); ipcMain.on('copia', (_, t) => clipboard.writeText(t)); powerSaveBlocker.start('prevent-display-sleep'); // a chi usa solo il controller il computer spegnerebbe lo schermo
    Menu.setApplicationMenu(MAC ? Menu.buildFromTemplate([{ label: 'Battiscopa', submenu: [{ role: 'hide', label: 'Nascondi Battiscopa' }, { label: 'Schermo intero', accelerator: 'Ctrl+Cmd+F', click: pieno }, { type: 'separator' }, { role: 'quit', label: 'Esci da Battiscopa' }] }]) : null); apri(); aggiorna();
  });
}
