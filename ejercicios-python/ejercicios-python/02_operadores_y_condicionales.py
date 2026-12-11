"""
EJERCICIO 2 - Operadores y condicionales

ENUNCIADO:
Usa operadores aritméticos, de comparación y lógicos; resuelve problemas con
if/elif/else, match-case (Python 3.10+) y el operador ternario.
"""


def titulo(texto):
    print(f"\n=== {texto} ===")


# ---------- OPERADORES ARITMÉTICOS ----------
titulo("Operadores aritméticos")
a, b = 17, 5
print("Suma:", a + b)
print("Resta:", a - b)
print("Multiplicación:", a * b)
print("División real:", a / b)
print("División entera (//):", a // b)
print("Residuo (%):", a % b)
print("Potencia (**):", a ** 2)
a += 3          # a = a + 3
print("a tras += 3:", a)

# ---------- COMPARACIÓN Y LÓGICOS ----------
titulo("Comparación y operadores lógicos")
edad, tiene_credencial = 20, True
print("5 == 5.0:", 5 == 5.0)
print("1 < 5 < 10 (encadenada):", 1 < 5 < 10)
print("and:", edad >= 18 and tiene_credencial)
print("or:", edad < 18 or tiene_credencial)
print("not:", not tiene_credencial)
print("'a' in 'casa':", "a" in "casa")
lista1, lista2 = [1, 2], [1, 2]
print("== (igual valor):", lista1 == lista2, "| is (mismo objeto):", lista1 is lista2)

# ---------- IF / ELIF / ELSE ----------
titulo("Ejercicio: clasificar una calificación")


def clasificar(calificacion):
    if calificacion >= 90:
        return "Excelente"
    elif calificacion >= 80:
        return "Notable"
    elif calificacion >= 70:
        return "Aprobado"
    else:
        return "Reprobado"


for c in (95, 85, 72, 50):
    print(f"Calificación {c}: {clasificar(c)}")

titulo("Ejercicio: año bisiesto")


def es_bisiesto(anio):
    return (anio % 4 == 0 and anio % 100 != 0) or anio % 400 == 0


for anio in (1900, 2000, 2024, 2026):
    print(f"{anio}: {'es' if es_bisiesto(anio) else 'no es'} bisiesto")

titulo("Ejercicio: índice de masa corporal (IMC)")


def imc(peso_kg, estatura_m):
    valor = peso_kg / estatura_m ** 2
    if valor < 18.5:
        categoria = "Bajo peso"
    elif valor < 25:
        categoria = "Peso normal"
    elif valor < 30:
        categoria = "Sobrepeso"
    else:
        categoria = "Obesidad"
    return round(valor, 1), categoria


print("70 kg, 1.75 m ->", imc(70, 1.75))
print("95 kg, 1.70 m ->", imc(95, 1.70))

titulo("Ejercicio: descuento según monto de compra")


def total_con_descuento(monto):
    if monto >= 1000:
        descuento = 0.15
    elif monto >= 500:
        descuento = 0.10
    elif monto >= 200:
        descuento = 0.05
    else:
        descuento = 0
    return monto * (1 - descuento)


for monto in (150, 300, 600, 1200):
    print(f"Compra ${monto} -> pagas ${total_con_descuento(monto):.2f}")

titulo("Ejercicio: mayor de tres números (sin usar max)")
x, y, z = 14, 27, 9
mayor = x
if y > mayor:
    mayor = y
if z > mayor:
    mayor = z
print(f"El mayor de {x}, {y}, {z} es {mayor}")

# ---------- TERNARIO ----------
titulo("Operador ternario")
hora = 15
saludo = "Buenos días" if hora < 12 else "Buenas tardes" if hora < 19 else "Buenas noches"
print(saludo)

# ---------- VALORES TRUTHY / FALSY ----------
titulo("Truthy y falsy")
for valor in (0, 1, "", "texto", [], [0], None):
    print(f"{valor!r:>8} -> {'verdadero' if valor else 'falso'}")

# ---------- MATCH-CASE (Python 3.10+) ----------
titulo("match-case (equivalente a switch)")


def nombre_dia(numero):
    match numero:
        case 1:
            return "Lunes"
        case 2:
            return "Martes"
        case 3:
            return "Miércoles"
        case 4:
            return "Jueves"
        case 5:
            return "Viernes"
        case 6 | 7:                    # varios valores con |
            return "Fin de semana"
        case _:                        # caso por defecto
            return "Número inválido"


for n in (1, 5, 7, 9):
    print(f"Día {n}: {nombre_dia(n)}")


titulo("Ejercicio: calculadora con match-case")


def calcular(a, operador, b):
    match operador:
        case "+":
            return a + b
        case "-":
            return a - b
        case "*":
            return a * b
        case "/":
            return a / b if b != 0 else "No se puede dividir entre cero"
        case _:
            return "Operador no válido"


for operacion in ((8, "+", 2), (8, "/", 0), (8, "^", 2)):
    print(operacion, "->", calcular(*operacion))

"""
NOTA:
- En Python no hay llaves: la sangría (4 espacios) define los bloques.
- Usa == para comparar valores e "is" solo para comparar identidad (por ejemplo, con None).
- Valores falsy: 0, "", [], {}, set(), None y False. Todo lo demás es truthy.
"""
