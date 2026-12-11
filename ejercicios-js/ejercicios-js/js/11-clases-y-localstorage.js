// ===== CLASE BASE =====
class Producto {
    #costo;                                    // propiedad privada (solo accesible dentro de la clase)

    constructor(nombre, precio, costo = 0) {
        this.nombre = nombre;
        this.precio = precio;
        this.#costo = costo;
    }

    // Getter: se usa como propiedad (producto.ganancia)
    get ganancia() {
        return this.precio - this.#costo;
    }

    // Setter con validación
    set descuento(porcentaje) {
        if (porcentaje < 0 || porcentaje > 100) throw new RangeError("Descuento inválido");
        this.precio = +(this.precio * (1 - porcentaje / 100)).toFixed(2);
    }

    describir() {
        return `${this.nombre} - $${this.precio}`;
    }

    // Método estático: se llama sobre la clase, no sobre la instancia
    static desdeObjeto({ nombre, precio, costo }) {
        return new Producto(nombre, precio, costo);
    }
}

// ===== HERENCIA =====
class ProductoRopa extends Producto {
    constructor(nombre, precio, costo, talla) {
        super(nombre, precio, costo);          // llama al constructor del padre
        this.talla = talla;
    }
    describir() {                              // sobrescribe el método del padre
        return `${super.describir()} (talla ${this.talla})`;
    }
}

titulo("Clases, getters, setters y herencia");
const taza = new Producto("Taza", 80, 40);
const playera = new ProductoRopa("Playera", 150, 70, "M");
mostrar(taza.describir(), "| ganancia:", taza.ganancia);
mostrar(playera.describir(), "| ganancia:", playera.ganancia);
playera.descuento = 10;
mostrar("Playera con 10% de descuento:", playera.describir());
mostrar("¿playera es Producto?", playera instanceof Producto);
try { playera.descuento = 150; } catch (e) { mostrar("Error capturado:", e.name, "-", e.message); }
mostrar("Creada con método estático:", Producto.desdeObjeto({ nombre: "Gorra", precio: 120, costo: 50 }).describir());

// ===== CLASE CARRITO CON LOCALSTORAGE =====
class Carrito {
    static CLAVE = "carrito-ejercicio11";

    constructor() {
        this.items = this.cargar();
    }

    agregar(nombre, precio, cantidad = 1) {
        const existente = this.items.find(i => i.nombre === nombre);
        if (existente) existente.cantidad += cantidad;
        else this.items.push({ nombre, precio, cantidad });
        this.guardar();
    }

    quitar(nombre) {
        this.items = this.items.filter(i => i.nombre !== nombre);
        this.guardar();
    }

    vaciar() {
        this.items = [];
        this.guardar();
    }

    get total() {
        return this.items.reduce((acc, i) => acc + i.precio * i.cantidad, 0);
    }

    guardar() {
        localStorage.setItem(Carrito.CLAVE, JSON.stringify(this.items));   // solo guarda texto
    }

    cargar() {
        try {
            return JSON.parse(localStorage.getItem(Carrito.CLAVE)) ?? [];  // si no existe, arreglo vacío
        } catch {
            return [];
        }
    }
}

titulo("localStorage: el carrito se conserva al recargar la página");
const carrito = new Carrito();
mostrar("Items guardados desde la visita anterior:", carrito.items.length);

if (carrito.items.length === 0) {
    carrito.agregar("Playera", 150, 2);
    carrito.agregar("Taza", 80);
    carrito.agregar("Taza", 80);            // suma cantidad al existente
    mostrar("Primera visita: se agregaron productos de ejemplo. ¡Recarga la página (F5)!");
}
carrito.items.forEach(i => mostrar(`  ${i.cantidad} x ${i.nombre} = $${i.cantidad * i.precio}`));
mostrar("Total: $" + carrito.total);

// Botón para limpiar el carrito
const btn = document.createElement("button");
btn.textContent = "Vaciar carrito y localStorage";
btn.addEventListener("click", () => { carrito.vaciar(); localStorage.removeItem(Carrito.CLAVE); location.reload(); });
document.getElementById("salida").before(btn);

// ===== EJERCICIO: sessionStorage y contador de visitas =====
titulo("Ejercicio: contador de visitas");
const visitas = Number(localStorage.getItem("visitas-ejercicio11") ?? 0) + 1;
localStorage.setItem("visitas-ejercicio11", visitas);
mostrar("Has abierto esta página", visitas, "vez/veces");

/*
NOTA:
- localStorage guarda SOLO texto: usa JSON.stringify al guardar y JSON.parse al leer.
- Los datos persisten aunque cierres el navegador; sessionStorage se borra al cerrar la pestaña.
- #campo es privado de verdad; get/set permiten controlar el acceso y validar.
*/
