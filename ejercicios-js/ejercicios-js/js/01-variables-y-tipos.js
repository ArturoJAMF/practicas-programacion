// ===== VARIABLES =====
titulo("Variables: let, const, var");
let nombre = "Arturo";          // let: se puede reasignar
const PI = 3.1416;              // const: no se puede reasignar
var antiguo = "evita var";      // var: forma antigua, evítala

nombre = "Juan Arturo";
mostrar("Nombre:", nombre);
mostrar("PI:", PI);

try {
    PI = 3;                      // Error: no se puede reasignar una constante
} catch (e) {
    mostrar("Error al reasignar const:", e.message);
}

// const con objetos: no puedes reasignar la variable, pero sí modificar el contenido
const persona = { nombre: "Ana" };
persona.nombre = "María";
mostrar("Objeto const modificado:", persona);

// ===== TIPOS DE DATOS =====
titulo("Tipos de datos (typeof)");
const texto = "Hola";
const numero = 42;
const decimal = 3.14;
const booleano = true;
const nulo = null;
let indefinido;
const arreglo = [1, 2, 3];
const objeto = { a: 1 };
const funcion = () => {};
const simbolo = Symbol("id");
const grande = 123456789012345678901234567890n;

mostrar("string:", typeof texto);
mostrar("number:", typeof numero, typeof decimal);
mostrar("boolean:", typeof booleano);
mostrar("null:", typeof nulo, "(curiosidad: es 'object' por un error histórico)");
mostrar("undefined:", typeof indefinido);
mostrar("arreglo:", typeof arreglo, "| ¿es arreglo?", Array.isArray(arreglo));
mostrar("objeto:", typeof objeto);
mostrar("función:", typeof funcion);
mostrar("symbol:", typeof simbolo);
mostrar("bigint:", typeof grande);

// ===== CONVERSIÓN DE TIPOS =====
titulo("Conversión de tipos");
mostrar("Number('25') =", Number("25"));
mostrar("parseInt('42px') =", parseInt("42px"));
mostrar("parseFloat('3.5kg') =", parseFloat("3.5kg"));
mostrar("Number('hola') =", Number("hola"), "(NaN = Not a Number)");
mostrar("String(123) =", String(123), typeof String(123));
mostrar("Boolean(0) =", Boolean(0), "| Boolean('hola') =", Boolean("hola"));
mostrar("'5' + 3 =", "5" + 3, "(concatena)");
mostrar("'5' - 3 =", "5" - 3, "(resta numérica)");
mostrar("0.1 + 0.2 =", 0.1 + 0.2, "(error de precisión flotante)");
mostrar("(0.1 + 0.2).toFixed(2) =", (0.1 + 0.2).toFixed(2));

// ===== TEMPLATE LITERALS =====
titulo("Template literals");
const producto = "Playera";
const precio = 150;
const cantidad = 3;
mostrar(`Compraste ${cantidad} ${producto}(s) por un total de $${precio * cantidad}`);

/*
NOTA - Lo que aprendiste:
- Usa const por defecto y let cuando necesites reasignar.
- JavaScript convierte tipos automáticamente (coerción): cuidado con + entre texto y números.
- Los template literals (`...${}`) facilitan unir texto con variables.
*/
