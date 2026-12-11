"""
EJERCICIO 11 - Biblioteca estándar de Python

ENUNCIADO:
Explora los módulos más útiles que ya vienen con Python: math, random,
datetime, collections, statistics, re, os/pathlib, sys y argparse.
"""
import math
import random
import re
import statistics
import sys
from collections import Counter, defaultdict, deque, namedtuple
from datetime import date, datetime, timedelta
from pathlib import Path


def titulo(texto):
    print(f"\n=== {texto} ===")


# ---------- MATH ----------
titulo("math")
print("sqrt(144) =", math.sqrt(144), "| pow(2, 10) =", math.pow(2, 10))
print("ceil(4.1) =", math.ceil(4.1), "| floor(4.9) =", math.floor(4.9), "| trunc(-4.9) =", math.trunc(-4.9))
print(f"pi = {math.pi:.5f} | e = {math.e:.5f}")
print("factorial(6) =", math.factorial(6), "| gcd(48, 18) =", math.gcd(48, 18))
print("log10(1000) =", math.log10(1000), "| sin(90°) =", round(math.sin(math.radians(90)), 2))
print("hypot(3, 4) =", math.hypot(3, 4), "(distancia, hipotenusa)")
print("comb(5, 2) =", math.comb(5, 2), "| isclose(0.1+0.2, 0.3) =", math.isclose(0.1 + 0.2, 0.3))

# ---------- RANDOM ----------
titulo("random (con semilla para resultados repetibles)")
random.seed(42)
print("randint(1, 6):", random.randint(1, 6))
print("random():", round(random.random(), 4))
print("choice:", random.choice(["piedra", "papel", "tijera"]))
print("sample (sin repetir):", random.sample(range(1, 50), 6))
lista = [1, 2, 3, 4, 5]
random.shuffle(lista)
print("shuffle:", lista)
print("uniform(1, 10):", round(random.uniform(1, 10), 2))

titulo("Ejercicio: generador de contraseñas")
import string
random.seed(7)
caracteres = string.ascii_letters + string.digits + "!@#$%&*"
print("Contraseña de 12 caracteres:", "".join(random.choices(caracteres, k=12)))
print("(para contraseñas reales usa el módulo 'secrets', no 'random')")

titulo("Ejercicio: simular 1000 tiradas de dos dados")
random.seed(1)
tiradas = Counter(random.randint(1, 6) + random.randint(1, 6) for _ in range(1000))
for suma in sorted(tiradas):
    print(f"{suma:>2}: {'#' * (tiradas[suma] // 10)} {tiradas[suma]}")

# ---------- DATETIME ----------
titulo("datetime")
hoy = date.today()
ahora = datetime.now()
print("Hoy:", hoy, "| año:", hoy.year, "| mes:", hoy.month, "| día de la semana (0=lun):", hoy.weekday())
print("Formato personalizado:", ahora.strftime("%d/%m/%Y %H:%M"))
nacimiento = date(2003, 11, 1)
DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
print("Fecha creada:", nacimiento, "| cayó en", DIAS[nacimiento.weekday()])
print("En 30 días:", hoy + timedelta(days=30))
print("Hace 2 semanas:", hoy - timedelta(weeks=2))
print("Convertir texto a fecha:", datetime.strptime("25/12/2026", "%d/%m/%Y").date())

titulo("Ejercicio: calcular la edad")


def calcular_edad(nacimiento, referencia=None):
    referencia = referencia or date.today()
    edad = referencia.year - nacimiento.year
    if (referencia.month, referencia.day) < (nacimiento.month, nacimiento.day):
        edad -= 1
    return edad


print("Nacido el 2003-11-01 ->", calcular_edad(date(2003, 11, 1)), "años")
print("Con referencia 2026-10-31 ->", calcular_edad(date(2003, 11, 1), date(2026, 10, 31)), "años")

titulo("Ejercicio: días entre dos fechas")
diferencia = date(2026, 12, 25) - date(2026, 1, 1)
print("Del 1 de enero al 25 de diciembre de 2026:", diferencia.days, "días")

titulo("Ejercicio: próximo viernes")
hoy_ref = date(2026, 12, 10)
dias_hasta_viernes = (4 - hoy_ref.weekday()) % 7
print(f"Desde {hoy_ref} el próximo viernes es {hoy_ref + timedelta(days=dias_hasta_viernes)}")

# ---------- COLLECTIONS ----------
titulo("collections: Counter, defaultdict, deque, namedtuple")
votos = ["A", "B", "A", "C", "A", "B"]
print("Counter:", Counter(votos), "| más común:", Counter(votos).most_common(1))

por_inicial = defaultdict(list)
for palabra in ["manzana", "mora", "pera", "piña", "uva"]:
    por_inicial[palabra[0]].append(palabra)
print("defaultdict:", dict(por_inicial))

cola = deque([1, 2, 3], maxlen=4)             # cola doble: eficiente en ambos extremos
cola.append(4)
cola.appendleft(0)                            # con maxlen=4 se descarta el elemento del otro extremo
print("deque:", cola)
cola.rotate(1)
print("Tras rotate(1):", cola)

Punto = namedtuple("Punto", ["x", "y"])
p = Punto(3, 4)
print("namedtuple:", p, "| p.x =", p.x, "| distancia:", math.hypot(p.x, p.y))

# ---------- STATISTICS ----------
titulo("statistics")
datos = [8, 9, 7, 10, 6, 9, 8, 9]
print("Media:", statistics.mean(datos))
print("Mediana:", statistics.median(datos))
print("Moda:", statistics.mode(datos))
print("Desviación estándar:", round(statistics.stdev(datos), 2))
print("Varianza:", round(statistics.variance(datos), 2))

# ---------- RE ----------
titulo("re: expresiones regulares")
texto = "Contacto: ana@correo.com, luis.perez@uni.edu.mx | Tel: 442-123-4567"
print("Correos:", re.findall(r"[\w.]+@[\w.]+\.\w+", texto))
print("Teléfono:", re.search(r"\d{3}-\d{3}-\d{4}", texto).group())
print("Reemplazar dígitos:", re.sub(r"\d", "#", "Tel 442-123"))
m = re.match(r"(\d{2})/(\d{2})/(\d{4})", "05/12/2026")
print("Grupos de la fecha:", m.groups())

# ---------- OS / PATHLIB / SYS ----------
titulo("pathlib y sys")
aqui = Path(__file__).resolve()
print("Este archivo:", aqui.name, "| carpeta:", aqui.parent.name)
print("Archivos .py en la carpeta:", len(list(aqui.parent.glob("*.py"))))
print("Versión de Python:", sys.version.split()[0], "| plataforma:", sys.platform)
print("Argumentos recibidos:", sys.argv[1:])

# ---------- ARGPARSE ----------
titulo("argparse: recibir parámetros desde la terminal")
import argparse
parser = argparse.ArgumentParser(description="Ejemplo de argparse")
parser.add_argument("--nombre", default="Arturo", help="Tu nombre")
parser.add_argument("--veces", type=int, default=2, help="Cuántas veces saludar")
args = parser.parse_args([])                  # [] simula que no se pasó nada; usa parse_args() en un script real
for _ in range(args.veces):
    print(f"Hola, {args.nombre}")
print("Prueba en la terminal:  python 11_libreria_estandar.py --nombre Ana --veces 3  (cambiando parse_args([]) por parse_args())")

"""
NOTA:
- La biblioteca estándar resuelve muchísimo sin instalar nada (pip).
- random.seed(n) hace que los números "aleatorios" sean repetibles: útil para pruebas.
- strptime convierte texto a fecha; strftime convierte fecha a texto.
"""
