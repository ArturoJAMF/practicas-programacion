"""
EJERCICIO 6 - Diccionarios

ENUNCIADO:
Crea y modifica diccionarios, recórrelos, anídalos, cuenta frecuencias,
agrupa datos y usa comprensiones de diccionario.
"""
from collections import Counter, defaultdict


def titulo(texto):
    print(f"\n=== {texto} ===")


# ---------- BÁSICOS ----------
titulo("Crear, leer y modificar")
negocio = {
    "nombre": "QroArte",
    "ciudad": "Santiago de Querétaro",
    "activo": True,
    "productos": ["Playera", "Taza"],
    "contacto": {"correo": "info@qroarte.mx", "telefono": "4420000000"},
}
print("Nombre:", negocio["nombre"])
print("Anidado:", negocio["contacto"]["correo"])
print("get con valor por defecto:", negocio.get("direccion", "sin dirección"))
negocio["fundacion"] = 2024                    # agrega o modifica
negocio["activo"] = False
del negocio["contacto"]["telefono"]            # elimina una clave
print("Contacto:", negocio["contacto"])
print("¿Existe 'ciudad'?", "ciudad" in negocio)
print("pop devuelve y elimina:", negocio.pop("fundacion"))

try:
    negocio["clave_inexistente"]
except KeyError as error:
    print("KeyError al usar [] con clave inexistente:", error)

# ---------- RECORRER ----------
titulo("Recorrer: keys, values, items")
producto = {"nombre": "Playera", "precio": 150, "talla": "M"}
print("keys:", list(producto.keys()))
print("values:", list(producto.values()))
for clave, valor in producto.items():
    print(f"  {clave} => {valor}")

titulo("Combinar diccionarios")
base = {"a": 1, "b": 2}
extra = {"b": 99, "c": 3}
print("Operador |:", base | extra, "(el segundo gana en claves repetidas)")
base.update(extra)
print("update:", base)
print("Con ** :", {**producto, "precio": 175, "oferta": True})

# ---------- COMPRENSIONES ----------
titulo("Comprensiones de diccionario")
print("Cuadrados:", {n: n ** 2 for n in range(1, 6)})
precios = {"Playera": 150, "Taza": 80, "Gorra": 120}
print("Con 10% de aumento:", {k: round(v * 1.1, 2) for k, v in precios.items()})
print("Solo los de más de $100:", {k: v for k, v in precios.items() if v > 100})
print("Invertido (valor -> clave):", {v: k for k, v in precios.items()})

titulo("Crear un diccionario desde dos listas")
nombres = ["Ana", "Luis", "Marta"]
edades = [21, 25, 23]
print(dict(zip(nombres, edades)))

# ---------- EJERCICIOS ----------
titulo("Ejercicio: contar la frecuencia de palabras")
frase = "el perro y el gato y el pez"
frecuencia = {}
for palabra in frase.split():
    frecuencia[palabra] = frecuencia.get(palabra, 0) + 1
print("Con get():", frecuencia)
print("Con Counter:", Counter(frase.split()))
print("Las 2 más comunes:", Counter(frase.split()).most_common(2))

titulo("Ejercicio: contar letras de un texto")
print(dict(Counter("programacion").most_common(4)))

titulo("Ejercicio: agrupar productos por categoría")
productos = [
    {"nombre": "Playera", "categoria": "Ropa"},
    {"nombre": "Taza", "categoria": "Hogar"},
    {"nombre": "Gorra", "categoria": "Ropa"},
    {"nombre": "Termo", "categoria": "Hogar"},
    {"nombre": "Llavero", "categoria": "Accesorios"},
]
grupos = defaultdict(list)                     # crea la lista automáticamente
for p in productos:
    grupos[p["categoria"]].append(p["nombre"])
print(dict(grupos))

titulo("Ejercicio: promedio por alumno")
alumnos = {
    "Ana": [9, 8, 10],
    "Luis": [6, 7, 5],
    "Marta": [10, 9, 9],
}
promedios = {nombre: round(sum(notas) / len(notas), 1) for nombre, notas in alumnos.items()}
print("Promedios:", promedios)
print("Aprobados:", [n for n, p in promedios.items() if p >= 7])
mejor = max(promedios, key=promedios.get)
print(f"Mejor promedio: {mejor} ({promedios[mejor]})")

titulo("Ejercicio: ordenar un diccionario por valor")
ventas = {"Playera": 30, "Taza": 12, "Gorra": 25, "Sudadera": 8}
print(dict(sorted(ventas.items(), key=lambda par: par[1], reverse=True)))

titulo("Ejercicio: agenda de contactos (buscar y actualizar)")
agenda = {"Ana": "442-111-1111", "Luis": "442-222-2222"}
agenda["Marta"] = "442-333-3333"
agenda["Ana"] = "442-999-9999"
for nombre, telefono in sorted(agenda.items()):
    print(f"{nombre:<6} {telefono}")
buscado = "Pedro"
print(f"¿{buscado}?", agenda.get(buscado, "no está en la agenda"))

titulo("Ejercicio: copia superficial vs profunda")
import copy
original = {"a": 1, "interno": {"b": 2}}
superficial = original.copy()
profunda = copy.deepcopy(original)
superficial["interno"]["b"] = 99
print("Original tras modificar la copia superficial:", original, "(cambió)")
profunda["interno"]["b"] = 500
print("Original tras modificar la copia profunda:", original, "(no cambia)")

"""
NOTA:
- Usa .get(clave, valor_por_defecto) para evitar KeyError.
- Counter y defaultdict (módulo collections) simplifican contar y agrupar.
- Las claves deben ser inmutables (str, int, tuple), nunca listas.
"""
