"""
EJERCICIO 1 - Variables, tipos de datos y entrada/salida

ENUNCIADO:
Declara variables de distintos tipos, convierte entre tipos, da formato a la
salida con f-strings y simula la lectura de datos del usuario.
"""


def titulo(texto):
    print(f"\n=== {texto} ===")


# ---------- VARIABLES Y TIPOS ----------
titulo("Variables y tipos (type)")
nombre = "Arturo"            # str
edad = 22                    # int
estatura = 1.72              # float
es_estudiante = False        # bool
nada = None                  # NoneType
complejo = 3 + 4j            # complex

for valor in (nombre, edad, estatura, es_estudiante, nada, complejo):
    print(f"{valor!r:>10}  ->  {type(valor).__name__}")

# Python es de tipado dinámico: una variable puede cambiar de tipo
dato = 10
dato = "ahora soy texto"
print("dato =", dato, "|", type(dato).__name__)

# Asignación múltiple e intercambio
a, b, c = 1, 2, 3
a, b = b, a                  # intercambio sin variable auxiliar
print("a, b, c =", a, b, c)
x = y = 0                    # misma asignación a varias variables
print("x, y =", x, y)

# Constantes: por convención se escriben en MAYÚSCULAS
IVA = 0.16
print("IVA:", IVA)

# ---------- CONVERSIÓN DE TIPOS ----------
titulo("Conversión de tipos")
print("int('25') + 5 =", int("25") + 5)
print("float('3.5') =", float("3.5"))
print("str(123) + '4' =", str(123) + "4")
print("int(7.9) =", int(7.9), "(trunca, no redondea)")
print("round(7.5) =", round(7.5), "| round(8.5) =", round(8.5), "(redondeo bancario)")
print("bool(0), bool(''), bool([]) =", bool(0), bool(""), bool([]))
print("bool('hola'), bool(5) =", bool("hola"), bool(5))

try:
    int("hola")
except ValueError as error:
    print("Error capturado:", error)

# ---------- NÚMEROS ----------
titulo("Números")
print("Precisión flotante: 0.1 + 0.2 =", 0.1 + 0.2)
print("Con round:", round(0.1 + 0.2, 2))
print("Enteros grandes sin límite: 2 ** 100 =", 2 ** 100)
print("Separador de miles:", 1_000_000, "->", f"{1000000:,}")

# ---------- F-STRINGS ----------
titulo("Formato con f-strings")
producto, precio, cantidad = "Playera", 150, 3
print(f"Compraste {cantidad} {producto}(s) por ${precio * cantidad:,.2f}")
print(f"Pi con 3 decimales: {3.14159265:.3f}")
print(f"Porcentaje: {0.256:.1%}")
print(f"Alineado: [{'izq':<8}] [{'der':>8}] [{'centro':^10}]")
print(f"Relleno con ceros: {7:03d}")
print(f"Expresión y nombre: {nombre=}, {edad + 1=}")

# ---------- ENTRADA DE DATOS ----------
titulo("Entrada de datos (input)")
# En un programa real usarías:
#   nombre_usuario = input("¿Cómo te llamas? ")
#   edad_usuario = int(input("¿Cuántos años tienes? "))
# input() SIEMPRE devuelve texto (str), por eso se convierte con int() o float().
# Aquí simulamos las respuestas para que el archivo corra solo:
nombre_usuario = "Juan Arturo"
edad_usuario = int("22")
print(f"Hola {nombre_usuario}, el próximo año tendrás {edad_usuario + 1} años.")

# ---------- EJERCICIOS ----------
titulo("Ejercicio: área y perímetro de un círculo")
import math
radio = 5
print(f"Radio {radio}: área = {math.pi * radio ** 2:.2f}, perímetro = {2 * math.pi * radio:.2f}")

titulo("Ejercicio: convertir segundos a horas, minutos y segundos")
total = 8_130
horas, resto = divmod(total, 3600)       # divmod devuelve (cociente, residuo)
minutos, segundos = divmod(resto, 60)
print(f"{total} s = {horas} h {minutos} min {segundos} s")

titulo("Ejercicio: promedio de tres calificaciones")
c1, c2, c3 = 8.5, 9.0, 7.5
print(f"Promedio: {(c1 + c2 + c3) / 3:.2f}")

"""
NOTA - Lo que aprendiste:
- No declaras el tipo: Python lo infiere. Usa type() para consultarlo.
- input() devuelve str; conviértelo con int() o float().
- Las f-strings (f"...{valor}...") son la forma moderna y legible de dar formato.
"""
