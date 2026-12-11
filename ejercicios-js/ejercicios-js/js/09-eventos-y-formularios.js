// ===== 1. EVENTOS BÁSICOS =====
let cuenta = 0;
document.getElementById("btnContar").addEventListener("click", () => {
    cuenta++;
    document.getElementById("cuenta").textContent = cuenta;
});

const zona = document.getElementById("zona");
zona.addEventListener("mouseenter", () => { zona.style.background = "#d4edda"; zona.textContent = "¡Estás dentro!"; });
zona.addEventListener("mouseleave", () => { zona.style.background = "#fff";    zona.textContent = "Pasa el mouse por aquí"; });

// ===== 2. EVENTO INPUT =====
const mensaje = document.getElementById("mensaje");
mensaje.addEventListener("input", () => {
    document.getElementById("contador").textContent = mensaje.value.length;
});

// ===== 3. TECLADO =====
document.getElementById("teclado").addEventListener("keydown", (evento) => {
    document.getElementById("tecla").textContent = `${evento.key} (código: ${evento.code})`;
    if (evento.key === "Enter") evento.target.value = "";   // limpiar con Enter
});

// ===== 4. DELEGACIÓN DE EVENTOS =====
// Un solo listener en el padre atiende a todos los hijos, incluso los que se crean después.
const listaTareas = document.getElementById("tareas");
const inputTarea = document.getElementById("nuevaTarea");

function agregarTarea() {
    const texto = inputTarea.value.trim();
    if (!texto) return;
    const li = document.createElement("li");
    li.innerHTML = `<span class="texto"></span> <button class="borrar">✖</button>`;
    li.querySelector(".texto").textContent = texto;     // textContent evita inyección de HTML
    listaTareas.appendChild(li);
    inputTarea.value = "";
    inputTarea.focus();
}
document.getElementById("btnAgregarTarea").addEventListener("click", agregarTarea);
inputTarea.addEventListener("keydown", e => { if (e.key === "Enter") agregarTarea(); });

listaTareas.addEventListener("click", (e) => {
    if (e.target.classList.contains("borrar")) {
        e.target.closest("li").remove();                // eliminar la tarea
    } else if (e.target.classList.contains("texto")) {
        e.target.style.textDecoration =
            e.target.style.textDecoration === "line-through" ? "none" : "line-through";  // marcar como hecha
    }
});

// ===== 5. VALIDACIÓN DE FORMULARIO =====
const form = document.getElementById("registro");

// Cada validador devuelve un mensaje de error o "" si es válido
const validadores = {
    nombre: v => v.trim().length < 3 ? "Mínimo 3 caracteres" : "",
    correo: v => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v) ? "" : "Correo no válido",
    clave:  v => v.length < 8 ? "Mínimo 8 caracteres" : !/\d/.test(v) ? "Debe incluir un número" : "",
    clave2: v => v !== form.clave.value ? "Las contraseñas no coinciden" : ""
};

function validarCampo(campo) {
    const mensajeError = validadores[campo.name](campo.value);
    document.getElementById(`error-${campo.name}`).textContent = mensajeError;
    campo.style.borderColor = mensajeError ? "#c0392b" : "#27ae60";
    return mensajeError === "";
}

// Validar en tiempo real al escribir
Object.keys(validadores).forEach(nombreCampo => {
    form[nombreCampo].addEventListener("input", e => validarCampo(e.target));
});

form.addEventListener("submit", (evento) => {
    evento.preventDefault();                            // evita que la página se recargue
    const todoValido = Object.keys(validadores)
        .map(nombreCampo => validarCampo(form[nombreCampo]))   // validar TODOS (sin cortar en el primero)
        .every(Boolean);

    const resultado = document.getElementById("resultado");
    if (todoValido) {
        const datos = Object.fromEntries(new FormData(form));
        delete datos.clave; delete datos.clave2;        // no mostrar contraseñas
        resultado.className = "ok";
        resultado.textContent = `¡Registro exitoso! Datos: ${JSON.stringify(datos)}`;
        form.reset();
        form.querySelectorAll("input").forEach(i => i.style.borderColor = "");
    } else {
        resultado.className = "error";
        resultado.textContent = "Corrige los errores marcados.";
    }
});

/*
NOTA:
- preventDefault() detiene el comportamiento por defecto (enviar formulario, seguir enlace).
- La delegación de eventos es más eficiente y funciona con elementos creados dinámicamente.
- La validación en JavaScript mejora la experiencia, pero SIEMPRE debe repetirse en el servidor.
*/
