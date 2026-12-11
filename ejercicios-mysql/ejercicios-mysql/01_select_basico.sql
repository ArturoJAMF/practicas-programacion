-- =====================================================================
-- 01 · SELECT BÁSICO Y FILTROS
-- Conceptos: SELECT, WHERE, AND/OR/NOT, IN, BETWEEN, LIKE, IS NULL,
--            ORDER BY, LIMIT, DISTINCT, alias, expresiones.
-- Requisito: haber ejecutado 00_crear_base_de_datos.sql
-- =====================================================================
SET NAMES utf8mb4;
USE tienda;

-- 1.1 Muestra todos los productos.
SELECT * FROM productos;

-- 1.2 Muestra solo el nombre y el precio de venta de cada producto.
SELECT nombre, precio_venta FROM productos;

-- 1.3 Productos con precio de venta mayor a $300.
SELECT nombre, precio_venta
FROM productos
WHERE precio_venta > 300;

-- 1.4 Productos de la categoría 1 (Audio) que tengan stock disponible.
SELECT nombre, stock
FROM productos
WHERE categoria_id = 1 AND stock > 0;

-- 1.5 Clientes que vivan en Querétaro o en la Ciudad de México.
SELECT nombre, ciudad
FROM clientes
WHERE ciudad IN ('Querétaro', 'Ciudad de México');

-- 1.6 Productos con precio entre $200 y $400, del más caro al más barato.
SELECT nombre, precio_venta
FROM productos
WHERE precio_venta BETWEEN 200 AND 400
ORDER BY precio_venta DESC;

-- 1.7 Clientes cuyo nombre empiece con "M".
-- (% = cualquier cantidad de caracteres, _ = un solo carácter)
SELECT nombre
FROM clientes
WHERE nombre LIKE 'M%';

-- 1.8 Clientes que NO tienen teléfono registrado.
-- Con NULL no se usa "= NULL", se usa IS NULL.
SELECT nombre, telefono
FROM clientes
WHERE telefono IS NULL;

-- 1.9 Los 5 productos más caros.
SELECT nombre, precio_venta
FROM productos
ORDER BY precio_venta DESC
LIMIT 5;

-- 1.10 Lista de ciudades distintas donde hay clientes.
SELECT DISTINCT ciudad
FROM clientes
ORDER BY ciudad;

-- 1.11 Muestra el margen de ganancia de cada producto (venta - costo)
-- usando un alias, ordenado de mayor a menor.
SELECT nombre,
       precio_costo,
       precio_venta,
       precio_venta - precio_costo AS margen
FROM productos
ORDER BY margen DESC;

-- 1.12 Productos activos, con menos de 15 unidades, que NO sean de la categoría 6.
SELECT nombre, stock, categoria_id
FROM productos
WHERE activo = 1
  AND stock < 15
  AND NOT categoria_id = 6;

-- 1.13 Paginación: productos 6 al 10 ordenados por nombre (saltar 5, mostrar 5).
SELECT id, nombre
FROM productos
ORDER BY nombre
LIMIT 5 OFFSET 5;
