// ===== BÁSICOS =====
titulo("Agregar, quitar y buscar");
const colores = ["rojo", "verde", "azul"];
colores.push("amarillo");        // agrega al final
colores.unshift("negro");        // agrega al inicio
mostrar("Arreglo:", colores, "| longitud:", colores.length);
mostrar("pop() quita:", colores.pop());
mostrar("shift() quita:", colores.shift());
mostrar("indexOf('verde') =", colores.indexOf("verde"));
mostrar("includes('azul') =", colores.includes("azul"));

titulo("slice vs splice");
const nums = [10, 20, 30, 40, 50];
mostrar("slice(1,3) (copia, no modifica):", nums.slice(1, 3), "| original:", nums);
nums.splice(1, 2, 99);           // desde la pos. 1 quita 2 elementos e inserta 99
mostrar("Tras splice(1,2,99):", nums);

// Datos de ejemplo para los siguientes métodos
const productos = [
    { nombre: "Playera", precio: 150, categoria: "ropa", stock: 10 },
    { nombre: "Taza",    precio: 80,  categoria: "hogar", stock: 0 },
    { nombre: "Gorra",   precio: 120, categoria: "ropa", stock: 5 },
    { nombre: "Sudadera",precio: 350, categoria: "ropa", stock: 3 },
    { nombre: "Termo",   precio: 200, categoria: "hogar", stock: 8 }
];

// ===== FOREACH, MAP, FILTER =====
titulo("forEach, map y filter");
productos.forEach((p, i) => mostrar(`${i + 1}. ${p.nombre} - $${p.precio}`));
mostrar("Solo nombres (map):", productos.map(p => p.nombre));
mostrar("Con 10% de aumento:", productos.map(p => ({ ...p, precio: p.precio * 1.1 })).map(p => p.precio));
mostrar("Precio mayor a 100 (filter):", productos.filter(p => p.precio > 100).map(p => p.nombre));
mostrar("Con stock disponible:", productos.filter(p => p.stock > 0).length, "productos");

// ===== REDUCE =====
titulo("reduce: acumular un valor");
const totalInventario = productos.reduce((acc, p) => acc + p.precio * p.stock, 0);
mostrar("Valor total del inventario: $" + totalInventario);

const porCategoria = productos.reduce((acc, p) => {
    acc[p.categoria] = (acc[p.categoria] || 0) + 1;
    return acc;
}, {});
mostrar("Productos por categoría:", porCategoria);

// ===== FIND, SOME, EVERY =====
titulo("find, findIndex, some, every");
mostrar("find (primero con precio > 300):", productos.find(p => p.precio > 300)?.nombre);
mostrar("findIndex de 'Gorra':", productos.findIndex(p => p.nombre === "Gorra"));
mostrar("some (¿alguno agotado?):", productos.some(p => p.stock === 0));
mostrar("every (¿todos cuestan > 50?):", productos.every(p => p.precio > 50));

// ===== SORT =====
titulo("sort: ordenar");
const ordenados = [...productos].sort((a, b) => a.precio - b.precio);   // copia para no mutar
mostrar("Por precio ascendente:", ordenados.map(p => `${p.nombre} $${p.precio}`));
mostrar("Alfabético:", [...productos].map(p => p.nombre).sort((a, b) => a.localeCompare(b)));
mostrar("Números mal ordenados (sin función):", [10, 9, 1, 100].sort());
mostrar("Números bien ordenados:", [10, 9, 1, 100].sort((a, b) => a - b));

// ===== OTROS =====
titulo("Otros métodos útiles");
mostrar("join:", ["a", "b", "c"].join(" - "));
mostrar("concat / spread:", [...[1, 2], ...[3, 4]]);
mostrar("flat:", [[1, 2], [3, [4]]].flat(2));
mostrar("Eliminar duplicados con Set:", [...new Set([1, 2, 2, 3, 3, 3])]);
mostrar("reverse:", [1, 2, 3].reverse());
mostrar("Array.from({length:5}, (_, i) => i*2):", Array.from({ length: 5 }, (_, i) => i * 2));

// ===== DESESTRUCTURACIÓN =====
titulo("Desestructuración de arreglos");
const [primero, segundo, ...resto] = [1, 2, 3, 4, 5];
mostrar("primero:", primero, "| segundo:", segundo, "| resto:", resto);

// ===== EJERCICIOS =====
titulo("Ejercicio: promedio, máximo y mínimo");
const calificaciones = [8, 9.5, 7, 10, 6.5];
const promedio = calificaciones.reduce((a, b) => a + b, 0) / calificaciones.length;
mostrar("Promedio:", promedio.toFixed(2), "| Máx:", Math.max(...calificaciones), "| Mín:", Math.min(...calificaciones));

titulo("Ejercicio: contar frecuencia de palabras");
const frase = "el perro y el gato y el pez";
const frecuencia = frase.split(" ").reduce((acc, p) => (acc[p] = (acc[p] || 0) + 1, acc), {});
mostrar(frecuencia);

/*
NOTA:
- map, filter y reduce NO modifican el arreglo original (devuelven uno nuevo).
- sort, reverse, push, pop y splice SÍ lo modifican: usa [...arreglo] para copiar antes.
- sort() sin función compara como texto: siempre pasa (a, b) => a - b para números.
*/
