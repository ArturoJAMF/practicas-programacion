# Ejercicios resueltos de Python

12 archivos `.py` autocontenidos. Cada uno trae: enunciado (docstring inicial),
solución comentada y una nota final de "lo que aprendiste". Probados con Python 3.12.

## Requisitos
- Python 3.10 o superior (se usa `match-case` y tipos como `list[float]`).
- No necesitas instalar ninguna librería: todo usa la biblioteca estándar.

## Cómo usarla en Visual Studio Code
1. Extrae el `.zip` y abre la carpeta con **Archivo > Abrir carpeta...**
2. Instala la extensión **Python** (Microsoft).
3. Abre un archivo y pulsa el botón **▶ Run Python File** (arriba a la derecha),
   o en la terminal integrada (Ctrl+ñ) escribe:

       python 01_variables_y_tipos.py

   (en macOS/Linux usa `python3`).

## Temario
| # | Archivo | Tema |
|---|---------|------|
| 1 | 01_variables_y_tipos.py | Variables, tipos, conversiones, f-strings |
| 2 | 02_operadores_y_condicionales.py | Operadores, if/elif/else, match-case |
| 3 | 03_bucles.py | for, while, range, enumerate, zip |
| 4 | 04_funciones.py | Funciones, *args/**kwargs, lambda, recursividad, closures |
| 5 | 05_listas_tuplas_y_conjuntos.py | Listas, tuplas, conjuntos, comprensiones |
| 6 | 06_diccionarios.py | Diccionarios, Counter, defaultdict |
| 7 | 07_cadenas.py | Cadenas, slicing, expresiones regulares |
| 8 | 08_archivos_y_excepciones.py | try/except, archivos de texto, CSV, JSON |
| 9 | 09_programacion_orientada_a_objetos.py | Clases, herencia, property, dataclass |
| 10 | 10_comprensiones_generadores_y_decoradores.py | Generadores, decoradores, itertools |
| 11 | 11_libreria_estandar.py | math, random, datetime, collections, statistics |
| 12 | 12_proyecto_final_inventario.py | Proyecto: inventario y ventas de QroArte |

## Notas
- El ejercicio 8 crea una carpeta `datos_generados/` con archivos de ejemplo.
- El proyecto final se ejecuta con menú: `python 12_proyecto_final_inventario.py`
  o en modo demostración automática: `python 12_proyecto_final_inventario.py --demo`.
  Sus datos se guardan en `inventario_qroarte.json` (bórralo para empezar de cero).
- Los ejercicios que usan `input()` lo simulan con valores fijos para correr solos;
  cambia esas líneas por `input()` si quieres probarlos de forma interactiva.

## Consejos para estudiar
1. Lee el enunciado, intenta resolverlo tú solo y compara con la solución.
2. Modifica los valores y vuelve a ejecutar para ver qué pasa.
3. Usa `print(type(x))` y el depurador de VS Code (F5) para entender el flujo.
