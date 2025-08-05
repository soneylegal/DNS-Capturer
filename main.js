const { app, BrowserWindow } = require("electron");
const path = require("path");
const { spawn } = require("child_process");

let mainWindow;

function createWindow() {
  mainWindow = new BrowserWindow({
    width: 800,
    height: 600,
    webPreferences: {
      preload: path.join(__dirname, "preload.js"),
    },
  });

  mainWindow.loadFile("index.html");

  // Roda o sniffer como subprocesso
  const sniffer = spawn("python", ["backend/sniffer.py"]);

  sniffer.stdout.on("data", (data) => {
    const text = data.toString();
    console.log("Sniffer:", text);

    // Envia o texto para o renderer
    mainWindow.webContents.send("dominio-detectado", text);
  });

  sniffer.stderr.on("data", (data) => {
    console.error(`Erro no sniffer: ${data}`);
  });

  sniffer.on("close", (code) => {
    console.log(`Sniffer finalizado com código ${code}`);
  });
}

app.whenReady().then(createWindow);
