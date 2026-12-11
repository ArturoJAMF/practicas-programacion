// ===== DECLARACIÓN, EXPRESIÓN Y FLECHA =====
titulo("Tres formas de crear funciones");

function sumar(a, b) { return a + b; }                 // declarada (se "eleva": hoisting)
const restar = function (a, b) { return a - b; };      // expresión de función
const multiplicar = (a, b) => a * b;                   // flecha (retorno implícito)
const cuadrado = x => x ** 2;                          // un parámetro: sin paréntesis

mostrar("sumar(2,3) =", sumar(2, 3));
mostrar("restar(10,4) =", restar(10, 4));
mostrar("multiplicar(6,7) =", multiplicar(6, 7));
mostrar("cuadrado(9) =", cuadrado(9));

// ===== PARÁMETROS POR DEFECTO =====
titulo("Parámetros por defecto");
function saludar(nombre = "invitado", saludo = "Hola") {
    return `${saludo}, ${nombre}!`;
}
mostrar(saludar());
mostrar(saludar("Arturo"));
mostrar(saludar("Arturo", "Bienvenido"));

// ===== REST Y SPREAD =====
titulo("Parámetros rest (...) y spread");
function sumaTodos(...numeros) {                       // agrupa todos los argumentos en un arreglo
    return numeros.reduce((acc, n) => acc + n, 0);
}
mostrar("sumaTodos(1,2,3,4,5) =", sumaTodos(1, 2, 3, 4, 5));
const lista = [4, 9, 2];
mostrar("Math.max(...lista) =", Math.max(...lista));   // spread: expande el arreglo

// ===== FUNCIONES COMO VALORES =====
titulo("Funciones de orden superior");
function aplicar(numeros, operacion) {
    return numeros.map(operacion);
}
mostrar("Doblar:", aplicar([1, 2, 3], n => n * 2));
mostrar("Cuadrados:", aplicar([1, 2, 3], cuadrado));

// ===== EJERCICIO: CONVERSIÓN DE TEMPERATURA =====
titulo("Ejercicio: convertir temperaturas");
const cAF = c => c * 9 / 5 + 32;
const fAC = f => (f - 32) * 5 / 9;
mostrar("25°C =", cAF(25), "°F");
mostrar("98.6°F =", fAC(98.6).toFixed(1), "°C");

// ===== EJERCICIO: CALCULAR IVA =====
titulo("Ejercicio: precio con IVA (16%)");
const conIVA = (precio, iva = 0.16) => +(precio * (1 + iva)).toFixed(2);
mostrar("$100 con IVA =", conIVA(100));
mostrar("$250 con IVA 8% =", conIVA(250, 0.08));

// ===== EJERCICIO: PALÍNDROMO =====
titulo("Ejercicio: ¿es palíndromo?");
function esPalindromo(texto) {
    const limpio = texto.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[^a-z0-9]/g, "");
    return limpio === limpio.split("").reverse().join("");
}
["Anita lava la tina", "Reconocer", "JavaScript"].forEach(t => mostrar(`"${t}" ->`, esPalindromo(t)));

// ===== RECURSIVIDAD =====
titulo("Recursividad: factorial y suma de dígitos");
const factorial = n => n <= 1 ? 1 : n * factorial(n - 1);
const sumaDigitos = n => n < 10 ? n : (n % 10) + sumaDigitos(Math.floor(n / 10));
mostrar("factorial(6) =", factorial(6));
mostrar("sumaDigitos(12345) =", sumaDigitos(12345));

// ===== CLOSURES =====
titulo("Closures: contador con memoria privada");
function crearContador() {
    let cuenta = 0;                        // variable privada
    return {
        incrementar: () => ++cuenta,
        reiniciar: () => (cuenta = 0),
        valor: () => cuenta
    };
}
const c1 = crearContador();
c1.incrementar(); c1.incrementar(); c1.incrementar();
mostrar("Valor del contador:", c1.valor());
c1.reiniciar();
mostrar("Después de reiniciar:", c1.valor());

// ===== IIFE =====
titulo("IIFE: función que se ejecuta sola");
(function () { mostrar("Me ejecuté inmediatamente"); })();

/*
NOTA:
- Las funciones flecha son ideales para callbacks cortos.
- Una función sin return devuelve undefined.
- Un closure es una función que "recuerda" las variables del lugar donde fue creada.
*/
