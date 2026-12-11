"""
EJERCICIO 10 — Mini proyecto: catálogo de productos
Enunciado: Catálogo con SQLite que permita listar, buscar, filtrar por
disponibilidad, crear, editar y eliminar productos, con validación y
mensajes. Integra todo lo visto en los ejercicios anteriores.
Se crea la base catalogo.db con datos de ejemplo la primera vez.
"""
import os
import sqlite3
from flask import Flask, g, render_template, request, redirect, url_for, flash, abort

app = Flask(__name__)
app.secret_key = "clave-solo-para-practicar"
DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "catalogo.db")


@app.template_filter("moneda")
def moneda(valor):
    return f"${valor:,.2f}"


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DB)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def cerrar_db(error):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    with sqlite3.connect(DB) as con:
        con.execute(
            """CREATE TABLE IF NOT EXISTS productos (
                   id     INTEGER PRIMARY KEY AUTOINCREMENT,
                   nombre TEXT NOT NULL,
                   precio REAL NOT NULL CHECK (precio >= 0),
                   stock  INTEGER NOT NULL DEFAULT 0 CHECK (stock >= 0))"""
        )
        if con.execute("SELECT COUNT(*) FROM productos").fetchone()[0] == 0:
            con.executemany(
                "INSERT INTO productos (nombre, precio, stock) VALUES (?, ?, ?)",
                [("Audífonos Bluetooth", 349, 12), ("Cargador USB-C", 199.5, 0),
                 ("Lámpara LED", 259, 4), ("Mouse inalámbrico", 279.9, 25)],
            )


init_db()


def validar(form):
    """Devuelve (datos, errores)."""
    errores = []
    nombre = form.get("nombre", "").strip()
    if len(nombre) < 2:
        errores.append("El nombre debe tener al menos 2 caracteres.")
    try:
        precio = float(form.get("precio", ""))
        if precio < 0:
            raise ValueError
    except ValueError:
        precio = None
        errores.append("El precio debe ser un número mayor o igual a 0.")
    stock_txt = form.get("stock", "")
    if stock_txt.isdigit():
        stock = int(stock_txt)
    else:
        stock = None
        errores.append("El stock debe ser un entero mayor o igual a 0.")
    return {"nombre": nombre, "precio": precio, "stock": stock}, errores


def obtener(id):
    producto = get_db().execute("SELECT * FROM productos WHERE id = ?", (id,)).fetchone()
    if producto is None:
        abort(404)
    return producto


@app.route("/")
def inicio():
    q = request.args.get("q", "").strip()
    solo_disponibles = request.args.get("disponibles") == "1"
    # Nota: LIKE de SQLite ignora mayúsculas solo en letras ASCII y distingue acentos
    # ("lamp" no encuentra "Lámpara"). Para búsquedas más flexibles se puede normalizar el texto.
    sql, params = "SELECT * FROM productos WHERE nombre LIKE ?", [f"%{q}%"]
    if solo_disponibles:
        sql += " AND stock > 0"
    sql += " ORDER BY nombre"
    productos = get_db().execute(sql, params).fetchall()
    return render_template("index.html", productos=productos, q=q, disponibles=solo_disponibles)


@app.route("/nuevo", methods=["GET", "POST"])
def nuevo():
    datos = {"nombre": "", "precio": "", "stock": ""}
    if request.method == "POST":
        datos, errores = validar(request.form)
        if errores:
            for e in errores:
                flash(e, "error")
            datos = {k: request.form.get(k, "") for k in datos}
        else:
            db = get_db()
            db.execute("INSERT INTO productos (nombre, precio, stock) VALUES (?, ?, ?)",
                       (datos["nombre"], datos["precio"], datos["stock"]))
            db.commit()
            flash("Producto creado.", "ok")
            return redirect(url_for("inicio"))
    return render_template("formulario.html", titulo="Nuevo producto", datos=datos)


@app.route("/<int:id>/editar", methods=["GET", "POST"])
def editar(id):
    producto = obtener(id)
    datos = dict(producto)
    if request.method == "POST":
        datos, errores = validar(request.form)
        if errores:
            for e in errores:
                flash(e, "error")
            datos = {k: request.form.get(k, "") for k in ("nombre", "precio", "stock")}
        else:
            db = get_db()
            db.execute("UPDATE productos SET nombre = ?, precio = ?, stock = ? WHERE id = ?",
                       (datos["nombre"], datos["precio"], datos["stock"], id))
            db.commit()
            flash("Producto actualizado.", "ok")
            return redirect(url_for("inicio"))
    return render_template("formulario.html", titulo="Editar producto", datos=datos)


@app.route("/<int:id>/eliminar", methods=["POST"])
def eliminar(id):
    obtener(id)
    db = get_db()
    db.execute("DELETE FROM productos WHERE id = ?", (id,))
    db.commit()
    flash("Producto eliminado.", "ok")
    return redirect(url_for("inicio"))


if __name__ == "__main__":
    app.run(debug=True)
