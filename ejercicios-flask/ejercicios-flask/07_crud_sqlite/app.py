"""
EJERCICIO 7 — CRUD de tareas con SQLite
Enunciado: Aplicación de tareas que permita Crear, Leer, Actualizar y Eliminar,
guardando los datos en una base SQLite (se crea sola: tareas.db).
Conceptos: sqlite3, consultas parametrizadas (evitan inyección SQL),
flask.g, teardown_appcontext, POST para modificar datos.
"""
import os
import sqlite3
from flask import Flask, g, render_template, request, redirect, url_for, flash, abort

app = Flask(__name__)
app.secret_key = "clave-solo-para-practicar"
DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tareas.db")


def get_db():
    """Una conexión por petición, guardada en g."""
    if "db" not in g:
        g.db = sqlite3.connect(DB)
        g.db.row_factory = sqlite3.Row  # acceder a columnas por nombre
    return g.db


@app.teardown_appcontext
def cerrar_db(error):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    with sqlite3.connect(DB) as con:
        con.execute(
            """CREATE TABLE IF NOT EXISTS tareas (
                   id     INTEGER PRIMARY KEY AUTOINCREMENT,
                   titulo TEXT NOT NULL,
                   hecha  INTEGER NOT NULL DEFAULT 0)"""
        )


init_db()


def obtener_tarea(id):
    tarea = get_db().execute("SELECT * FROM tareas WHERE id = ?", (id,)).fetchone()
    if tarea is None:
        abort(404)
    return tarea


@app.route("/")  # READ
def inicio():
    tareas = get_db().execute("SELECT * FROM tareas ORDER BY hecha, id DESC").fetchall()
    return render_template("index.html", tareas=tareas)


@app.route("/agregar", methods=["POST"])  # CREATE
def agregar():
    titulo = request.form.get("titulo", "").strip()
    if not titulo:
        flash("Escribe un título.", "error")
    else:
        db = get_db()
        db.execute("INSERT INTO tareas (titulo) VALUES (?)", (titulo,))
        db.commit()
        flash("Tarea agregada.", "ok")
    return redirect(url_for("inicio"))


@app.route("/<int:id>/alternar", methods=["POST"])  # UPDATE (estado)
def alternar(id):
    obtener_tarea(id)
    db = get_db()
    db.execute("UPDATE tareas SET hecha = 1 - hecha WHERE id = ?", (id,))
    db.commit()
    return redirect(url_for("inicio"))


@app.route("/<int:id>/editar", methods=["GET", "POST"])  # UPDATE (título)
def editar(id):
    tarea = obtener_tarea(id)
    if request.method == "POST":
        titulo = request.form.get("titulo", "").strip()
        if not titulo:
            flash("El título no puede estar vacío.", "error")
        else:
            db = get_db()
            db.execute("UPDATE tareas SET titulo = ? WHERE id = ?", (titulo, id))
            db.commit()
            flash("Tarea actualizada.", "ok")
            return redirect(url_for("inicio"))
    return render_template("editar.html", tarea=tarea)


@app.route("/<int:id>/eliminar", methods=["POST"])  # DELETE
def eliminar(id):
    obtener_tarea(id)
    db = get_db()
    db.execute("DELETE FROM tareas WHERE id = ?", (id,))
    db.commit()
    flash("Tarea eliminada.", "ok")
    return redirect(url_for("inicio"))


if __name__ == "__main__":
    app.run(debug=True)
