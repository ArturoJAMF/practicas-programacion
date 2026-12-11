"""
EJERCICIO 1 — Hola Mundo
Enunciado: Crea tu primera aplicación Flask con una ruta principal que
devuelva "¡Hola Mundo!" y otra ruta /acerca con un texto HTML.
Conceptos: Flask(), @app.route, funciones de vista, devolver HTML.

Ejecutar:  python app.py      (o: flask --app app run --debug)
Abrir:     http://127.0.0.1:5000/
"""
from flask import Flask

app = Flask(__name__)


@app.route("/")
def inicio():
    return "¡Hola Mundo desde Flask! 🚀"


@app.route("/acerca")
def acerca():
    # Una vista puede devolver HTML directamente como texto
    return "<h1>Acerca de</h1><p>Mi primera app con <b>Flask</b>.</p>"


if __name__ == "__main__":
    app.run(debug=True)
