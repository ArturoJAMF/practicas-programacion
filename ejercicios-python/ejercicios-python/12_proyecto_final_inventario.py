"""
EJERCICIO 12 - PROYECTO FINAL: Gestor de inventario y ventas de QroArte

ENUNCIADO:
Crea una aplicación de consola para administrar el inventario de una tienda:
registrar productos, vender, reponer stock, buscar, generar reportes y guardar
todo en un archivo JSON. Integra: POO, diccionarios, listas, funciones,
excepciones, archivos JSON, módulos estándar y un menú interactivo.

CÓMO EJECUTARLO:
    python 12_proyecto_final_inventario.py           -> menú interactivo
    python 12_proyecto_final_inventario.py --demo    -> demostración automática
"""
import json
import sys
import tempfile
from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path

ARCHIVO_POR_DEFECTO = Path(__file__).parent / "inventario_qroarte.json"
IVA = 0.16


# ======================= EXCEPCIONES PROPIAS =======================
class InventarioError(Exception):
    """Error base del inventario."""


class ProductoNoEncontradoError(InventarioError):
    pass


class StockInsuficienteError(InventarioError):
    pass


# ======================= MODELO =======================
@dataclass
class Producto:
    codigo: str
    nombre: str
    categoria: str
    precio: float
    stock: int = 0

    def __post_init__(self):
        if self.precio < 0:
            raise ValueError("El precio no puede ser negativo")
        if self.stock < 0:
            raise ValueError("El stock no puede ser negativo")
        self.codigo = self.codigo.strip().upper()

    @property
    def valor_inventario(self):
        return self.precio * self.stock


@dataclass
class Venta:
    fecha: str
    codigo: str
    nombre: str
    cantidad: int
    total: float


# ======================= LÓGICA =======================
class Inventario:
    def __init__(self, archivo=ARCHIVO_POR_DEFECTO):
        self.archivo = Path(archivo)
        self.productos: dict[str, Producto] = {}
        self.ventas: list[Venta] = []
        self.cargar()

    # ---------- persistencia ----------
    def guardar(self):
        datos = {
            "productos": [asdict(p) for p in self.productos.values()],
            "ventas": [asdict(v) for v in self.ventas],
        }
        self.archivo.write_text(json.dumps(datos, indent=2, ensure_ascii=False), encoding="utf-8")

    def cargar(self):
        if not self.archivo.exists():
            return
        try:
            datos = json.loads(self.archivo.read_text(encoding="utf-8"))
            self.productos = {p["codigo"]: Producto(**p) for p in datos.get("productos", [])}
            self.ventas = [Venta(**v) for v in datos.get("ventas", [])]
        except (json.JSONDecodeError, TypeError, KeyError) as error:
            raise InventarioError(f"El archivo de datos está dañado: {error}") from error

    # ---------- operaciones ----------
    def buscar(self, codigo):
        clave = codigo.strip().upper()
        if clave not in self.productos:
            raise ProductoNoEncontradoError(f"No existe el producto con código '{clave}'")
        return self.productos[clave]

    def agregar_producto(self, codigo, nombre, categoria, precio, stock=0):
        producto = Producto(codigo, nombre, categoria, precio, stock)
        if producto.codigo in self.productos:
            raise InventarioError(f"Ya existe el código '{producto.codigo}'")
        self.productos[producto.codigo] = producto
        self.guardar()
        return producto

    def reponer(self, codigo, cantidad):
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a cero")
        producto = self.buscar(codigo)
        producto.stock += cantidad
        self.guardar()
        return producto

    def vender(self, codigo, cantidad):
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a cero")
        producto = self.buscar(codigo)
        if producto.stock < cantidad:
            raise StockInsuficienteError(
                f"Solo hay {producto.stock} unidades de '{producto.nombre}' y pides {cantidad}")
        producto.stock -= cantidad
        total = round(producto.precio * cantidad * (1 + IVA), 2)
        venta = Venta(datetime.now().strftime("%Y-%m-%d %H:%M:%S"), producto.codigo,
                      producto.nombre, cantidad, total)
        self.ventas.append(venta)
        self.guardar()
        return venta

    def eliminar(self, codigo):
        producto = self.buscar(codigo)
        del self.productos[producto.codigo]
        self.guardar()

    # ---------- consultas ----------
    def filtrar(self, texto="", categoria=None, solo_con_stock=False):
        texto = texto.lower()
        resultado = [
            p for p in self.productos.values()
            if texto in p.nombre.lower()
            and (categoria is None or p.categoria.lower() == categoria.lower())
            and (not solo_con_stock or p.stock > 0)
        ]
        return sorted(resultado, key=lambda p: p.nombre)

    def bajo_stock(self, minimo=5):
        return sorted((p for p in self.productos.values() if p.stock <= minimo), key=lambda p: p.stock)

    def categorias(self):
        return sorted({p.categoria for p in self.productos.values()})

    @property
    def valor_total(self):
        return sum(p.valor_inventario for p in self.productos.values())

    def resumen_ventas(self):
        por_producto = {}
        for v in self.ventas:
            acumulado = por_producto.setdefault(v.nombre, {"unidades": 0, "ingresos": 0.0})
            acumulado["unidades"] += v.cantidad
            acumulado["ingresos"] += v.total
        return dict(sorted(por_producto.items(), key=lambda par: par[1]["ingresos"], reverse=True))


# ======================= PRESENTACIÓN =======================
def dinero(valor):
    return f"${valor:,.2f}"


def imprimir_tabla(productos):
    if not productos:
        print("  (sin resultados)")
        return
    print(f"  {'Código':<8}{'Nombre':<20}{'Categoría':<12}{'Precio':>10}{'Stock':>7}")
    print("  " + "-" * 57)
    for p in productos:
        alerta = "  <- stock bajo" if p.stock <= 3 else ""
        print(f"  {p.codigo:<8}{p.nombre:<20}{p.categoria:<12}{dinero(p.precio):>10}{p.stock:>7}{alerta}")


def imprimir_reporte(inv):
    print("\n--- REPORTE GENERAL ---")
    print(f"Productos registrados: {len(inv.productos)}")
    print(f"Valor del inventario:  {dinero(inv.valor_total)}")
    print(f"Ventas realizadas:     {len(inv.ventas)}")
    print(f"Ingresos (con IVA):    {dinero(sum(v.total for v in inv.ventas))}")
    resumen = inv.resumen_ventas()
    if resumen:
        print("\nVentas por producto:")
        for nombre, datos in resumen.items():
            print(f"  {nombre:<20} {datos['unidades']:>3} uds  {dinero(datos['ingresos']):>12}")
    bajos = inv.bajo_stock()
    if bajos:
        print("\nProductos con stock bajo (<= 5):")
        for p in bajos:
            print(f"  {p.nombre} ({p.stock})")


def cargar_datos_ejemplo(inv):
    ejemplos = [
        ("PLY01", "Playera QroArte", "Ropa", 150, 10),
        ("TAZ01", "Taza artesanal", "Hogar", 80, 4),
        ("GOR01", "Gorra bordada", "Ropa", 120, 5),
        ("SUD01", "Sudadera", "Ropa", 350, 3),
        ("LLA01", "Llavero acrílico", "Accesorios", 35, 25),
    ]
    for datos in ejemplos:
        inv.agregar_producto(*datos)


# ======================= ENTRADA SEGURA =======================
def pedir_texto(mensaje):
    return input(mensaje).strip()


def pedir_numero(mensaje, tipo=float):
    while True:
        try:
            return tipo(input(mensaje))
        except ValueError:
            print("  Escribe un número válido.")


# ======================= MENÚ =======================
MENU = """
===== INVENTARIO QROARTE =====
 1. Ver todos los productos
 2. Buscar por nombre o categoría
 3. Agregar producto
 4. Registrar venta
 5. Reponer stock
 6. Eliminar producto
 7. Reporte general
 0. Salir
"""


def menu_interactivo(inv):
    while True:
        print(MENU)
        opcion = pedir_texto("Elige una opción: ")
        try:
            if opcion == "1":
                imprimir_tabla(inv.filtrar())
            elif opcion == "2":
                texto = pedir_texto("Nombre (Enter para todos): ")
                categoria = pedir_texto(f"Categoría {inv.categorias()} (Enter para todas): ") or None
                imprimir_tabla(inv.filtrar(texto, categoria))
            elif opcion == "3":
                codigo = pedir_texto("Código: ")
                nombre = pedir_texto("Nombre: ")
                categoria = pedir_texto("Categoría: ")
                precio = pedir_numero("Precio: ")
                stock = pedir_numero("Stock inicial: ", int)
                p = inv.agregar_producto(codigo, nombre, categoria, precio, stock)
                print(f"  Producto '{p.nombre}' agregado.")
            elif opcion == "4":
                codigo = pedir_texto("Código del producto: ")
                cantidad = pedir_numero("Cantidad: ", int)
                v = inv.vender(codigo, cantidad)
                print(f"  Venta registrada: {v.cantidad} x {v.nombre} = {dinero(v.total)} (IVA incluido)")
            elif opcion == "5":
                codigo = pedir_texto("Código del producto: ")
                cantidad = pedir_numero("Cantidad a reponer: ", int)
                p = inv.reponer(codigo, cantidad)
                print(f"  Nuevo stock de '{p.nombre}': {p.stock}")
            elif opcion == "6":
                inv.eliminar(pedir_texto("Código a eliminar: "))
                print("  Producto eliminado.")
            elif opcion == "7":
                imprimir_reporte(inv)
            elif opcion == "0":
                print("¡Hasta luego!")
                break
            else:
                print("  Opción no válida.")
        except InventarioError as error:        # errores de negocio
            print("  Error:", error)
        except ValueError as error:             # errores de validación
            print("  Dato inválido:", error)
        except (KeyboardInterrupt, EOFError):
            print("\n¡Hasta luego!")
            break


# ======================= DEMOSTRACIÓN =======================
def demo():
    print("=== MODO DEMOSTRACIÓN (usa un archivo temporal) ===")
    with tempfile.TemporaryDirectory() as carpeta:
        inv = Inventario(Path(carpeta) / "demo.json")
        cargar_datos_ejemplo(inv)

        print("\n1) Catálogo inicial:")
        imprimir_tabla(inv.filtrar())

        print("\n2) Ventas:")
        for codigo, cantidad in (("PLY01", 3), ("TAZ01", 2), ("SUD01", 1), ("LLA01", 10)):
            v = inv.vender(codigo, cantidad)
            print(f"   {v.cantidad} x {v.nombre} -> {dinero(v.total)}")

        print("\n3) Errores controlados:")
        for accion, descripcion in (
            (lambda: inv.vender("TAZ01", 50), "Vender más de lo que hay"),
            (lambda: inv.vender("XXX99", 1), "Código inexistente"),
            (lambda: inv.agregar_producto("PLY01", "Duplicado", "Ropa", 10), "Código duplicado"),
            (lambda: inv.agregar_producto("NEG01", "Precio malo", "Ropa", -5), "Precio negativo"),
            (lambda: inv.reponer("GOR01", 0), "Reponer cero"),
        ):
            try:
                accion()
            except (InventarioError, ValueError) as error:
                print(f"   {descripcion}: {type(error).__name__} - {error}")

        print("\n4) Reposición y búsqueda:")
        inv.reponer("SUD01", 7)
        imprimir_tabla(inv.filtrar(categoria="ropa"))

        imprimir_reporte(inv)

        print("\n5) Persistencia: recargar desde el JSON")
        otro = Inventario(inv.archivo)
        print(f"   Productos cargados: {len(otro.productos)} | Ventas cargadas: {len(otro.ventas)}")
        assert otro.valor_total == inv.valor_total
        print("   Los datos coinciden. Demo completada.")


def main():
    if "--demo" in sys.argv:
        demo()
        return
    try:
        inv = Inventario()
    except InventarioError as error:
        print("No se pudo abrir el inventario:", error)
        return
    if not inv.productos:
        print("Inventario vacío: se cargaron productos de ejemplo.")
        cargar_datos_ejemplo(inv)
    menu_interactivo(inv)


if __name__ == "__main__":
    main()

"""
NOTA:
Este proyecto integra: dataclasses, excepciones propias, POO, diccionarios y listas,
comprensiones, JSON, pathlib, sys.argv y un menú con bucle while.
RETOS:
1. Agrega la opción "Editar precio de un producto".
2. Exporta el reporte de ventas a un archivo CSV.
3. Agrega descuentos por volumen (por ejemplo, 10% si compran 5 o más piezas).
4. Agrega pruebas con unittest o pytest para la clase Inventario.
"""
