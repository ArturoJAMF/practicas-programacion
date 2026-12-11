"""
EJERCICIO 8 — API REST en JSON
Enunciado: Crea una API de libros con las operaciones:
  GET    /api/libros          lista (acepta ?autor=...)
  GET    /api/libros/<id>     un libro
  POST   /api/libros          crea (201)
  PUT    /api/libros/<id>     actualiza
  DELETE /api/libros/<id>     elimina (204)
Conceptos: jsonify, request.get_json(), códigos de estado HTTP,
manejo de errores en JSON. Para probarla usa pruebas.http (extensión
"REST Client" de VS Code) o los comandos del README.
"""
from flask import Flask, jsonify, request, abort

app = Flask(__name__)

libros = [
    {"id": 1, "titulo": "Cien años de soledad", "autor": "Gabriel García Márquez"},
    {"id": 2, "titulo": "El laberinto de la soledad", "autor": "Octavio Paz"},
    {"id": 3, "titulo": "Pedro Páramo", "autor": "Juan Rulfo"},
]
siguiente_id = 4


def buscar(id):
    return next((l for l in libros if l["id"] == id), None)


def datos_validos(datos):
    return (
        isinstance(datos, dict)
        and isinstance(datos.get("titulo"), str) and datos["titulo"].strip()
        and isinstance(datos.get("autor"), str) and datos["autor"].strip()
    )


@app.get("/api/libros")
def listar():
    autor = request.args.get("autor")
    resultado = [l for l in libros if autor.lower() in l["autor"].lower()] if autor else libros
    return jsonify(resultado)


@app.get("/api/libros/<int:id>")
def obtener(id):
    libro = buscar(id)
    if libro is None:
        abort(404)
    return jsonify(libro)


@app.post("/api/libros")
def crear():
    global siguiente_id
    datos = request.get_json(silent=True)
    if not datos_validos(datos):
        abort(400, description="Se requieren 'titulo' y 'autor' (texto).")
    libro = {"id": siguiente_id, "titulo": datos["titulo"].strip(), "autor": datos["autor"].strip()}
    siguiente_id += 1
    libros.append(libro)
    return jsonify(libro), 201


@app.put("/api/libros/<int:id>")
def actualizar(id):
    libro = buscar(id)
    if libro is None:
        abort(404)
    datos = request.get_json(silent=True)
    if not datos_validos(datos):
        abort(400, description="Se requieren 'titulo' y 'autor' (texto).")
    libro.update(titulo=datos["titulo"].strip(), autor=datos["autor"].strip())
    return jsonify(libro)


@app.delete("/api/libros/<int:id>")
def eliminar(id):
    libro = buscar(id)
    if libro is None:
        abort(404)
    libros.remove(libro)
    return "", 204


@app.errorhandler(400)
@app.errorhandler(404)
def error_json(error):
    return jsonify(error=error.name, detalle=error.description), error.code


if __name__ == "__main__":
    app.run(debug=True)
