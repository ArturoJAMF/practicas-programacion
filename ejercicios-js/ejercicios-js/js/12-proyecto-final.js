// ================= DATOS =================
const PRODUCTOS = [
    { id: 1, nombre: "Playera QroArte",  precio: 150, categoria: "Ropa",     stock: 10, emoji: "👕" },
    { id: 2, nombre: "Taza artesanal",   precio: 80,  categoria: "Hogar",    stock: 0,  emoji: "☕" },
    { id: 3, nombre: "Gorra bordada",    precio: 120, categoria: "Ropa",     stock: 5,  emoji: "🧢" },
    { id: 4, nombre: "Sudadera",         precio: 350, categoria: "Ropa",     stock: 3,  emoji: "🧥" },
    { id: 5, nombre: "Termo",            precio: 200, categoria: "Hogar",    stock: 8,  emoji: "🥤" },
    { id: 6, nombre: "Llavero acrílico", precio: 35,  categoria: "Accesorios", stock: 25, emoji: "🔑" },
    { id: 7, nombre: "Mochila",          precio: 420, categoria: "Accesorios", stock: 4,  emoji: "🎒" },
    { id: 8, nombre: "Libreta",          precio: 60,  categoria: "Papelería", stock: 15, emoji: "📓" }
];
const CUPONES = { QRO10: 0.10, ARTE20: 0.20 };   // código -> porcentaje de descuento
const IVA = 0.16;
const CLAVE_STORAGE = "qroarte-carrito-v1";

// ================= ESTADO =================
const estado = {
    carrito: cargarCarrito(),     // [{ id, cantidad }]
    cupon: null                   // { codigo, porcentaje }
};

// ================= REFERENCIAS AL DOM =================
const $ = (selector) => document.querySelector(selector);
const catalogo = $("#catalogo");
const listaCarrito = $("#listaCarrito");

// ================= UTILIDADES =================
const dinero = new Intl.NumberFormat("es-MX", { style: "currency", currency: "MXN" });
const buscarProducto = (id) => PRODUCTOS.find(p => p.id === id);

function cargarCarrito() {
    try { return JSON.parse(localStorage.getItem(CLAVE_STORAGE)) ?? []; }
    catch { return []; }
}
function guardarCarrito() {
    try { localStorage.setItem(CLAVE_STORAGE, JSON.stringify(estado.carrito)); } catch { /* almacenamiento no disponible */ }
}
let temporizadorMensaje;
function avisar(texto) {
    const m = $("#mensaje");
    m.textContent = texto;
    m.classList.add("visible");
    clearTimeout(temporizadorMensaje);
    temporizadorMensaje = setTimeout(() => m.classList.remove("visible"), 2000);
}

// ================= CATÁLOGO =================
function productosVisibles() {
    const texto = $("#buscador").value.trim().toLowerCase();
    const categoria = $("#filtroCategoria").value;
    const orden = $("#orden").value;

    return PRODUCTOS
        .filter(p => p.nombre.toLowerCase().includes(texto))
        .filter(p => categoria === "todas" || p.categoria === categoria)
        .sort((a, b) => {
            if (orden === "menor") return a.precio - b.precio;
            if (orden === "mayor") return b.precio - a.precio;
            return a.nombre.localeCompare(b.nombre);
        });
}

function renderizarCatalogo() {
    const lista = productosVisibles();
    $("#sinResultados").hidden = lista.length > 0;
    catalogo.innerHTML = lista.map(p => `
        <article class="producto ${p.stock === 0 ? "agotado" : ""}">
            <div class="emoji">${p.emoji}</div>
            <h3>${p.nombre}</h3>
            <p><small>${p.categoria}</small></p>
            <p class="precio">${dinero.format(p.precio)}</p>
            <p><small>${p.stock > 0 ? `Disponibles: ${p.stock}` : "Agotado"}</small></p>
            <button class="btn" data-id="${p.id}" ${p.stock === 0 ? "disabled" : ""}>Agregar al carrito</button>
        </article>`).join("");
}

function llenarCategorias() {
    const categorias = [...new Set(PRODUCTOS.map(p => p.categoria))].sort();
    $("#filtroCategoria").insertAdjacentHTML("beforeend",
        categorias.map(c => `<option value="${c}">${c}</option>`).join(""));
}

// ================= CARRITO: LÓGICA =================
function agregarAlCarrito(id) {
    const producto = buscarProducto(id);
    const linea = estado.carrito.find(l => l.id === id);
    const enCarrito = linea ? linea.cantidad : 0;

    if (enCarrito >= producto.stock) {
        avisar(`Solo hay ${producto.stock} de "${producto.nombre}"`);
        return;
    }
    if (linea) linea.cantidad++;
    else estado.carrito.push({ id, cantidad: 1 });

    guardarCarrito();
    renderizarCarrito();
    avisar(`"${producto.nombre}" agregado 🛒`);
}

function cambiarCantidad(id, delta) {
    const linea = estado.carrito.find(l => l.id === id);
    if (!linea) return;
    const nueva = linea.cantidad + delta;

    if (nueva <= 0) return quitarDelCarrito(id);
    if (nueva > buscarProducto(id).stock) { avisar("No hay más stock disponible"); return; }

    linea.cantidad = nueva;
    guardarCarrito();
    renderizarCarrito();
}

function quitarDelCarrito(id) {
    estado.carrito = estado.carrito.filter(l => l.id !== id);
    guardarCarrito();
    renderizarCarrito();
}

function calcularTotales() {
    const subtotal = estado.carrito.reduce((acc, l) => acc + buscarProducto(l.id).precio * l.cantidad, 0);
    const descuento = estado.cupon ? subtotal * estado.cupon.porcentaje : 0;
    const base = subtotal - descuento;
    const iva = base * IVA;
    return { subtotal, descuento, iva, total: base + iva };
}

// ================= CARRITO: INTERFAZ =================
function renderizarCarrito() {
    const cantidadTotal = estado.carrito.reduce((acc, l) => acc + l.cantidad, 0);
    $("#cantidadTotal").textContent = cantidadTotal;

    if (estado.carrito.length === 0) {
        listaCarrito.innerHTML = `<li style="justify-content:center;color:#777">Tu carrito está vacío</li>`;
    } else {
        listaCarrito.innerHTML = estado.carrito.map(l => {
            const p = buscarProducto(l.id);
            return `
            <li>
                <span>${p.emoji} <strong>${p.nombre}</strong><br><small>${dinero.format(p.precio)} c/u</small></span>
                <span class="cantidad">
                    <button data-accion="menos" data-id="${p.id}" aria-label="Quitar uno">−</button>
                    ${l.cantidad}
                    <button data-accion="mas" data-id="${p.id}" aria-label="Agregar uno">+</button>
                </span>
                <span>${dinero.format(p.precio * l.cantidad)}</span>
                <button class="quitar" data-accion="quitar" data-id="${p.id}" aria-label="Eliminar">🗑</button>
            </li>`;
        }).join("");
    }

    const t = calcularTotales();
    $("#subtotal").textContent = dinero.format(t.subtotal);
    $("#descuento").textContent = "-" + dinero.format(t.descuento);
    $("#iva").textContent = dinero.format(t.iva);
    $("#total").textContent = dinero.format(t.total);
}

function abrirPanel(abrir) {
    $("#panel").classList.toggle("abierto", abrir);
    $("#fondo").classList.toggle("visible", abrir);
}

// ================= EVENTOS =================
// Delegación: un solo listener para todos los botones "Agregar"
catalogo.addEventListener("click", (e) => {
    const boton = e.target.closest("button[data-id]");
    if (boton) agregarAlCarrito(Number(boton.dataset.id));
});

// Delegación para los botones dentro del carrito
listaCarrito.addEventListener("click", (e) => {
    const boton = e.target.closest("button[data-accion]");
    if (!boton) return;
    const id = Number(boton.dataset.id);
    const accion = boton.dataset.accion;
    if (accion === "mas") cambiarCantidad(id, 1);
    if (accion === "menos") cambiarCantidad(id, -1);
    if (accion === "quitar") quitarDelCarrito(id);
});

["#buscador", "#filtroCategoria", "#orden"].forEach(sel => {
    $(sel).addEventListener("input", renderizarCatalogo);
});

$("#btnCarrito").addEventListener("click", () => abrirPanel(true));
$("#cerrarPanel").addEventListener("click", () => abrirPanel(false));
$("#fondo").addEventListener("click", () => abrirPanel(false));
document.addEventListener("keydown", (e) => { if (e.key === "Escape") abrirPanel(false); });

$("#aplicarCupon").addEventListener("click", () => {
    const codigo = $("#cupon").value.trim().toUpperCase();
    if (CUPONES[codigo]) {
        estado.cupon = { codigo, porcentaje: CUPONES[codigo] };
        avisar(`Cupón ${codigo} aplicado: ${CUPONES[codigo] * 100}% de descuento`);
    } else {
        estado.cupon = null;
        avisar("Cupón no válido");
    }
    renderizarCarrito();
});

$("#vaciar").addEventListener("click", () => {
    estado.carrito = [];
    estado.cupon = null;
    $("#cupon").value = "";
    guardarCarrito();
    renderizarCarrito();
});

$("#pagar").addEventListener("click", () => {
    if (estado.carrito.length === 0) { avisar("Agrega productos primero"); return; }
    const t = calcularTotales();
    alert(`¡Gracias por tu compra en QroArte!\nTotal a pagar: ${dinero.format(t.total)}`);
    estado.carrito = [];
    estado.cupon = null;
    guardarCarrito();
    renderizarCarrito();
    abrirPanel(false);
});

// ================= INICIO =================
llenarCategorias();
renderizarCatalogo();
renderizarCarrito();

/*
NOTA:
Este proyecto integra: arreglos (map/filter/reduce/sort), objetos, template literals,
manipulación del DOM, delegación de eventos, Intl y localStorage.
RETOS:
1. Agrega un botón para ordenar por categoría.
2. Guarda también el cupón aplicado en localStorage.
3. Agrega un campo "envío" con costo fijo si el subtotal es menor a $500.
4. Carga los productos desde un archivo productos.json usando fetch.
*/
