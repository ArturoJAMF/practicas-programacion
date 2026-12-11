"""
EJERCICIO 3 - Bucles

ENUNCIADO:
Resuelve problemas con for, while, range, enumerate, zip, break, continue
y la cláusula else de los bucles: tablas, factorial, Fibonacci y números primos.
"""


def titulo(texto):
    print(f"\n=== {texto} ===")


# ---------- FOR Y RANGE ----------
titulo("for con range: tabla del 7")
for i in range(1, 11):                 # range(inicio, fin_exclusivo, paso)
    print(f"7 x {i:2d} = {7 * i:3d}")

titulo("range con paso: pares del 0 al 20 y cuenta regresiva")
print(list(range(0, 21, 2)))
print(list(range(10, 0, -1)))

titulo("Suma de los primeros 100 números")
suma = 0
for i in range(1, 101):
    suma += i
print("Suma 1..100 =", suma, "| con sum():", sum(range(1, 101)))

# ---------- RECORRER SECUENCIAS ----------
titulo("Recorrer listas: for, enumerate y zip")
frutas = ["manzana", "pera", "uva"]
precios = [25, 30, 40]
for fruta in frutas:
    print("Fruta:", fruta)
for indice, fruta in enumerate(frutas, start=1):
    print(f"{indice}. {fruta}")
for fruta, precio in zip(frutas, precios):
    print(f"{fruta}: ${precio}")

titulo("Recorrer cadenas y diccionarios")
for letra in "Hola":
    print(letra, end=" ")
print()
alumno = {"nombre": "Ana", "edad": 21, "carrera": "ISC"}
for clave, valor in alumno.items():
    print(f"{clave}: {valor}")

# ---------- WHILE ----------
titulo("while: dividir entre 2 hasta llegar a 1")
n, pasos = 100, 0
while n > 1:
    n /= 2
    pasos += 1
print("Pasos necesarios:", pasos)

titulo("while True con break (simulación de menú)")
opciones_simuladas = iter(["a", "b", "salir"])   # simula lo que escribiría el usuario
while True:
    opcion = next(opciones_simuladas)
    if opcion == "salir":
        print("Saliendo...")
        break
    print("Elegiste la opción", opcion)

# ---------- BREAK, CONTINUE Y ELSE ----------
titulo("continue y break")
for i in range(1, 11):
    if i % 2 == 0:
        continue          # salta los pares
    if i > 7:
        break             # termina el bucle
    print("Impar:", i)

titulo("for...else: el else se ejecuta si NO hubo break")
for numero in (4, 6, 9):
    if numero % 2 == 1:
        print("Primer impar encontrado:", numero)
        break
else:
    print("No había impares")

# ---------- EJERCICIOS ----------
titulo("Ejercicio: factorial")


def factorial(n):
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado


print("5! =", factorial(5), "| 10! =", factorial(10), "| 20! =", factorial(20))

titulo("Ejercicio: Fibonacci (10 términos)")
fib = [0, 1]
while len(fib) < 10:
    fib.append(fib[-1] + fib[-2])
print(fib)

titulo("Ejercicio: números primos del 1 al 50")
primos = []
for num in range(2, 51):
    for divisor in range(2, int(num ** 0.5) + 1):
        if num % divisor == 0:
            break
    else:                      # solo llega aquí si el for terminó sin break
        primos.append(num)
print(primos)

titulo("Ejercicio: pirámide de asteriscos")
for fila in range(1, 6):
    print(" " * (5 - fila) + "*" * (2 * fila - 1))

titulo("Ejercicio: FizzBuzz del 1 al 15")
for i in range(1, 16):
    if i % 15 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)

titulo("Ejercicio: suma de los dígitos de un número")
numero, suma_digitos = 98765, 0
while numero > 0:
    suma_digitos += numero % 10
    numero //= 10
print("Suma de dígitos de 98765 =", suma_digitos)

titulo("Ejercicio: tabla de multiplicar completa (anidados)")
for fila in range(1, 6):
    print(" ".join(f"{fila * col:3d}" for col in range(1, 6)))

titulo("Ejercicio: secuencia de Collatz desde 6")
n, secuencia = 6, [6]
while n != 1:
    n = n // 2 if n % 2 == 0 else 3 * n + 1
    secuencia.append(n)
print(secuencia)

"""
NOTA:
- range(a, b) NO incluye b.
- enumerate da (índice, valor); zip recorre varias secuencias en paralelo.
- El else de un for/while se ejecuta solo si el bucle terminó sin usar break.
- Evita bucles infinitos: asegúrate de que la condición del while cambie.
"""
