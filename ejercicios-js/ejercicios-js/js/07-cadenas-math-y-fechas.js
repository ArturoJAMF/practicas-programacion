// ===== CADENAS =====
titulo("Métodos de cadenas");
const frase = "  Querétaro es Patrimonio de la Humanidad  ";
mostrar("length:", frase.length);
mostrar("trim:", `[${frase.trim()}]`);
const t = frase.trim();
mostrar("toUpperCase:", t.toUpperCase());
mostrar("toLowerCase:", t.toLowerCase());
mostrar("charAt(0):", t.charAt(0), "| t[1]:", t[1]);
mostrar("indexOf('es'):", t.indexOf("es"));
mostrar("includes('Patrimonio'):", t.includes("Patrimonio"));
mostrar("startsWith('Que'):", t.startsWith("Que"), "| endsWith('dad'):", t.endsWith("dad"));
mostrar("slice(0, 9):", t.slice(0, 9));
mostrar("replace:", t.replace("Patrimonio", "Orgullo"));
mostrar("replaceAll:", "a-b-c".replaceAll("-", "/"));
mostrar("split:", t.split(" "));
mostrar("repeat:", "ja".repeat(3));
mostrar("padStart:", "7".padStart(3, "0"), "| padEnd:", "7".padEnd(3, "*"));

// ===== EJERCICIOS DE CADENAS =====
titulo("Ejercicio: capitalizar cada palabra");
const capitalizar = txt => txt.toLowerCase().split(" ").map(p => p.charAt(0).toUpperCase() + p.slice(1)).join(" ");
mostrar(capitalizar("juan ARTURO ferrusca moreno"));

titulo("Ejercicio: contar vocales");
const contarVocales = txt => (txt.match(/[aeiouáéíóú]/gi) || []).length;
mostrar("Vocales en 'Santa Cruz de los Milagros':", contarVocales("Santa Cruz de los Milagros"));

titulo("Ejercicio: invertir una cadena");
mostrar("JavaScript ->", "JavaScript".split("").reverse().join(""));

titulo("Ejercicio: generar un slug para URL");
const slug = txt => txt.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "")
                       .replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
mostrar(slug("¡Playera Querétaro 2026 – Edición Especial!"));

titulo("Ejercicio: validar correo con expresión regular");
const esCorreo = c => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(c);
["arturo@correo.com", "arturo@", "a b@c.com"].forEach(c => mostrar(c, "->", esCorreo(c)));

// ===== MATH =====
titulo("Objeto Math");
mostrar("round(4.5):", Math.round(4.5), "| floor(4.9):", Math.floor(4.9), "| ceil(4.1):", Math.ceil(4.1), "| trunc(-4.9):", Math.trunc(-4.9));
mostrar("max / min:", Math.max(3, 9, 2), Math.min(3, 9, 2));
mostrar("abs(-7):", Math.abs(-7), "| pow(2,10):", Math.pow(2, 10), "| sqrt(81):", Math.sqrt(81));
mostrar("PI:", Math.PI);
mostrar("Aleatorio 0-1:", Math.random());

const aleatorioEntre = (min, max) => Math.floor(Math.random() * (max - min + 1)) + min;
mostrar("Entero aleatorio entre 1 y 6 (dado):", aleatorioEntre(1, 6));

titulo("Ejercicio: elegir un elemento al azar");
const frasesAzar = ["Hola", "Bienvenido", "Saludos", "Qué tal"];
mostrar(frasesAzar[aleatorioEntre(0, frasesAzar.length - 1)]);

// ===== INTL: FORMATO =====
titulo("Formato de moneda y números (Intl)");
const dinero = new Intl.NumberFormat("es-MX", { style: "currency", currency: "MXN" });
mostrar(dinero.format(1234567.5));
mostrar((0.256).toLocaleString("es-MX", { style: "percent" }));

// ===== FECHAS =====
titulo("Objeto Date");
const hoy = new Date();
mostrar("Ahora:", hoy.toString());
mostrar("Año:", hoy.getFullYear(), "| Mes (0-11):", hoy.getMonth(), "| Día:", hoy.getDate(), "| Día semana (0=dom):", hoy.getDay());
mostrar("Formato local:", hoy.toLocaleDateString("es-MX", { weekday: "long", year: "numeric", month: "long", day: "numeric" }));
mostrar("Hora local:", hoy.toLocaleTimeString("es-MX"));
mostrar("ISO:", hoy.toISOString());

titulo("Ejercicio: calcular edad");
function calcularEdad(fechaNacimiento) {
    const nac = new Date(fechaNacimiento);
    const ahora = new Date();
    let edad = ahora.getFullYear() - nac.getFullYear();
    const aunNoCumple = ahora.getMonth() < nac.getMonth() ||
                       (ahora.getMonth() === nac.getMonth() && ahora.getDate() < nac.getDate());
    if (aunNoCumple) edad--;
    return edad;
}
mostrar("Nacido el 2003-11-01 tiene", calcularEdad("2003-11-01"), "años");

titulo("Ejercicio: días entre dos fechas");
const diasEntre = (f1, f2) => Math.round(Math.abs(new Date(f2) - new Date(f1)) / (1000 * 60 * 60 * 24));
mostrar("Del 2026-01-01 al 2026-12-25:", diasEntre("2026-01-01", "2026-12-25"), "días");

titulo("Ejercicio: sumar días a una fecha");
const sumarDias = (fecha, dias) => { const f = new Date(fecha); f.setDate(f.getDate() + dias); return f; };
mostrar("Hoy + 30 días:", sumarDias(new Date(), 30).toLocaleDateString("es-MX"));

/*
NOTA:
- Los meses en Date empiezan en 0 (enero = 0).
- Restar dos fechas devuelve milisegundos.
- Para dinero y fechas, Intl y toLocaleDateString dan formato correcto según el país.
*/
