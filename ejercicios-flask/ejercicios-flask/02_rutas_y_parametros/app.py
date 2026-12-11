"""
EJERCICIO 2 — Rutas con parámetros
Enunciado: Crea rutas que reciban datos en la URL:
  /saludo/<nombre>          -> saluda a la persona
  /suma/<a>/<b>             -> suma dos enteros
  /producto/<id>            -> muestra el producto o un 404
Conceptos: variables en la ruta, convertidores (int, float, string), abort(404).

Probar: /saludo/Arturo   /suma/3/4   /producto/2   /producto/99
"""
from flask import Flask, abort

app = Flask(__name__)

PRODUCTOS = {1: "Audífonos Bluetooth", 2: "Cargador USB-C", 3: "Lámpara LED"}


@app.route("/")
def inicio():
    return "Prueba: /saludo/Arturo, /suma/3/4, /producto/2"


@app.route("/saludo/<nombre>")
def saludo(nombre):
    return f"¡Hola, {nombre.title()}!"


@app.route("/suma/<int:a>/<int:b>")  # int: solo acepta enteros, si no -> 404
def suma(a, b):
    return f"{a} + {b} = {a + b}"


@app.route("/producto/<int:id>")
def producto(id):
    if id not in PRODUCTOS:
        abort(404)  # genera la página de error 404
    return f"Producto #{id}: {PRODUCTOS[id]}"


@app.errorhandler(404)
def no_encontrado(error):
    return "Ups, esa página no existe 😅", 404


if __name__ == "__main__":
    app.run(debug=True)
