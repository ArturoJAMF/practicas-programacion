"""
EJERCICIO 9 - Programación orientada a objetos (POO)

ENUNCIADO:
Crea clases con atributos y métodos, usa encapsulamiento con @property,
herencia, polimorfismo, métodos especiales (__str__, __eq__, __add__),
métodos de clase/estáticos y dataclasses.
"""
from dataclasses import dataclass, field


def titulo(texto):
    print(f"\n=== {texto} ===")


# ---------- CLASE BÁSICA ----------
titulo("Clase básica: atributos, métodos y __str__")


class Persona:
    especie = "Humano"                       # atributo de clase (compartido)

    def __init__(self, nombre, edad):        # constructor
        self.nombre = nombre                 # atributos de instancia
        self.edad = edad

    def saludar(self):
        return f"Hola, soy {self.nombre} y tengo {self.edad} años"

    def cumplir_anios(self):
        self.edad += 1

    def __str__(self):                       # lo que muestra print()
        return f"Persona({self.nombre}, {self.edad})"

    def __repr__(self):                      # representación para depuración
        return f"Persona(nombre={self.nombre!r}, edad={self.edad!r})"


p1 = Persona("Arturo", 22)
p1.cumplir_anios()
print(p1.saludar())
print(p1, "|", repr(p1), "|", Persona.especie)

# ---------- ENCAPSULAMIENTO ----------
titulo("Encapsulamiento con @property")


class CuentaBancaria:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self._saldo = saldo                  # el guion bajo indica "uso interno"

    @property
    def saldo(self):                         # getter: se usa como atributo
        return self._saldo

    def depositar(self, monto):
        if monto <= 0:
            raise ValueError("El depósito debe ser positivo")
        self._saldo += monto

    def retirar(self, monto):
        if monto > self._saldo:
            raise ValueError("Fondos insuficientes")
        self._saldo -= monto

    def __str__(self):
        return f"Cuenta de {self.titular}: ${self._saldo:,.2f}"


cuenta = CuentaBancaria("Arturo", 1000)
cuenta.depositar(500)
cuenta.retirar(300)
print(cuenta)
print("Saldo (property):", cuenta.saldo)
try:
    cuenta.saldo = 99999                     # no tiene setter: no se puede asignar
except AttributeError as error:
    print("No se puede modificar directamente:", error)
try:
    cuenta.retirar(5000)
except ValueError as error:
    print("Error:", error)

# ---------- PROPERTY CON SETTER ----------
titulo("Property con setter y validación")


class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio                 # pasa por el setter

    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self, valor):
        if valor < 0:
            raise ValueError("El precio no puede ser negativo")
        self._precio = valor

    @property
    def precio_con_iva(self):                # propiedad calculada
        return round(self._precio * 1.16, 2)

    def __eq__(self, otro):                  # permite usar ==
        return isinstance(otro, Producto) and self.nombre == otro.nombre

    def __lt__(self, otro):                  # permite usar < y sorted()
        return self.precio < otro.precio

    def __repr__(self):
        return f"Producto({self.nombre!r}, ${self.precio})"


playera = Producto("Playera", 150)
playera.precio = 175
print(playera, "| con IVA:", playera.precio_con_iva)
try:
    playera.precio = -10
except ValueError as error:
    print("Error:", error)
print("Ordenados:", sorted([Producto("Sudadera", 350), Producto("Taza", 80), playera]))

# ---------- HERENCIA Y POLIMORFISMO ----------
titulo("Herencia y polimorfismo")


class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def hablar(self):
        return "..."

    def presentar(self):
        return f"{self.nombre} dice {self.hablar()}"


class Perro(Animal):
    def hablar(self):                        # sobrescribe el método del padre
        return "Guau"


class Gato(Animal):
    def hablar(self):
        return "Miau"


class Loro(Animal):
    def __init__(self, nombre, frase):
        super().__init__(nombre)             # llama al constructor del padre
        self.frase = frase

    def hablar(self):
        return self.frase


for animal in (Perro("Rex"), Gato("Michi"), Loro("Paco", "¡Hola Arturo!"), Animal("Genérico")):
    print(animal.presentar())                # polimorfismo: mismo método, distinto comportamiento
print("¿Perro es Animal?", isinstance(Perro("X"), Animal), "| issubclass:", issubclass(Gato, Animal))

# ---------- MÉTODOS DE CLASE Y ESTÁTICOS ----------
titulo("@classmethod y @staticmethod")


class Fecha:
    def __init__(self, dia, mes, anio):
        self.dia, self.mes, self.anio = dia, mes, anio

    @classmethod
    def desde_texto(cls, texto):             # constructor alternativo
        dia, mes, anio = map(int, texto.split("/"))
        return cls(dia, mes, anio)

    @staticmethod
    def es_bisiesto(anio):                   # no usa self ni cls
        return anio % 4 == 0 and (anio % 100 != 0 or anio % 400 == 0)

    def __str__(self):
        return f"{self.dia:02d}/{self.mes:02d}/{self.anio}"


f = Fecha.desde_texto("5/12/2026")
print("Fecha:", f, "| ¿bisiesto?", Fecha.es_bisiesto(f.anio))

# ---------- SOBRECARGA DE OPERADORES ----------
titulo("Métodos especiales: __add__, __len__, __getitem__")


class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __add__(self, otro):
        return Vector(self.x + otro.x, self.y + otro.y)

    def __mul__(self, escalar):
        return Vector(self.x * escalar, self.y * escalar)

    def __abs__(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"


v1, v2 = Vector(3, 4), Vector(1, 2)
print(v1 + v2, "|", v1 * 3, "| magnitud de v1:", abs(v1))


class Carrito:
    def __init__(self):
        self.items = []

    def agregar(self, item):
        self.items.append(item)

    def __len__(self):
        return len(self.items)

    def __getitem__(self, indice):
        return self.items[indice]

    def __iter__(self):
        return iter(self.items)


carrito = Carrito()
carrito.agregar("Playera")
carrito.agregar("Taza")
print("len:", len(carrito), "| primer item:", carrito[0], "| recorrer:", list(carrito))

# ---------- DATACLASSES ----------
titulo("Dataclasses: menos código repetitivo")


@dataclass
class Empleado:
    nombre: str
    puesto: str
    salario: float = 0.0
    habilidades: list = field(default_factory=list)

    def aumentar(self, porcentaje):
        self.salario *= 1 + porcentaje / 100


emp = Empleado("Ana", "Desarrolladora", 20000, ["Python", "SQL"])
emp.aumentar(10)
print(emp)                                    # __repr__ automático
print("¿Iguales?", emp == Empleado("Ana", "Desarrolladora", 22000, ["Python", "SQL"]))

# ---------- EJERCICIO: SISTEMA DE FIGURAS ----------
titulo("Ejercicio: figuras geométricas (clase abstracta)")
from abc import ABC, abstractmethod
import math


class Figura(ABC):
    @abstractmethod
    def area(self):
        ...

    @abstractmethod
    def perimetro(self):
        ...

    def describir(self):
        return f"{type(self).__name__}: área={self.area():.2f}, perímetro={self.perimetro():.2f}"


class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.base, self.altura = base, altura

    def area(self):
        return self.base * self.altura

    def perimetro(self):
        return 2 * (self.base + self.altura)


class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return math.pi * self.radio ** 2

    def perimetro(self):
        return 2 * math.pi * self.radio


for figura in (Rectangulo(4, 6), Circulo(3)):
    print(figura.describir())
try:
    Figura()
except TypeError as error:
    print("No se puede instanciar una clase abstracta:", error)

titulo("Ejercicio: inventario con composición")


class Inventario:
    def __init__(self):
        self._productos = {}                  # nombre -> [precio, cantidad]

    def agregar(self, nombre, precio, cantidad=1):
        if nombre in self._productos:
            self._productos[nombre][1] += cantidad
        else:
            self._productos[nombre] = [precio, cantidad]

    def vender(self, nombre, cantidad=1):
        if nombre not in self._productos:
            raise KeyError(f"No existe el producto {nombre}")
        if self._productos[nombre][1] < cantidad:
            raise ValueError(f"Stock insuficiente de {nombre}")
        self._productos[nombre][1] -= cantidad

    @property
    def valor_total(self):
        return sum(precio * cantidad for precio, cantidad in self._productos.values())


inv = Inventario()
inv.agregar("Playera", 150, 10)
inv.agregar("Taza", 80, 5)
inv.vender("Playera", 3)
print("Valor del inventario:", inv.valor_total)

"""
NOTA:
- self es la instancia actual; cls es la clase (en @classmethod).
- Un guion bajo (_x) indica "uso interno"; no hay atributos realmente privados en Python.
- Usa @dataclass cuando una clase sirve principalmente para guardar datos.
"""
