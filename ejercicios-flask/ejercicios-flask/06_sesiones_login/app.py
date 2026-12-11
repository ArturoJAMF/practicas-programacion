"""
EJERCICIO 6 — Sesiones: login y logout
Enunciado: Crea un sistema de inicio de sesión con contraseñas cifradas,
una página protegida (/perfil) y cierre de sesión.
Usuario de prueba:  arturo  /  flask1234
Conceptos: session, generate_password_hash / check_password_hash,
decoradores propios (login_required), redirecciones.
"""
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "clave-solo-para-practicar"  # firma la cookie de sesión

# "Base de datos" en memoria. Nunca guardes contraseñas en texto plano.
USUARIOS = {"arturo": generate_password_hash("flask1234")}


def login_required(vista):
    """Decorador: si no hay sesión iniciada, manda al login."""
    @wraps(vista)
    def envoltura(*args, **kwargs):
        if "usuario" not in session:
            flash("Inicia sesión para ver esa página.", "error")
            return redirect(url_for("login"))
        return vista(*args, **kwargs)
    return envoltura


@app.route("/")
def inicio():
    return render_template("inicio.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        usuario = request.form.get("usuario", "").strip().lower()
        clave = request.form.get("clave", "")
        if usuario in USUARIOS and check_password_hash(USUARIOS[usuario], clave):
            session["usuario"] = usuario
            flash("Sesión iniciada.", "ok")
            return redirect(url_for("perfil"))
        flash("Usuario o contraseña incorrectos.", "error")
    return render_template("login.html")


@app.route("/perfil")
@login_required
def perfil():
    return render_template("perfil.html", usuario=session["usuario"])


@app.route("/logout")
def logout():
    session.clear()
    flash("Sesión cerrada.", "ok")
    return redirect(url_for("inicio"))


if __name__ == "__main__":
    app.run(debug=True)
