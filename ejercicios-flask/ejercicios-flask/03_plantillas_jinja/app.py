"""
EJERCICIO 3 — Plantillas Jinja2
Enunciado: Muestra un catálogo de productos usando una plantilla base
(herencia), bucles, condicionales y filtros. Crea además un filtro propio
llamado "moneda".
Conceptos: render_template, {% extends %}, {% block %}, {% for %}, {% if %},
filtros (|upper, |length), filtros personalizados.
"""
from flask import Flask, render_template

app = Flask(__name__)

PRODUCTOS = [
    {"nombre": "Audífonos Bluetooth", "precio": 349.0, "stock": 12},
    {"nombre": "Cargador USB-C", "precio": 199.5, "stock": 0},
    {"nombre": "Lámpara LED", "precio": 259.0, "stock": 4},
    {"nombre": "Mouse inalámbrico", "precio": 279.9, "stock": 25},
]


@app.template_filter("moneda")
def moneda(valor):
    """Filtro propio: {{ 349|moneda }} -> $349.00 MXN"""
    return f"${valor:,.2f} MXN"


@app.route("/")
def inicio():
    return render_template("index.html", titulo="Catálogo", productos=PRODUCTOS)


if __name__ == "__main__":
    app.run(debug=True)
