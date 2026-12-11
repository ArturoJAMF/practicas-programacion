// ===== CREAR Y ACCEDER =====
titulo("Crear objetos y acceder a propiedades");
const negocio = {
    nombre: "QroArte",
    ciudad: "Santiago de Querétaro",
    activo: true,
    productos: ["Playera", "Taza"],
    contacto: { correo: "info@qroarte.mx", telefono: "4420000000" },
    // Método: función dentro del objeto
    presentar() {
        return `${this.nombre} está en ${this.ciudad}`;
    }
};
mostrar("Notación punto:", negocio.nombre);
mostrar("Notación corchetes:", negocio["ciudad"]);
mostrar("Propiedad anidada:", negocio.contacto.correo);
mostrar("Método:", negocio.presentar());
mostrar("Encadenamiento opcional (?.):", negocio.direccion?.calle, "(undefined sin error)");

// ===== AGREGAR, MODIFICAR, ELIMINAR =====
titulo("Agregar, modificar y eliminar");
negocio.fundacion = 2024;
negocio.activo = false;
delete negocio.contacto.telefono;
mostrar("¿Tiene 'fundacion'?", "fundacion" in negocio);
mostrar(negocio.contacto);

// ===== OBJECT.KEYS, VALUES, ENTRIES =====
titulo("Object.keys / values / entries");
const producto = { nombre: "Playera", precio: 150, talla: "M" };
mostrar("keys:", Object.keys(producto));
mostrar("values:", Object.values(producto));
mostrar("entries:", Object.entries(producto));
for (const [clave, valor] of Object.entries(producto)) mostrar(`  ${clave} => ${valor}`);

// ===== DESESTRUCTURACIÓN =====
titulo("Desestructuración");
const { nombre, precio, color = "negro" } = producto;   // color toma valor por defecto
mostrar(nombre, precio, color);
const { nombre: nombreProducto } = producto;            // renombrar variable
mostrar("Renombrada:", nombreProducto);

function mostrarProducto({ nombre, precio }) {          // desestructurar en parámetros
    return `${nombre}: $${precio}`;
}
mostrar(mostrarProducto(producto));

// ===== SPREAD =====
titulo("Spread: copiar y combinar objetos");
const copia = { ...producto };
const actualizado = { ...producto, precio: 175, oferta: true };
mostrar("Copia:", copia);
mostrar("Actualizado:", actualizado);
mostrar("Original intacto:", producto);

// ===== COPIA PROFUNDA =====
titulo("Copia superficial vs profunda");
const original = { a: 1, interno: { b: 2 } };
const superficial = { ...original };
const profunda = structuredClone(original);
superficial.interno.b = 99;
mostrar("Original tras modificar copia superficial:", original, "(¡cambió!)");
profunda.interno.b = 500;
mostrar("Original tras modificar copia profunda:", original, "(no cambia)");

// ===== JSON =====
titulo("JSON: stringify y parse");
const cliente = { nombre: "Ana", edad: 30, pedidos: [1, 2, 3], vip: true };
const texto = JSON.stringify(cliente);
mostrar("Texto JSON:", texto);
mostrar("Tipo:", typeof texto);
const objeto = JSON.parse(texto);
mostrar("Objeto de nuevo:", objeto.nombre, "| tipo:", typeof objeto);
mostrar("Con formato:\n" + JSON.stringify(cliente, null, 2));

try {
    JSON.parse("{ esto no es json }");
} catch (e) {
    mostrar("JSON inválido capturado:", e.name);
}

// ===== EJERCICIO: AGRUPAR =====
titulo("Ejercicio: lista de alumnos y promedio");
const alumnos = [
    { nombre: "Ana",   notas: [9, 8, 10] },
    { nombre: "Luis",  notas: [6, 7, 5] },
    { nombre: "Marta", notas: [10, 9, 9] }
];
const resultados = alumnos.map(({ nombre, notas }) => {
    const prom = notas.reduce((a, b) => a + b, 0) / notas.length;
    return { nombre, promedio: +prom.toFixed(1), aprobado: prom >= 7 };
});
mostrar(resultados);

// ===== this EN CLASES SIMPLES =====
titulo("Método con this");
const contador = {
    valor: 0,
    sumar() { this.valor++; return this; }   // return this permite encadenar
};
mostrar("Encadenado:", contador.sumar().sumar().sumar().valor);

/*
NOTA:
- JSON.stringify convierte objeto -> texto; JSON.parse convierte texto -> objeto.
- El spread {...obj} hace una copia SUPERFICIAL; usa structuredClone para copia profunda.
- Las funciones flecha NO tienen su propio this: en métodos de objeto usa la forma normal.
*/
