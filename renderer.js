window.electronAPI.onDominioDetectado((dominio) => {
  const dnsList = document.getElementById("dns-list");
  const linhas = dominio.trim().split("\n");

  linhas.forEach((linha) => {
    const li = document.createElement("li");
    li.textContent = linha;

    // Mostra o item no topo
    if (dnsList.firstChild) {
      dnsList.insertBefore(li, dnsList.firstChild);
    } else {
      dnsList.appendChild(li);
    }
  });
});
