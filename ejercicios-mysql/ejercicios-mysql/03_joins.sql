-- =====================================================================
-- 03 · JOINS (unir tablas)
-- Conceptos: INNER JOIN, LEFT JOIN, auto-join (self join), UNION,
--            unir 3 o más tablas, JOIN con GROUP BY.
-- =====================================================================
SET NAMES utf8mb4;
USE tienda;

-- 3.1 Cada producto con el nombre de su categoría.
SELECT p.nombre AS producto, c.nombre AS categoria
FROM productos p
INNER JOIN categorias c ON c.id = p.categoria_id;

-- 3.2 Producto, categoría y proveedor (con país).
SELECT p.nombre AS producto, c.nombre AS categoria,
       pr.nombre AS proveedor, pr.pais
FROM productos p
JOIN categorias  c  ON c.id  = p.categoria_id
JOIN proveedores pr ON pr.id = p.proveedor_id
ORDER BY categoria, producto;

-- 3.3 Pedidos con el nombre del cliente que los hizo.
SELECT pe.id AS pedido, pe.fecha, pe.estatus, cl.nombre AS cliente
FROM pedidos pe
JOIN clientes cl ON cl.id = pe.cliente_id
ORDER BY pe.fecha;

-- 3.4 Clientes que NUNCA han hecho un pedido.
-- LEFT JOIN conserva todos los clientes; los que no tienen pedido traen NULL.
SELECT cl.id, cl.nombre
FROM clientes cl
LEFT JOIN pedidos pe ON pe.cliente_id = cl.id
WHERE pe.id IS NULL;

-- 3.5 Productos que nunca se han vendido.
SELECT p.id, p.nombre
FROM productos p
LEFT JOIN detalle_pedido d ON d.producto_id = p.id
WHERE d.id IS NULL;

-- 3.6 Detalle completo del pedido número 1: producto, cantidad, precio y subtotal.
SELECT pr.nombre AS producto, d.cantidad, d.precio_unitario,
       d.cantidad * d.precio_unitario AS subtotal
FROM detalle_pedido d
JOIN productos pr ON pr.id = d.producto_id
WHERE d.pedido_id = 1;

-- 3.7 Total de cada pedido junto con el cliente (4 tablas con GROUP BY).
SELECT pe.id AS pedido, cl.nombre AS cliente, pe.estatus,
       SUM(d.cantidad * d.precio_unitario) AS total
FROM pedidos pe
JOIN clientes cl       ON cl.id = pe.cliente_id
JOIN detalle_pedido d  ON d.pedido_id = pe.id
GROUP BY pe.id, cl.nombre, pe.estatus
ORDER BY total DESC;

-- 3.8 Ventas por categoría (sin pedidos cancelados).
SELECT c.nombre AS categoria,
       SUM(d.cantidad)                      AS unidades,
       SUM(d.cantidad * d.precio_unitario)  AS ventas
FROM detalle_pedido d
JOIN pedidos pe   ON pe.id = d.pedido_id
JOIN productos p  ON p.id  = d.producto_id
JOIN categorias c ON c.id  = p.categoria_id
WHERE pe.estatus <> 'cancelado'
GROUP BY c.nombre
ORDER BY ventas DESC;

-- 3.9 Ventas por ciudad del cliente (sin cancelados).
SELECT cl.ciudad, SUM(d.cantidad * d.precio_unitario) AS ventas
FROM clientes cl
JOIN pedidos pe       ON pe.cliente_id = cl.id
JOIN detalle_pedido d ON d.pedido_id   = pe.id
WHERE pe.estatus <> 'cancelado'
GROUP BY cl.ciudad
ORDER BY ventas DESC;

-- 3.10 Auto-join: parejas de clientes que viven en la misma ciudad.
-- a.id < b.id evita repetir la pareja (A,B) y (B,A) y a alguien consigo mismo.
SELECT a.nombre AS cliente_1, b.nombre AS cliente_2, a.ciudad
FROM clientes a
JOIN clientes b ON a.ciudad = b.ciudad AND a.id < b.id
ORDER BY a.ciudad, cliente_1;

-- 3.11 FULL OUTER JOIN: todas las categorías y todos los productos, aunque no coincidan.
-- MySQL no tiene FULL OUTER JOIN; se simula con UNION de un LEFT y un RIGHT JOIN.
SELECT c.nombre AS categoria, p.nombre AS producto
FROM categorias c LEFT JOIN productos p ON p.categoria_id = c.id
UNION
SELECT c.nombre, p.nombre
FROM categorias c RIGHT JOIN productos p ON p.categoria_id = c.id
ORDER BY categoria, producto;

-- 3.12 Proveedores y cuántos productos distintos les hemos comprado,
-- incluyendo proveedores con 0 productos.
SELECT pr.nombre AS proveedor, pr.pais, COUNT(p.id) AS productos
FROM proveedores pr
LEFT JOIN productos p ON p.proveedor_id = pr.id
GROUP BY pr.id, pr.nombre, pr.pais
ORDER BY productos DESC;
