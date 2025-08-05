const { contextBridge, ipcRenderer } = require("electron");

contextBridge.exposeInMainWorld("electronAPI", {
  onDominioDetectado: (callback) =>
    ipcRenderer.on("dominio-detectado", (_event, value) => callback(value)),
});
