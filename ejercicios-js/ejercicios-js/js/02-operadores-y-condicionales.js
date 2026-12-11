// ===== OPERADORES ARITMÉTICOS =====
titulo("Operadores aritméticos");
const a = 17, b = 5;
mostrar("Suma:", a + b);
mostrar("Resta:", a - b);
mostrar("Multiplicación:", a * b);
mostrar("División:", a / b);
mostrar("Residuo (módulo):", a % b);
mostrar("Potencia:", a ** 2);

let contador = 0;
contador++;        // +1
contador += 10;    // contador = contador + 10
mostrar("Contador:", contador);

// ===== COMPARACIÓN =====
titulo("Comparación: == vs ===");
mostrar("5 == '5' ->", 5 == "5", "(compara solo el valor)");
mostrar("5 === '5' ->", 5 === "5", "(compara valor Y tipo: úsalo siempre)");
mostrar("5 !== '5' ->", 5 !== "5");
mostrar("10 > 3 ->", 10 > 3);

// ===== LÓGICOS =====
titulo("Operadores lógicos");
const edad = 20, tieneCredencial = true;
mostrar("&& (y):", edad >= 18 && tieneCredencial);
mostrar("|| (o):", edad < 18 || tieneCredencial);
mostrar("! (no):", !tieneCredencial);
mostrar("?? (valor por defecto si es null/undefined):", null ?? "sin dato");

// ===== IF / ELSE =====
titulo("Ejercicio: clasificar una calificación");
function clasificar(calificacion) {
    if (calificacion >= 90) return "Excelente";
    else if (calificacion >= 80) return "Notable";
    else if (calificacion >= 70) return "Aprobado";
    else return "Reprobado";
}
[95, 85, 72, 50].forEach(c => mostrar(`Calificación ${c}: ${clasificar(c)}`));

// ===== EJERCICIO: AÑO BISIESTO =====
titulo("Ejercicio: año bisiesto");
function esBisiesto(anio) {
    return (anio % 4 === 0 && anio % 100 !== 0) || anio % 400 === 0;
}
[1900, 2000, 2024, 2026].forEach(y => mostrar(`${y}: ${esBisiesto(y) ? "es bisiesto" : "no es bisiesto"}`));

// ===== SWITCH =====
titulo("Ejercicio: día de la semana con switch");
function nombreDia(n) {
    switch (n) {
        case 1: return "Lunes";
        case 2: return "Martes";
        case 3: return "Miércoles";
        case 4: return "Jueves";
        case 5: return "Viernes";
        case 6:
        case 7: return "Fin de semana";   // varios case juntos
        default: return "Número inválido";
    }
}
[1, 5, 7, 9].forEach(n => mostrar(`Día ${n}: ${nombreDia(n)}`));

// ===== TERNARIO =====
titulo("Operador ternario");
const hora = 15;
mostrar(hora < 12 ? "Buenos días" : hora < 19 ? "Buenas tardes" : "Buenas noches");

// ===== EJERCICIO: DESCUENTO =====
titulo("Ejercicio: descuento según monto de compra");
function totalConDescuento(monto) {
    let descuento = 0;
    if (monto >= 1000) descuento = 0.15;
    else if (monto >= 500) descuento = 0.10;
    else if (monto >= 200) descuento = 0.05;
    return monto - monto * descuento;
}
[150, 300, 600, 1200].forEach(m => mostrar(`Compra $${m} -> pagas $${totalConDescuento(m)}`));

/*
NOTA:
- Usa === en lugar de == para evitar coerciones inesperadas.
- Valores "falsy": false, 0, "", null, undefined, NaN. Todo lo demás es "truthy".
- En un switch, olvidar el return o break hace que continúe con el siguiente case.
*/
