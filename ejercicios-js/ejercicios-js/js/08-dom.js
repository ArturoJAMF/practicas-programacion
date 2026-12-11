// ===== SELECCIONAR ELEMENTOS =====
const titulo_ = document.getElementById("titulo");               // por id
const parrafo = document.querySelector("#parrafo");              // por selector CSS (el primero)
const items = document.querySelectorAll(".item");                // todos los que coincidan (NodeList)
const lista = document.getElementById("lista");
const enlace = document.getElementById("enlace");

// ===== CAMBIAR TEXTO =====
let contadorClics = 0;
document.getElementById("btnTexto").addEventListener("click", () => {
    contadorClics++;
    titulo_.textContent = `Título cambiado ${contadorClics} vez/veces`;   // textContent: texto seguro
});

// ===== CAMBIAR ESTILOS =====
document.getElementById("btnEstilo").addEventListener("click", () => {
    parrafo.style.backgroundColor = "#d4edda";
    parrafo.style.color = "#155724";
    parrafo.style.fontSize = "1.4rem";
    parrafo.style.borderRadius = "20px";
});

// ===== CLASES =====
document.getElementById("btnClase").addEventListener("click", () => {
    parrafo.classList.toggle("resaltado");          // add, remove, toggle, contains
});

// ===== ATRIBUTOS =====
document.getElementById("btnAtributo").addEventListener("click", () => {
    enlace.setAttribute("href", "https://developer.mozilla.org/es/");
    enlace.textContent = "Ahora apunto a MDN";
    mostrar("href actual:", enlace.getAttribute("href"));
});

// ===== CREAR ELEMENTOS =====
let numero = 1;
document.getElementById("btnAgregar").addEventListener("click", () => {
    const li = document.createElement("li");                // 1. crear
    li.textContent = `Elemento nuevo #${numero++}`;         // 2. configurar
    lista.appendChild(li);                                  // 3. insertar en el DOM
});

// ===== ELIMINAR ELEMENTOS =====
document.getElementById("btnEliminar").addEventListener("click", () => {
    const ultimo = lista.lastElementChild;
    if (ultimo) ultimo.remove();
    else mostrar("No hay más elementos para eliminar");
});

// ===== INNERHTML =====
document.getElementById("btnInsertar").addEventListener("click", () => {
    // innerHTML interpreta HTML. NUNCA lo uses con texto escrito por usuarios (riesgo XSS).
    lista.insertAdjacentHTML("beforeend", "<li><strong>Insertado</strong> con <em>HTML</em></li>");
});

// ===== SELECCIONAR VARIOS =====
document.getElementById("btnTodos").addEventListener("click", () => {
    items.forEach((el, i) => {
        el.classList.add("resaltado");
        el.textContent = `Item ${i + 1} resaltado`;
    });
});

// ===== RECORRER EL DOM =====
document.getElementById("btnFamilia").addEventListener("click", () => {
    const medio = document.getElementById("medio");
    titulo("Relaciones del DOM");
    mostrar("Padre:", medio.parentElement.id);
    mostrar("Hermano anterior:", medio.previousElementSibling.textContent);
    mostrar("Hermano siguiente:", medio.nextElementSibling.textContent);
    mostrar("Hijos del padre:", medio.parentElement.children.length);
});

/*
NOTA:
- textContent es seguro; innerHTML interpreta etiquetas (riesgo si incluye datos del usuario).
- El flujo para crear elementos es: createElement -> configurar -> appendChild.
- querySelectorAll devuelve una NodeList: puedes usar forEach sobre ella.
*/
