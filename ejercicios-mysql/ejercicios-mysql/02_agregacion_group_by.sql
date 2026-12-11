-- =====================================================================
-- 02 · FUNCIONES DE AGREGACIÓN, GROUP BY Y HAVING
-- Conceptos: COUNT, SUM, AVG, MIN, MAX, GROUP BY, HAVING, WHERE vs HAVING.
-- =====================================================================
SET NAMES utf8mb4;
USE tienda;

-- 2.1 ¿Cuántos productos hay? ¿Y cuántos clientes?
SELECT COUNT(*) AS total_productos FROM productos;
SELECT COUNT(*) AS total_clientes  FROM clientes;

-- 2.2 COUNT(*) cuenta filas; COUNT(columna) ignora los NULL.
-- ¿Cuántos clientes tienen teléfono?
SELECT COUNT(*) AS clientes, COUNT(telefono) AS con_telefono FROM clientes;

-- 2.3 Estadísticas de precios: mínimo, máximo y promedio de venta.
SELECT MIN(precio_venta)          AS mas_barato,
       MAX(precio_venta)          AS mas_caro,
       ROUND(AVG(precio_venta),2) AS promedio
FROM productos;

-- 2.4 Cuántos productos hay por categoría.
SELECT categoria_id, COUNT(*) AS productos
FROM productos
GROUP BY categoria_id;

-- 2.5 Valor del inventario (a costo) por categoría.
SELECT categoria_id,
       SUM(stock * precio_costo) AS valor_inventario
FROM productos
GROUP BY categoria_id
ORDER BY valor_inventario DESC;

-- 2.6 Categorías que tengan MÁS de 3 productos.
-- HAVING filtra grupos (después de agrupar); WHERE filtra filas (antes).
SELECT categoria_id, COUNT(*) AS productos
FROM productos
GROUP BY categoria_id
HAVING COUNT(*) > 3;

-- 2.7 Número de pedidos por estatus.
SELECT estatus, COUNT(*) AS pedidos
FROM pedidos
GROUP BY estatus
ORDER BY pedidos DESC;

-- 2.8 Número de clientes por ciudad, de mayor a menor.
SELECT ciudad, COUNT(*) AS clientes
FROM clientes
GROUP BY ciudad
ORDER BY clientes DESC, ciudad;

-- 2.9 Ventas totales (en dinero) sin contar pedidos cancelados.
SELECT SUM(d.cantidad * d.precio_unitario) AS ventas_totales
FROM detalle_pedido d
JOIN pedidos p ON p.id = d.pedido_id
WHERE p.estatus <> 'cancelado';

-- 2.10 Ventas por mes (sin cancelados).
SELECT DATE_FORMAT(p.fecha, '%Y-%m')           AS mes,
       COUNT(DISTINCT p.id)                    AS pedidos,
       SUM(d.cantidad * d.precio_unitario)     AS ventas
FROM pedidos p
JOIN detalle_pedido d ON d.pedido_id = p.id
WHERE p.estatus <> 'cancelado'
GROUP BY DATE_FORMAT(p.fecha, '%Y-%m')
ORDER BY mes;

-- 2.11 Productos más vendidos (unidades), top 5.
SELECT d.producto_id, SUM(d.cantidad) AS unidades
FROM detalle_pedido d
JOIN pedidos p ON p.id = d.pedido_id
WHERE p.estatus <> 'cancelado'
GROUP BY d.producto_id
ORDER BY unidades DESC
LIMIT 5;
