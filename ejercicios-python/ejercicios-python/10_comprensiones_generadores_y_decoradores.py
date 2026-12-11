"""
EJERCICIO 10 - Python funcional y avanzado

ENUNCIADO:
Usa comprensiones, map/filter/reduce, generadores, iteradores, decoradores,
administradores de contexto, desempaquetado avanzado y el módulo itertools.
"""
import functools
import itertools
import time
from contextlib import contextmanager


def titulo(texto):
    print(f"\n=== {texto} ===")


# ---------- COMPRENSIONES ----------
titulo("Comprensiones de lista, conjunto y diccionario")
print("Cuadrados de impares:", [x ** 2 for x in range(10) if x % 2])
print("Conjunto de longitudes:", {len(p) for p in ["sol", "luna", "mar", "tierra"]})
print("Diccionario palabra -> longitud:", {p: len(p) for p in ["sol", "luna", "mar"]})
print("Producto cartesiano:", [(a, b) for a in "AB" for b in (1, 2)])
print("Condicional en el valor:", ["par" if n % 2 == 0 else "impar" for n in range(5)])

# ---------- MAP, FILTER, REDUCE ----------
titulo("map, filter, reduce, sorted, any, all")
numeros = [1, 2, 3, 4, 5, 6]
print("map:", list(map(lambda x: x * 10, numeros)))
print("filter:", list(filter(lambda x: x > 3, numeros)))
print("reduce (producto):", functools.reduce(lambda acc, x: acc * x, numeros))
print("any(x > 5):", any(x > 5 for x in numeros), "| all(x > 0):", all(x > 0 for x in numeros))
print("sum de cuadrados:", sum(x ** 2 for x in numeros))

# ---------- GENERADORES ----------
titulo("Generadores: producen valores bajo demanda (yield)")


def cuenta_regresiva(n):
    while n > 0:
        yield n                              # pausa y entrega un valor
        n -= 1
    yield "¡Despegue!"


print(list(cuenta_regresiva(5)))


def fibonacci():
    a, b = 0, 1
    while True:                              # secuencia infinita: no consume memoria
        yield a
        a, b = b, a + b


print("Primeros 10 Fibonacci:", list(itertools.islice(fibonacci(), 10)))

gen = (x ** 2 for x in range(1, 1_000_001))  # expresión generadora: no crea la lista completa
print("Suma de cuadrados hasta 1,000,000 sin lista:", sum(gen))

titulo("Ejercicio: generador de números primos")


def primos():
    encontrados = []
    candidato = 2
    while True:
        if all(candidato % p for p in encontrados if p * p <= candidato):
            encontrados.append(candidato)
            yield candidato
        candidato += 1


print(list(itertools.islice(primos(), 12)))

titulo("Iteradores")
iterador = iter(["a", "b", "c"])
print(next(iterador), next(iterador), next(iterador))
try:
    next(iterador)
except StopIteration:
    print("StopIteration: el iterador se agotó")

# ---------- DECORADORES ----------
titulo("Decoradores: modificar funciones sin tocarlas")


def cronometrar(funcion):
    @functools.wraps(funcion)                # conserva el nombre y docstring originales
    def envoltura(*args, **kwargs):
        inicio = time.perf_counter()
        resultado = funcion(*args, **kwargs)
        duracion = (time.perf_counter() - inicio) * 1000
        print(f"  [{funcion.__name__}] tardó {duracion:.2f} ms")
        return resultado
    return envoltura


@cronometrar
def suma_grande(n):
    """Suma los primeros n números."""
    return sum(range(n))


print("Resultado:", suma_grande(1_000_000))
print("Nombre conservado:", suma_grande.__name__)


def repetir(veces):                          # decorador con parámetros
    def decorador(funcion):
        @functools.wraps(funcion)
        def envoltura(*args, **kwargs):
            for _ in range(veces):
                resultado = funcion(*args, **kwargs)
            return resultado
        return envoltura
    return decorador


@repetir(3)
def saludar(nombre):
    print(f"  Hola, {nombre}")


saludar("Arturo")


def validar_positivos(funcion):
    @functools.wraps(funcion)
    def envoltura(*args):
        if any(a < 0 for a in args):
            raise ValueError("Solo se permiten números positivos")
        return funcion(*args)
    return envoltura


@validar_positivos
def raiz(x):
    return x ** 0.5


print("raiz(16) =", raiz(16))
try:
    raiz(-4)
except ValueError as error:
    print("Error:", error)

# ---------- ADMINISTRADORES DE CONTEXTO ----------
titulo("Administradores de contexto (with)")


@contextmanager
def medir(nombre):
    inicio = time.perf_counter()
    print(f"  Inicia: {nombre}")
    try:
        yield
    finally:
        print(f"  Termina: {nombre} ({(time.perf_counter() - inicio) * 1000:.1f} ms)")


with medir("cálculo pesado"):
    sum(i * i for i in range(500_000))

# ---------- ITERTOOLS ----------
titulo("itertools")
print("Permutaciones de ABC:", ["".join(p) for p in itertools.permutations("ABC")])
print("Combinaciones de 2:", list(itertools.combinations([1, 2, 3, 4], 2)))
print("Producto (dados):", len(list(itertools.product(range(1, 7), repeat=2))), "combinaciones")
print("chain:", list(itertools.chain([1, 2], [3, 4], [5])))
print("accumulate:", list(itertools.accumulate([1, 2, 3, 4, 5])))
print("groupby:")
palabras = sorted(["manzana", "mora", "pera", "piña", "uva"], key=lambda p: p[0])
for letra, grupo in itertools.groupby(palabras, key=lambda p: p[0]):
    print(f"  {letra}: {list(grupo)}")

# ---------- DESEMPAQUETADO ----------
titulo("Desempaquetado avanzado")
primero, *medio, ultimo = [1, 2, 3, 4, 5]
print(primero, medio, ultimo)
a = [1, 2]
b = [3, 4]
print("Combinar con *:", [*a, *b, 5])
print("Operador walrus (:=):", [y for x in range(6) if (y := x * x) > 5])

# ---------- EJERCICIO FINAL ----------
titulo("Ejercicio: pipeline de datos de ventas")
ventas = [
    ("Playera", 3, 150), ("Taza", 5, 80), ("Gorra", 2, 120),
    ("Playera", 2, 150), ("Taza", 1, 80), ("Sudadera", 1, 350),
]
totales = {}
for producto, cantidad, precio in ventas:
    totales[producto] = totales.get(producto, 0) + cantidad * precio
ranking = sorted(totales.items(), key=lambda par: par[1], reverse=True)
for posicion, (producto, total) in enumerate(ranking, start=1):
    print(f"{posicion}. {producto:<9} ${total:>6,.2f}")

"""
NOTA:
- Un generador calcula cada valor cuando se pide: ideal para datos grandes o infinitos.
- Un decorador es una función que recibe otra función y devuelve una versión mejorada.
- "with" garantiza que se libere un recurso (archivo, conexión) aunque ocurra un error.
"""
