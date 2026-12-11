"""
EJERCICIO 7 - Cadenas de texto

ENUNCIADO:
Practica los métodos de str, el slicing, el formato de texto y resuelve
ejercicios clásicos: palíndromos, vocales, cifrado César, anagramas y más.
"""
import re
import unicodedata


def titulo(texto):
    print(f"\n=== {texto} ===")


# ---------- MÉTODOS BÁSICOS ----------
titulo("Métodos de cadenas")
frase = "  Querétaro es Patrimonio de la Humanidad  "
t = frase.strip()
print("len:", len(frase), "| strip:", f"[{t}]")
print("upper:", t.upper())
print("lower:", t.lower())
print("title:", "juan arturo ferrusca".title())
print("capitalize:", "hola mundo".capitalize())
print("swapcase:", "Hola".swapcase())
print("find('es'):", t.find("es"), "| find('xyz'):", t.find("xyz"), "(-1 si no existe)")
print("count('a'):", t.count("a"))
print("startswith('Que'):", t.startswith("Que"), "| endswith('dad'):", t.endswith("dad"))
print("replace:", t.replace("Patrimonio", "Orgullo"))
print("split:", t.split())
print("join:", "-".join(["a", "b", "c"]))
print("zfill:", "7".zfill(3), "| ljust:", "7".ljust(3, "*") + "|", "| rjust:", "7".rjust(3, "*"))
print("isdigit:", "123".isdigit(), "| isalpha:", "abc".isalpha(), "| isalnum:", "abc123".isalnum())

# ---------- INDEXADO Y SLICING ----------
titulo("Indexado y slicing")
palabra = "Programación"
print("Primera letra:", palabra[0], "| última:", palabra[-1])
print("palabra[0:5] =", palabra[0:5])
print("palabra[3:]  =", palabra[3:])
print("palabra[::-1] =", palabra[::-1], "(invertida)")
print("palabra[::2]  =", palabra[::2])
try:
    palabra[0] = "p"
except TypeError as error:
    print("Las cadenas son inmutables:", error)

# ---------- FORMATO ----------
titulo("Formato de texto")
nombre, precio = "Playera", 1234.5
print(f"{nombre:>12} | ${precio:>10,.2f}")
print("Multilínea:\n" + """Línea 1
Línea 2""")
print("Cadena cruda (raw):", r"C:\nueva\carpeta")
print("Repetir:", "=" * 20)
print("Escapes:", "Tab\taquí", "| Comillas: \"dobles\"")

# ---------- EJERCICIOS ----------
titulo("Ejercicio: capitalizar cada palabra")
print(" ".join(p.capitalize() for p in "juan ARTURO ferrusca moreno".split()))

titulo("Ejercicio: contar vocales y consonantes")


def contar_vocales_consonantes(texto):
    vocales = consonantes = 0
    for c in texto.lower():
        if c in "aeiouáéíóú":
            vocales += 1
        elif c.isalpha():
            consonantes += 1
    return vocales, consonantes


print("'Santa Cruz de los Milagros' ->", contar_vocales_consonantes("Santa Cruz de los Milagros"))

titulo("Ejercicio: quitar acentos")


def quitar_acentos(texto):
    normalizado = unicodedata.normalize("NFD", texto)
    return "".join(c for c in normalizado if unicodedata.category(c) != "Mn")


print(quitar_acentos("Querétaro, México: canción y piñata"))

titulo("Ejercicio: palíndromo")


def es_palindromo(texto):
    limpio = "".join(c for c in quitar_acentos(texto.lower()) if c.isalnum())
    return limpio == limpio[::-1]


for t in ("Anita lava la tina", "Dábale arroz a la zorra el abad", "Python"):
    print(f'"{t}" ->', es_palindromo(t))

titulo("Ejercicio: anagramas")


def son_anagramas(a, b):
    return sorted(a.lower().replace(" ", "")) == sorted(b.lower().replace(" ", ""))


print("roma / amor:", son_anagramas("roma", "amor"))
print("python / typhon:", son_anagramas("python", "typhon"))
print("casa / saco:", son_anagramas("casa", "saco"))

titulo("Ejercicio: cifrado César")


def cesar(texto, desplazamiento):
    resultado = []
    for c in texto:
        if c.isalpha() and c.isascii():
            base = ord("A") if c.isupper() else ord("a")
            resultado.append(chr((ord(c) - base + desplazamiento) % 26 + base))
        else:
            resultado.append(c)
    return "".join(resultado)


cifrado = cesar("Hola Mundo", 3)
print("Cifrado:", cifrado, "| Descifrado:", cesar(cifrado, -3))

titulo("Ejercicio: contar palabras y la más larga")
parrafo = "Python es un lenguaje versátil, poderoso y fácil de aprender"
palabras = re.findall(r"\w+", parrafo)
print("Número de palabras:", len(palabras))
print("La más larga:", max(palabras, key=len))

titulo("Ejercicio: letra que más se repite")
texto = "programacion"
mas_comun = max(set(texto), key=texto.count)
print(f"'{mas_comun}' aparece {texto.count(mas_comun)} veces")

titulo("Ejercicio: generar un slug para URL")


def slug(texto):
    limpio = quitar_acentos(texto.lower())
    return re.sub(r"[^a-z0-9]+", "-", limpio).strip("-")


print(slug("¡Playera Querétaro 2026 – Edición Especial!"))

titulo("Ejercicio: validar correo y teléfono con expresiones regulares")
patron_correo = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]{2,}$")
for correo in ("arturo@correo.com", "arturo@", "a b@c.com"):
    print(f"{correo!r:>22} ->", bool(patron_correo.match(correo)))
patron_tel = re.compile(r"^\d{10}$")
for tel in ("4421234567", "442-123", "44212345678"):
    print(f"{tel!r:>16} ->", bool(patron_tel.match(tel)))

titulo("Ejercicio: extraer números de un texto")
print(re.findall(r"\d+", "Compré 3 playeras de $150 y 2 tazas de $80"))

titulo("Ejercicio: enmascarar un número de tarjeta")
tarjeta = "4111111111111111"
print("*" * 12 + tarjeta[-4:])

titulo("Ejercicio: comprimir texto (aaabb -> a3b2)")


def comprimir(texto):
    if not texto:
        return ""
    resultado, contador = [], 1
    for anterior, actual in zip(texto, texto[1:]):
        if actual == anterior:
            contador += 1
        else:
            resultado.append(f"{anterior}{contador}")
            contador = 1
    resultado.append(f"{texto[-1]}{contador}")
    return "".join(resultado)


print(comprimir("aaabbcccd"))

"""
NOTA:
- Las cadenas son inmutables: los métodos devuelven una cadena NUEVA.
- Usa "".join(lista) para unir muchos fragmentos (es más eficiente que +=).
- re (expresiones regulares) sirve para validar y extraer patrones de texto.
"""
