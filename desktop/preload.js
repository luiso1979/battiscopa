// l'unica porta fra il gioco e il programma che lo contiene: nel sito window.programma non c'e
const { contextBridge, ipcRenderer } = require('electron'); let nuova = null, chi = null; ipcRenderer.on('novita', (_, d) => { nuova = d; chi?.(d); });
contextBridge.exposeInMainWorld('programma', { versione: process.argv.find(a => a.startsWith('--versione='))?.slice(11) ?? '', esci: () => ipcRenderer.send('esci'), pieno: () => ipcRenderer.send('pieno'), aggiorna: () => ipcRenderer.send('aggiorna'), copia: t => ipcRenderer.send('copia', String(t)),
  novita: f => { chi = f; if (nuova) f(nuova); } }); // f({ versione, pronta }): c'e una versione nuova, gia scaricata oppure da scaricare a mano
