// l'unica porta fra il gioco e il programma che lo contiene: nel sito window.programma non c'e
const { contextBridge, ipcRenderer } = require('electron');
contextBridge.exposeInMainWorld('programma', { esci: () => ipcRenderer.send('esci'), pieno: () => ipcRenderer.send('pieno') });
