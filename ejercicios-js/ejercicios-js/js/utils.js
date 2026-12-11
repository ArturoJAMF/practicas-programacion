// utils.js - Funciones de ayuda para mostrar resultados en la página y en la consola (F12)
function mostrar(...args) {
    console.log(...args);
    const salida = document.getElementById("salida");
    if (!salida) return;
    const texto = args.map(a => (typeof a === "object" && a !== null) ? JSON.stringify(a) : String(a)).join(" ");
    salida.append(texto + "\n");
}
function titulo(texto) {
    console.log("\n=== " + texto + " ===");
    const salida = document.getElementById("salida");
    if (!salida) return;
    const span = document.createElement("span");
    span.className = "tit";
    span.textContent = "=== " + texto + " ===";
    salida.append(span);
}
