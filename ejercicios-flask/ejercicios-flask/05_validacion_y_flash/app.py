"""
EJERCICIO 5 — Validación de formularios y mensajes flash
Enunciado: Formulario de registro (nombre, correo, edad, contraseña) que valide
los datos en el servidor, muestre los errores, conserve lo escrito y, si todo
está bien, redirija con un mensaje de éxito.
Conceptos: validación manual, flash(), redirect(), url_for(), patrón POST-Redirect-GET.
"""
import re
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
# Necesaria para usar flash() y sesiones. En producción usa una clave secreta real.
app.secret_key = "clave-solo-para-practicar"


def validar(datos):
    errores = {}
    if len(datos["nombre"]) < 3:
        errores["nombre"] = "El nombre debe tener al menos 3 caracteres."
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", datos["correo"]):
        errores["correo"] = "Correo no válido."
    if not datos["edad"].isdigit() or not (16 <= int(datos["edad"]) <= 100):
        errores["edad"] = "La edad debe ser un número entre 16 y 100."
    if len(datos["clave"]) < 8:
        errores["clave"] = "La contraseña debe tener al menos 8 caracteres."
    return errores


@app.route("/", methods=["GET", "POST"])
def registro():
    datos = {"nombre": "", "correo": "", "edad": "", "clave": ""}
    errores = {}
    if request.method == "POST":
        datos = {k: request.form.get(k, "").strip() for k in datos}
        errores = validar(datos)
        if not errores:
            flash(f"¡Registro exitoso! Bienvenido, {datos['nombre']}.", "ok")
            return redirect(url_for("exito"))  # evita reenviar el formulario al recargar
        flash("Corrige los errores del formulario.", "error")
    return render_template("registro.html", datos=datos, errores=errores)


@app.route("/exito")
def exito():
    return render_template("exito.html")


if __name__ == "__main__":
    app.run(debug=True)
