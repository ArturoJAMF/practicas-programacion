"""
EJERCICIO 5 - Listas, tuplas y conjuntos

ENUNCIADO:
Manipula listas (métodos, slicing, ordenamiento), tuplas inmutables
y conjuntos (operaciones de teoría de conjuntos).
"""


def titulo(texto):
    print(f"\n=== {texto} ===")


# ---------- LISTAS ----------
titulo("Listas: crear y modificar")
colores = ["rojo", "verde", "azul"]
colores.append("amarillo")            # agrega al final
colores.insert(0, "negro")            # inserta en una posición
print("Lista:", colores, "| longitud:", len(colores))
print("pop() quita el último:", colores.pop())
colores.remove("verde")               # quita por valor
print("Tras remove:", colores)
print("index('azul') =", colores.index("azul"), "| 'rojo' in colores:", "rojo" in colores)
colores.extend(["blanco", "gris"])    # agrega varios
print("Tras extend:", colores)

titulo("Indexado y slicing")
nums = [10, 20, 30, 40, 50, 60]
print("Primero:", nums[0], "| último:", nums[-1], "| penúltimo:", nums[-2])
print("nums[1:4]  =", nums[1:4])
print("nums[:3]   =", nums[:3])
print("nums[3:]   =", nums[3:])
print("nums[::2]  =", nums[::2], "(de 2 en 2)")
print("nums[::-1] =", nums[::-1], "(invertida)")

titulo("Copiar listas: referencia vs copia")
original = [1, 2, 3]
referencia = original           # ambas variables apuntan a la MISMA lista
copia = original.copy()         # copia independiente
referencia.append(99)
print("original:", original, "(se modificó)")
print("copia:", copia, "(no cambió)")

titulo("Ordenar")
numeros = [10, 9, 1, 100, 25]
print("sorted (devuelve nueva):", sorted(numeros), "| original:", numeros)
numeros.sort(reverse=True)      # modifica la lista original
print("sort(reverse=True):", numeros)
palabras = ["pera", "Manzana", "uva", "kiwi"]
print("Por longitud:", sorted(palabras, key=len))
print("Sin importar mayúsculas:", sorted(palabras, key=str.lower))

titulo("Funciones útiles: sum, min, max, len, reversed")
calificaciones = [8, 9.5, 7, 10, 6.5]
print(f"Suma: {sum(calificaciones)} | Mín: {min(calificaciones)} | Máx: {max(calificaciones)}")
print(f"Promedio: {sum(calificaciones) / len(calificaciones):.2f}")

titulo("Comprensiones de lista")
print("Cuadrados:", [x ** 2 for x in range(1, 8)])
print("Pares:", [x for x in range(20) if x % 2 == 0])
print("Mayúsculas:", [p.upper() for p in ["a", "b", "c"]])
print("Tabla (anidada):", [[i * j for j in range(1, 4)] for i in range(1, 4)])

titulo("Listas de diccionarios (como una tabla)")
productos = [
    {"nombre": "Playera", "precio": 150, "stock": 10},
    {"nombre": "Taza", "precio": 80, "stock": 0},
    {"nombre": "Gorra", "precio": 120, "stock": 5},
    {"nombre": "Sudadera", "precio": 350, "stock": 3},
]
print("Nombres:", [p["nombre"] for p in productos])
print("Con stock:", [p["nombre"] for p in productos if p["stock"] > 0])
print("Más baratos primero:", [p["nombre"] for p in sorted(productos, key=lambda p: p["precio"])])
print("Valor del inventario:", sum(p["precio"] * p["stock"] for p in productos))
mas_caro = max(productos, key=lambda p: p["precio"])
print("Más caro:", mas_caro["nombre"])

# ---------- TUPLAS ----------
titulo("Tuplas: inmutables")
punto = (4, 7)
print("Punto:", punto, "| x =", punto[0])
x, y = punto                                  # desempaquetado
print("Desempaquetado: x =", x, ", y =", y)
try:
    punto[0] = 10
except TypeError as error:
    print("Error esperado:", error)
unitaria = (5,)                               # la coma hace la tupla
print("Tupla de un elemento:", unitaria, type(unitaria).__name__)
primero, *medio, ultimo = (1, 2, 3, 4, 5)
print("Desempaquetado con *:", primero, medio, ultimo)

# ---------- CONJUNTOS ----------
titulo("Conjuntos: sin duplicados y sin orden")
print("Quitar duplicados:", set([1, 2, 2, 3, 3, 3]))
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print("Unión (a | b):", a | b)
print("Intersección (a & b):", a & b)
print("Diferencia (a - b):", a - b)
print("Diferencia simétrica (a ^ b):", a ^ b)
print("¿{1,2} es subconjunto de a?", {1, 2} <= a)
a.add(10)
a.discard(1)
print("Tras add(10) y discard(1):", a)

titulo("Ejercicio: eliminar duplicados conservando el orden")
datos = [3, 1, 3, 2, 1, 5, 2]
print(list(dict.fromkeys(datos)))

titulo("Ejercicio: elementos comunes entre dos listas")
curso_a = ["Ana", "Luis", "Marta", "Pedro"]
curso_b = ["Marta", "Sofía", "Pedro", "Juan"]
print("En ambos cursos:", sorted(set(curso_a) & set(curso_b)))
print("Solo en A:", sorted(set(curso_a) - set(curso_b)))

titulo("Ejercicio: segundo número más grande")
valores = [12, 45, 7, 45, 33, 2]
print(sorted(set(valores))[-2])

titulo("Ejercicio: rotar una lista 2 posiciones")
lista = [1, 2, 3, 4, 5]
print(lista[2:] + lista[:2])

titulo("Ejercicio: aplanar una lista de listas")
anidada = [[1, 2], [3, 4], [5]]
print([elemento for sublista in anidada for elemento in sublista])

titulo("Ejercicio: separar pares e impares")
numeros = list(range(1, 11))
pares = [n for n in numeros if n % 2 == 0]
impares = [n for n in numeros if n % 2 != 0]
print("Pares:", pares, "| Impares:", impares)

"""
NOTA:
- Lista = mutable y ordenada; tupla = inmutable y ordenada; conjunto = mutable, sin orden ni duplicados.
- 'b = a' NO copia una lista: usa a.copy() o a[:] para crear una copia.
- sorted() devuelve una lista nueva; .sort() modifica la original y devuelve None.
"""
