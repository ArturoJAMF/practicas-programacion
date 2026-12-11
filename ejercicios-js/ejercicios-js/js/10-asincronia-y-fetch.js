// Función auxiliar: espera N milisegundos y devuelve una promesa
const esperar = (ms) => new Promise(resolve => setTimeout(resolve, ms));

// ===== 1. setTimeout (callback) =====
titulo("1. setTimeout y orden de ejecución");
mostrar("A: inicio (síncrono)");
setTimeout(() => mostrar("C: dentro de setTimeout (después de 0 ms)"), 0);
mostrar("B: fin del código síncrono");
// Aunque el tiempo sea 0, el callback se ejecuta DESPUÉS del código síncrono

// ===== 2. PROMESAS =====
titulo("2. Promesas");
function dividirAsync(a, b) {
    return new Promise((resolve, reject) => {
        setTimeout(() => {
            if (b === 0) reject(new Error("No se puede dividir entre cero"));
            else resolve(a / b);
        }, 500);
    });
}
dividirAsync(10, 2)
    .then(res => mostrar("Promesa resuelta: 10 / 2 =", res))
    .catch(err => mostrar("Error:", err.message))
    .finally(() => mostrar("Fin de la primera promesa"));

dividirAsync(5, 0)
    .then(res => mostrar("Resultado:", res))
    .catch(err => mostrar("Promesa rechazada:", err.message));

// ===== 3. ASYNC / AWAIT =====
async function ejemploAsyncAwait() {
    titulo("3. async / await");
    try {
        const r1 = await dividirAsync(100, 4);
        mostrar("100 / 4 =", r1);
        const r2 = await dividirAsync(r1, 5);
        mostrar("25 / 5 =", r2);
        await dividirAsync(1, 0);                   // lanza error
        mostrar("Esto no se ejecuta");
    } catch (error) {
        mostrar("Capturado con try/catch:", error.message);
    }
}

// ===== 4. PROMISE.ALL (en paralelo) =====
async function ejemploParalelo() {
    titulo("4. Promise.all: tareas en paralelo");
    const inicio = performance.now();
    const [a, b, c] = await Promise.all([
        esperar(800).then(() => "Tarea A"),
        esperar(500).then(() => "Tarea B"),
        esperar(300).then(() => "Tarea C")
    ]);
    const duracion = Math.round(performance.now() - inicio);
    mostrar(`${a}, ${b}, ${c} terminadas en ~${duracion} ms (no 1600 ms, porque van en paralelo)`);
}

// ===== 5. FETCH =====
async function ejemploFetch() {
    titulo("5. fetch: consumir una API (requiere internet)");
    try {
        const respuesta = await fetch("https://jsonplaceholder.typicode.com/users?_limit=3");
        if (!respuesta.ok) throw new Error(`HTTP ${respuesta.status}`);   // fetch no falla con 404/500, hay que revisar
        const usuarios = await respuesta.json();
        usuarios.forEach(u => mostrar(`${u.id}. ${u.name} - ${u.email} (${u.address.city})`));

        titulo("6. fetch con POST");
        const crear = await fetch("https://jsonplaceholder.typicode.com/posts", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ title: "Mi publicación", body: "Contenido de prueba", userId: 1 })
        });
        const nuevo = await crear.json();
        mostrar("Recurso creado (simulado por la API):", nuevo);
    } catch (error) {
        mostrar("No se pudo conectar con la API:", error.message);
    }
}

// ===== EJERCICIO: TEMPORIZADOR =====
async function ejemploCuentaRegresiva() {
    titulo("7. Ejercicio: cuenta regresiva");
    for (let i = 3; i >= 1; i--) {
        mostrar(`${i}...`);
        await esperar(700);
    }
    mostrar("¡Despegue! 🚀");
}

// Ejecutar todo en orden
(async function main() {
    await esperar(1200);          // deja terminar los ejemplos con promesas simples
    await ejemploAsyncAwait();
    await ejemploParalelo();
    await ejemploCuentaRegresiva();
    await ejemploFetch();
})();

/*
NOTA:
- JavaScript ejecuta primero todo el código síncrono y luego los callbacks pendientes.
- async/await es la forma más legible de trabajar con promesas.
- fetch solo rechaza la promesa ante fallos de red; revisa siempre response.ok.
*/
