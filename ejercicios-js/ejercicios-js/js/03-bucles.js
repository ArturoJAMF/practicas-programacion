// ===== FOR =====
titulo("for: tabla de multiplicar del 7");
for (let i = 1; i <= 10; i++) {
    mostrar(`7 x ${i} = ${7 * i}`);
}

// ===== SUMA Y PROMEDIO =====
titulo("for: suma de los primeros 100 números");
let suma = 0;
for (let i = 1; i <= 100; i++) suma += i;
mostrar("Suma 1..100 =", suma);

// ===== WHILE =====
titulo("while: dividir entre 2 hasta llegar a 1");
let n = 100, pasos = 0;
while (n > 1) {
    n = n / 2;
    pasos++;
}
mostrar("Pasos necesarios:", pasos);

// ===== DO...WHILE =====
titulo("do...while: se ejecuta al menos una vez");
let intento = 10;
do {
    mostrar("Intento:", intento);
    intento++;
} while (intento < 10);   // la condición es falsa, pero se ejecutó una vez

// ===== FOR...OF =====
titulo("for...of: recorrer un arreglo");
const frutas = ["manzana", "pera", "uva"];
for (const fruta of frutas) mostrar("Fruta:", fruta);

// ===== FOR...IN =====
titulo("for...in: recorrer propiedades de un objeto");
const alumno = { nombre: "Ana", edad: 21, carrera: "ISC" };
for (const clave in alumno) mostrar(`${clave}: ${alumno[clave]}`);

// ===== BREAK Y CONTINUE =====
titulo("break y continue");
for (let i = 1; i <= 10; i++) {
    if (i % 2 === 0) continue;   // salta los pares
    if (i > 7) break;            // termina el bucle
    mostrar("Impar:", i);
}

// ===== EJERCICIO: FACTORIAL =====
titulo("Ejercicio: factorial");
function factorial(num) {
    let resultado = 1;
    for (let i = 2; i <= num; i++) resultado *= i;
    return resultado;
}
mostrar("5! =", factorial(5));
mostrar("10! =", factorial(10));

// ===== EJERCICIO: FIBONACCI =====
titulo("Ejercicio: serie de Fibonacci (10 términos)");
const fib = [0, 1];
for (let i = 2; i < 10; i++) fib.push(fib[i - 1] + fib[i - 2]);
mostrar(fib.join(", "));

// ===== EJERCICIO: NÚMEROS PRIMOS =====
titulo("Ejercicio: primos del 1 al 50");
const primos = [];
for (let num = 2; num <= 50; num++) {
    let esPrimo = true;
    for (let d = 2; d <= Math.sqrt(num); d++) {
        if (num % d === 0) { esPrimo = false; break; }
    }
    if (esPrimo) primos.push(num);
}
mostrar(primos.join(", "));

// ===== EJERCICIO: PIRÁMIDE =====
titulo("Ejercicio: pirámide de asteriscos");
for (let fila = 1; fila <= 5; fila++) {
    mostrar(" ".repeat(5 - fila) + "*".repeat(fila * 2 - 1));
}

// ===== EJERCICIO: FIZZBUZZ =====
titulo("Ejercicio clásico: FizzBuzz (1 al 15)");
for (let i = 1; i <= 15; i++) {
    if (i % 15 === 0) mostrar("FizzBuzz");
    else if (i % 3 === 0) mostrar("Fizz");
    else if (i % 5 === 0) mostrar("Buzz");
    else mostrar(i);
}

/*
NOTA:
- for: cuando sabes cuántas veces repetir. while: cuando depende de una condición.
- for...of recorre VALORES (arreglos); for...in recorre CLAVES (objetos).
- Cuidado con los bucles infinitos: asegúrate de que la condición cambie.
*/
