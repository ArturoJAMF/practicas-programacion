"""
EJERCICIO 4 - Funciones

ENUNCIADO:
Crea funciones con parámetros posicionales, por defecto, *args y **kwargs;
usa lambdas, recursividad, funciones anidadas, closures, type hints y docstrings.
"""


def titulo(texto):
    print(f"\n=== {texto} ===")


# ---------- FUNCIONES BÁSICAS ----------
titulo("Definir y llamar funciones")


def sumar(a, b):
    """Devuelve la suma de a y b."""
    return a + b


def saludar(nombre, saludo="Hola"):
    """Parámetro por defecto: si no envías 'saludo', usa 'Hola'."""
    return f"{saludo}, {nombre}!"


print("sumar(2, 3) =", sumar(2, 3))
print(saludar("Arturo"))
print(saludar("Arturo", "Bienvenido"))
print(saludar(saludo="Qué tal", nombre="Ana"))          # argumentos con nombre
print("Docstring:", sumar.__doc__)

# ---------- *ARGS Y **KWARGS ----------
titulo("*args y **kwargs")


def suma_todos(*numeros):
    """*numeros agrupa los argumentos posicionales en una tupla."""
    return sum(numeros)


def mostrar_datos(**datos):
    """**datos agrupa los argumentos con nombre en un diccionario."""
    for clave, valor in datos.items():
        print(f"  {clave} = {valor}")


print("suma_todos(1, 2, 3, 4, 5) =", suma_todos(1, 2, 3, 4, 5))
mostrar_datos(nombre="Arturo", ciudad="Querétaro", edad=22)

lista = [4, 9, 2]
print("Desempaquetar con *:", suma_todos(*lista))
configuracion = {"nombre": "Ana", "saludo": "Buenos días"}
print("Desempaquetar con **:", saludar(**configuracion))

# ---------- RETORNO MÚLTIPLE Y TYPE HINTS ----------
titulo("Retornar varios valores y type hints")


def estadisticas(numeros: list[float]) -> tuple[float, float, float]:
    """Devuelve (mínimo, máximo, promedio). Las anotaciones son solo documentación."""
    return min(numeros), max(numeros), sum(numeros) / len(numeros)


minimo, maximo, promedio = estadisticas([8, 9.5, 7, 10, 6.5])
print(f"Mín: {minimo} | Máx: {maximo} | Promedio: {promedio:.2f}")

# ---------- LAMBDA ----------
titulo("Funciones lambda")
cuadrado = lambda x: x ** 2
print("cuadrado(9) =", cuadrado(9))
productos = [("Playera", 150), ("Taza", 80), ("Sudadera", 350)]
print("Ordenados por precio:", sorted(productos, key=lambda p: p[1]))

# ---------- EJERCICIOS ----------
titulo("Ejercicio: convertir temperaturas")


def celsius_a_fahrenheit(c):
    return c * 9 / 5 + 32


def fahrenheit_a_celsius(f):
    return (f - 32) * 5 / 9


print(f"25 °C = {celsius_a_fahrenheit(25):.1f} °F")
print(f"98.6 °F = {fahrenheit_a_celsius(98.6):.1f} °C")

titulo("Ejercicio: precio con IVA")


def con_iva(precio, iva=0.16):
    return round(precio * (1 + iva), 2)


print("$100 con IVA:", con_iva(100))
print("$250 con IVA 8%:", con_iva(250, iva=0.08))

titulo("Ejercicio: ¿es palíndromo?")


def es_palindromo(texto):
    limpio = "".join(c.lower() for c in texto if c.isalnum())
    return limpio == limpio[::-1]


for frase in ("Anita lava la tina", "Reconocer", "Python"):
    print(f'"{frase}" ->', es_palindromo(frase))

titulo("Ejercicio: ¿es número primo?")


def es_primo(n):
    if n < 2:
        return False
    return all(n % d != 0 for d in range(2, int(n ** 0.5) + 1))


print([n for n in range(1, 30) if es_primo(n)])

titulo("Ejercicio: máximo común divisor (algoritmo de Euclides)")


def mcd(a, b):
    while b:
        a, b = b, a % b
    return a


print("mcd(48, 18) =", mcd(48, 18), "| mcm(4, 6) =", 4 * 6 // mcd(4, 6))

# ---------- RECURSIVIDAD ----------
titulo("Recursividad")


def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)


def fibonacci(n):
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


def suma_digitos(n):
    return n if n < 10 else (n % 10) + suma_digitos(n // 10)


print("factorial(6) =", factorial(6))
print("Fibonacci 0..9:", [fibonacci(i) for i in range(10)])
print("suma_digitos(12345) =", suma_digitos(12345))

titulo("Recursividad con memoización (functools.cache)")
from functools import cache


@cache
def fib_rapido(n):
    return n if n < 2 else fib_rapido(n - 1) + fib_rapido(n - 2)


print("fib_rapido(80) =", fib_rapido(80), "(con la versión simple tardaría años)")

# ---------- ÁMBITO Y CLOSURES ----------
titulo("Ámbito (scope) y closures")


def crear_contador():
    cuenta = 0                       # variable "privada" de la función externa

    def incrementar():
        nonlocal cuenta              # permite modificar la variable de la función externa
        cuenta += 1
        return cuenta

    return incrementar


contador = crear_contador()
contador()
contador()
print("Tercera llamada:", contador())

titulo("Funciones como argumentos (orden superior)")


def aplicar(funcion, valores):
    return [funcion(v) for v in valores]


print("Doblar:", aplicar(lambda x: x * 2, [1, 2, 3]))
print("Cuadrados:", aplicar(cuadrado, [1, 2, 3]))

titulo("Trampa clásica: argumento mutable por defecto")


def agregar_mal(elemento, lista=[]):          # MAL: la lista se comparte entre llamadas
    lista.append(elemento)
    return lista


def agregar_bien(elemento, lista=None):       # BIEN: se crea una lista nueva cada vez
    if lista is None:
        lista = []
    lista.append(elemento)
    return lista


print("Mal:", agregar_mal(1), agregar_mal(2), "(¡se acumuló!)")
print("Bien:", agregar_bien(1), agregar_bien(2))

"""
NOTA:
- Una función sin return devuelve None.
- Nunca uses listas o diccionarios como valor por defecto: usa None y créalos dentro.
- *args recibe posicionales (tupla); **kwargs recibe con nombre (diccionario).
"""
