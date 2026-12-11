-- =====================================================================
-- 11 · CTE Y FUNCIONES DE VENTANA  (MySQL 8.0 o superior)
-- Conceptos: WITH (CTE), CTE múltiples, CTE recursiva, ROW_NUMBER, RANK,
--            DENSE_RANK, PARTITION BY, SUM() OVER (acumulados), LAG, NTILE.
-- =====================================================================
SET NAMES utf8mb4;
USE tienda;

-- 11.1 CTE simple: clientes que gastaron más de $3,000 (sin cancelados).
WITH gasto AS (
  SELECT pe.cliente_id, SUM(d.cantidad * d.precio_unitario) AS total
  FROM pedidos pe
  JOIN detalle_pedido d ON d.pedido_id = pe.id
  WHERE pe.estatus <> 'cancelado'
  GROUP BY pe.cliente_id
)
SELECT cl.nombre, g.total
FROM gasto g
JOIN clientes cl ON cl.id = g.cliente_id
WHERE g.total > 3000
ORDER BY g.total DESC;

-- 11.2 Varias CTE encadenadas: ticket promedio por ciudad.
WITH total_pedido AS (
  SELECT pe.id, pe.cliente_id, SUM(d.cantidad * d.precio_unitario) AS total
  FROM pedidos pe
  JOIN detalle_pedido d ON d.pedido_id = pe.id
  WHERE pe.estatus <> 'cancelado'
  GROUP BY pe.id, pe.cliente_id
),
por_ciudad AS (
  SELECT cl.ciudad, COUNT(*) AS pedidos, AVG(t.total) AS ticket_promedio
  FROM total_pedido t
  JOIN clientes cl ON cl.id = t.cliente_id
  GROUP BY cl.ciudad
)
SELECT ciudad, pedidos, ROUND(ticket_promedio, 2) AS ticket_promedio
FROM por_ciudad
ORDER BY ticket_promedio DESC;

-- 11.3 CTE recursiva: calendario de los 12 meses de 2026 con sus ventas,
--      mostrando 0 en los meses sin ventas (algo que un GROUP BY normal no muestra).
WITH RECURSIVE meses AS (
  SELECT DATE('2026-01-01') AS mes
  UNION ALL
  SELECT DATE_ADD(mes, INTERVAL 1 MONTH) FROM meses WHERE mes < '2026-12-01'
),
ventas AS (
  SELECT DATE_FORMAT(pe.fecha, '%Y-%m-01') AS mes, SUM(d.cantidad * d.precio_unitario) AS total
  FROM pedidos pe
  JOIN detalle_pedido d ON d.pedido_id = pe.id
  WHERE pe.estatus <> 'cancelado'
  GROUP BY DATE_FORMAT(pe.fecha, '%Y-%m-01')
)
SELECT DATE_FORMAT(m.mes, '%Y-%m') AS mes, IFNULL(v.total, 0) AS ventas
FROM meses m
LEFT JOIN ventas v ON v.mes = m.mes
ORDER BY m.mes;

-- 11.4 ROW_NUMBER, RANK y DENSE_RANK: ranking de precio dentro de cada categoría.
SELECT c.nombre AS categoria, p.nombre AS producto, p.precio_venta,
       ROW_NUMBER() OVER (PARTITION BY p.categoria_id ORDER BY p.precio_venta DESC) AS fila,
       RANK()       OVER (PARTITION BY p.categoria_id ORDER BY p.precio_venta DESC) AS rango,
       DENSE_RANK() OVER (PARTITION BY p.categoria_id ORDER BY p.precio_venta DESC) AS rango_denso
FROM productos p
JOIN categorias c ON c.id = p.categoria_id
ORDER BY c.nombre, fila;

-- 11.5 El producto MÁS CARO de cada categoría (ventana + filtro con CTE).
WITH ranking AS (
  SELECT p.categoria_id, p.nombre, p.precio_venta,
         ROW_NUMBER() OVER (PARTITION BY p.categoria_id ORDER BY p.precio_venta DESC) AS pos
  FROM productos p
)
SELECT c.nombre AS categoria, r.nombre AS producto_mas_caro, r.precio_venta
FROM ranking r
JOIN categorias c ON c.id = r.categoria_id
WHERE r.pos = 1
ORDER BY c.nombre;

-- 11.6 Ventas mensuales con TOTAL ACUMULADO y % sobre el total del año.
WITH mensual AS (
  SELECT DATE_FORMAT(pe.fecha, '%Y-%m') AS mes, SUM(d.cantidad * d.precio_unitario) AS ventas
  FROM pedidos pe
  JOIN detalle_pedido d ON d.pedido_id = pe.id
  WHERE pe.estatus <> 'cancelado'
  GROUP BY DATE_FORMAT(pe.fecha, '%Y-%m')
)
SELECT mes, ventas,
       SUM(ventas) OVER (ORDER BY mes) AS acumulado,
       ROUND(ventas / SUM(ventas) OVER () * 100, 1) AS porcentaje_del_total
FROM mensual
ORDER BY mes;

-- 11.7 LAG: compara cada mes contra el mes anterior.
WITH mensual AS (
  SELECT DATE_FORMAT(pe.fecha, '%Y-%m') AS mes, SUM(d.cantidad * d.precio_unitario) AS ventas
  FROM pedidos pe
  JOIN detalle_pedido d ON d.pedido_id = pe.id
  WHERE pe.estatus <> 'cancelado'
  GROUP BY DATE_FORMAT(pe.fecha, '%Y-%m')
)
SELECT mes, ventas,
       LAG(ventas) OVER (ORDER BY mes)           AS mes_anterior,
       ventas - LAG(ventas) OVER (ORDER BY mes)  AS cambio
FROM mensual
ORDER BY mes;

-- 11.8 NTILE: divide a los clientes en 4 grupos (cuartiles) según su gasto.
WITH gasto AS (
  SELECT pe.cliente_id, SUM(d.cantidad * d.precio_unitario) AS total
  FROM pedidos pe
  JOIN detalle_pedido d ON d.pedido_id = pe.id
  WHERE pe.estatus <> 'cancelado'
  GROUP BY pe.cliente_id
)
SELECT cl.nombre, g.total,
       NTILE(4) OVER (ORDER BY g.total DESC) AS cuartil   -- 1 = los que más gastan
FROM gasto g
JOIN clientes cl ON cl.id = g.cliente_id
ORDER BY g.total DESC;

-- 11.9 Primer pedido de cada cliente (con ROW_NUMBER).
WITH ordenados AS (
  SELECT pe.*, ROW_NUMBER() OVER (PARTITION BY pe.cliente_id ORDER BY pe.fecha, pe.id) AS n
  FROM pedidos pe
)
SELECT cl.nombre, o.id AS primer_pedido, o.fecha
FROM ordenados o
JOIN clientes cl ON cl.id = o.cliente_id
WHERE o.n = 1
ORDER BY o.fecha;
