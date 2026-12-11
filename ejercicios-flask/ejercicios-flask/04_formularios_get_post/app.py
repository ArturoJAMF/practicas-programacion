"""
EJERCICIO 4 — Formularios con GET y POST
Enunciado:
  /buscar?q=texto   -> lee parámetros de la URL (GET)
  /imc              -> formulario que calcula el índice de masa corporal (POST)
Conceptos: request.args, request.form, methods=["GET", "POST"], render_template.
"""
from flask import Flask, render_template, request

app = Flask(__name__)

PRODUCTOS = ["Audífonos", "Cargador", "Lámpara", "Mouse", "Teclado", "Soporte laptop"]


@app.route("/")
def inicio():
    return render_template("inicio.html")


@app.route("/buscar")
def buscar():
    q = request.args.get("q", "").strip()  # datos en la URL: /buscar?q=mo
    resultados = [p for p in PRODUCTOS if q.lower() in p.lower()] if q else []
    return render_template("buscar.html", q=q, resultados=resultados)


@app.route("/imc", methods=["GET", "POST"])
def imc():
    resultado = None
    if request.method == "POST":  # el formulario se envió
        try:
            peso = float(request.form["peso"])
            estatura = float(request.form["estatura"])
            valor = peso / (estatura ** 2)
            if valor < 18.5:
                categoria = "Bajo peso"
            elif valor < 25:
                categoria = "Peso normal"
            elif valor < 30:
                categoria = "Sobrepeso"
            else:
                categoria = "Obesidad"
            resultado = {"valor": round(valor, 1), "categoria": categoria}
        except (ValueError, ZeroDivisionError):
            resultado = {"error": "Escribe números válidos (estatura en metros, mayor a 0)."}
    return render_template("imc.html", resultado=resultado)


if __name__ == "__main__":
    app.run(debug=True)
