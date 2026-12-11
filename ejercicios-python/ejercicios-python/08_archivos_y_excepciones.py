"""
EJERCICIO 8 - Archivos y manejo de excepciones

ENUNCIADO:
Maneja errores con try/except/else/finally, crea excepciones propias y
lee/escribe archivos de texto, CSV y JSON usando pathlib y "with".
Los archivos se generan en la carpeta "datos_generados/" junto a este script.
"""
import csv
import json
from pathlib import Path

CARPETA = Path(__file__).parent / "datos_generados"
CARPETA.mkdir(exist_ok=True)            # crea la carpeta si no existe


def titulo(texto):
    print(f"\n=== {texto} ===")


# ---------- EXCEPCIONES ----------
titulo("try / except / else / finally")


def dividir(a, b):
    try:
        resultado = a / b
    except ZeroDivisionError:
        print("  Error: no se puede dividir entre cero")
        return None
    except TypeError as error:
        print("  Error de tipo:", error)
        return None
    else:                                # se ejecuta solo si NO hubo excepción
        print("  División correcta")
        return resultado
    finally:                             # se ejecuta SIEMPRE
        print("  (fin del intento)")


print("10 / 2 ->", dividir(10, 2))
print("10 / 0 ->", dividir(10, 0))
print("10 / 'a' ->", dividir(10, "a"))

titulo("Errores comunes")
for descripcion, accion in (
    ("int('abc')", lambda: int("abc")),
    ("lista[10]", lambda: [1, 2, 3][10]),
    ("dict['x']", lambda: {"a": 1}["x"]),
    ("open inexistente", lambda: open("no_existe.txt")),
    ("'a' + 1", lambda: "a" + 1),
):
    try:
        accion()
    except (ValueError, IndexError, KeyError, FileNotFoundError, TypeError) as error:
        print(f"{descripcion:<18} -> {type(error).__name__}")

titulo("Excepciones propias y raise")


class SaldoInsuficienteError(Exception):
    """Se lanza cuando se intenta retirar más dinero del disponible."""

    def __init__(self, saldo, monto):
        super().__init__(f"Saldo insuficiente: tienes ${saldo} y quieres retirar ${monto}")
        self.saldo = saldo
        self.monto = monto


def retirar(saldo, monto):
    if monto <= 0:
        raise ValueError("El monto debe ser positivo")
    if monto > saldo:
        raise SaldoInsuficienteError(saldo, monto)
    return saldo - monto


for monto in (200, 2000, -5):
    try:
        print(f"Retirar ${monto}: nuevo saldo = ${retirar(1000, monto)}")
    except SaldoInsuficienteError as error:
        print("Error de negocio:", error)
    except ValueError as error:
        print("Error de validación:", error)

titulo("Ejercicio: leer un número válido (con reintentos simulados)")


def leer_entero(respuestas):
    for texto in respuestas:             # simula varios intentos del usuario
        try:
            return int(texto)
        except ValueError:
            print(f"  '{texto}' no es un número, intenta de nuevo")
    return None


print("Resultado:", leer_entero(["abc", "12.5", "42"]))

# ---------- ARCHIVOS DE TEXTO ----------
titulo("Escribir y leer archivos de texto")
archivo = CARPETA / "notas.txt"
with open(archivo, "w", encoding="utf-8") as f:       # "w" sobrescribe
    f.write("Primera línea\n")
    f.write("Segunda línea con acentos: Querétaro\n")
    f.writelines(["Tercera\n", "Cuarta\n"])

with open(archivo, "a", encoding="utf-8") as f:       # "a" agrega al final
    f.write("Línea agregada después\n")

with open(archivo, "r", encoding="utf-8") as f:
    print("read() completo:\n" + f.read())

with open(archivo, encoding="utf-8") as f:
    for numero, linea in enumerate(f, start=1):        # recorre línea por línea
        print(f"{numero}: {linea.rstrip()}")

titulo("pathlib: forma moderna de trabajar con archivos")
print("¿Existe?", archivo.exists(), "| nombre:", archivo.name, "| extensión:", archivo.suffix)
print("Contenido corto:", archivo.read_text(encoding="utf-8").splitlines()[:2])
archivo.with_name("copia_notas.txt").write_text("Copia de prueba", encoding="utf-8")
print("Archivos .txt:", sorted(p.name for p in CARPETA.glob("*.txt")))

titulo("Ejercicio: contar líneas, palabras y caracteres")
contenido = archivo.read_text(encoding="utf-8")
print(f"Líneas: {len(contenido.splitlines())} | Palabras: {len(contenido.split())} | Caracteres: {len(contenido)}")

# ---------- CSV ----------
titulo("Archivos CSV")
ventas = [
    {"producto": "Playera", "cantidad": 3, "precio": 150},
    {"producto": "Taza", "cantidad": 5, "precio": 80},
    {"producto": "Gorra", "cantidad": 2, "precio": 120},
]
archivo_csv = CARPETA / "ventas.csv"
with open(archivo_csv, "w", newline="", encoding="utf-8") as f:
    escritor = csv.DictWriter(f, fieldnames=["producto", "cantidad", "precio"])
    escritor.writeheader()
    escritor.writerows(ventas)

total = 0
with open(archivo_csv, newline="", encoding="utf-8") as f:
    for fila in csv.DictReader(f):                     # cada fila es un diccionario (todo en texto)
        subtotal = int(fila["cantidad"]) * float(fila["precio"])
        total += subtotal
        print(f"{fila['producto']:<10} {fila['cantidad']} x ${fila['precio']} = ${subtotal:,.2f}")
print(f"TOTAL: ${total:,.2f}")

# ---------- JSON ----------
titulo("Archivos JSON")
negocio = {
    "nombre": "QroArte",
    "ciudad": "Santiago de Querétaro",
    "productos": [{"nombre": "Playera", "precio": 150}, {"nombre": "Taza", "precio": 80}],
    "activo": True,
}
archivo_json = CARPETA / "negocio.json"
with open(archivo_json, "w", encoding="utf-8") as f:
    json.dump(negocio, f, indent=2, ensure_ascii=False)   # ensure_ascii=False conserva acentos

with open(archivo_json, encoding="utf-8") as f:
    cargado = json.load(f)
print("Cargado:", cargado["nombre"], "-", [p["nombre"] for p in cargado["productos"]])
print("json.dumps:", json.dumps({"a": 1, "b": [1, 2]}))
print("json.loads:", json.loads('{"x": 10, "y": [1, 2, 3]}'))

titulo("Ejercicio: leer un archivo que puede no existir")


def leer_seguro(ruta):
    try:
        return Path(ruta).read_text(encoding="utf-8")
    except FileNotFoundError:
        return None


print("notas.txt existe ->", leer_seguro(archivo) is not None)
print("fantasma.txt existe ->", leer_seguro(CARPETA / "fantasma.txt") is not None)

titulo("Ejercicio: bitácora (log) con fecha")
from datetime import datetime
bitacora = CARPETA / "bitacora.log"
with open(bitacora, "a", encoding="utf-8") as f:
    f.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} - Se ejecutó el ejercicio 8\n")
print("Última línea de la bitácora:", bitacora.read_text(encoding="utf-8").splitlines()[-1])

"""
NOTA:
- Usa SIEMPRE "with open(...)": cierra el archivo automáticamente, aunque ocurra un error.
- Indica encoding="utf-8" para evitar problemas con acentos, sobre todo en Windows.
- Captura excepciones específicas (ValueError), no "except:" a secas.
"""
