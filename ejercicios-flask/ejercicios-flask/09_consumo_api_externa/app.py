"""
EJERCICIO 9 — Consumir una API externa
Enunciado: Desde Flask, consulta la API pública JSONPlaceholder y muestra
la lista de usuarios y el detalle de uno con sus publicaciones. Maneja
errores de red y tiempos de espera.
Conceptos: librería requests, timeout, raise_for_status, manejo de excepciones,
pasar datos de una API a plantillas.
Requiere conexión a internet.
"""
import requests
from flask import Flask, render_template, abort

app = Flask(__name__)
API = "https://jsonplaceholder.typicode.com"


def pedir(ruta):
    """GET a la API; devuelve el JSON o None si falla la conexión."""
    try:
        respuesta = requests.get(f"{API}{ruta}", timeout=5)
        if respuesta.status_code == 404:
            abort(404)
        respuesta.raise_for_status()
        return respuesta.json()
    except requests.RequestException:
        return None


@app.route("/")
def usuarios():
    datos = pedir("/users")
    return render_template("usuarios.html", usuarios=datos)


@app.route("/usuario/<int:id>")
def usuario(id):
    datos = pedir(f"/users/{id}")
    posts = pedir(f"/posts?userId={id}")
    if datos is None or posts is None:
        return render_template("usuario.html", usuario=None, posts=[])
    return render_template("usuario.html", usuario=datos, posts=posts)


if __name__ == "__main__":
    app.run(debug=True)
