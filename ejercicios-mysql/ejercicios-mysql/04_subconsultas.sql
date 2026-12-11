-- =====================================================================
-- 04 · SUBCONSULTAS
-- Conceptos: subconsulta escalar, IN, EXISTS / NOT EXISTS, ALL,
--            subconsulta correlacionada, subconsulta en FROM (tabla derivada).
-- =====================================================================
SET NAMES utf8mb4;
USE tienda;

-- 4.1 Productos con precio de venta MAYOR al promedio general.
SELECT nombre, precio_venta
FROM productos
WHERE precio_venta > (SELECT AVG(precio_venta) FROM productos)
ORDER BY precio_venta DESC;

-- 4.2 El producto más caro (o los productos, si hay empate).
SELECT nombre, precio_venta
FROM productos
WHERE precio_venta = (SELECT MAX(precio_venta) FROM productos);

-- 4.3 Clientes que SÍ han hecho pedidos (con IN).
SELECT nombre
FROM clientes
WHERE id IN (SELECT cliente_id FROM pedidos);

-- 4.4 Clientes que NO han hecho pedidos (con NOT EXISTS).
-- Es preferible a NOT IN porque NOT IN falla si la subconsulta devuelve NULL.
SELECT nombre
FROM clientes c
WHERE NOT EXISTS (SELECT 1 FROM pedidos p WHERE p.cliente_id = c.id);

-- 4.5 Productos que se han vendido al menos una vez (con EXISTS).
SELECT nombre
FROM productos pr
WHERE EXISTS (SELECT 1 FROM detalle_pedido d WHERE d.producto_id = pr.id);

-- 4.6 Subconsulta correlacionada: cada producto con el promedio de precio
-- de SU categoría y la diferencia contra ese promedio.
SELECT p.nombre, p.precio_venta,
       (SELECT ROUND(AVG(p2.precio_venta), 2)
        FROM productos p2
        WHERE p2.categoria_id = p.categoria_id) AS promedio_categoria,
       p.precio_venta - (SELECT AVG(p2.precio_venta)
                         FROM productos p2
                         WHERE p2.categoria_id = p.categoria_id) AS diferencia
FROM productos p
ORDER BY p.categoria_id, diferencia DESC;

-- 4.7 Subconsulta en FROM (tabla derivada): promedio del total por pedido.
SELECT ROUND(AVG(t.total), 2) AS ticket_promedio
FROM (
    SELECT pedido_id, SUM(cantidad * precio_unitario) AS total
    FROM detalle_pedido
    GROUP BY pedido_id
) AS t;

-- 4.8 Clientes cuyo gasto total (sin cancelados) supera el gasto promedio por cliente.
SELECT g.cliente, g.gasto
FROM (
    SELECT cl.nombre AS cliente, SUM(d.cantidad * d.precio_unitario) AS gasto
    FROM clientes cl
    JOIN pedidos pe       ON pe.cliente_id = cl.id
    JOIN detalle_pedido d ON d.pedido_id   = pe.id
    WHERE pe.estatus <> 'cancelado'
    GROUP BY cl.id, cl.nombre
) AS g
WHERE g.gasto > (
    SELECT AVG(gasto) FROM (
        SELECT SUM(d.cantidad * d.precio_unitario) AS gasto
        FROM pedidos pe
        JOIN detalle_pedido d ON d.pedido_id = pe.id
        WHERE pe.estatus <> 'cancelado'
        GROUP BY pe.cliente_id
    ) AS x
)
ORDER BY g.gasto DESC;

-- 4.9 Productos más caros que TODOS los productos de la categoría 5 (Hogar).
SELECT nombre, precio_venta
FROM productos
WHERE precio_venta > ALL (SELECT precio_venta FROM productos WHERE categoria_id = 5)
ORDER BY precio_venta;

-- 4.10 Pedidos cuyo total es mayor que el total del pedido número 1.
SELECT pedido_id, SUM(cantidad * precio_unitario) AS total
FROM detalle_pedido
GROUP BY pedido_id
HAVING total > (SELECT SUM(cantidad * precio_unitario)
                FROM detalle_pedido WHERE pedido_id = 1)
ORDER BY total DESC;
