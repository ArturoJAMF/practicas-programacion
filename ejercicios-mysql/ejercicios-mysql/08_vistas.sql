-- =====================================================================
-- 08 · VISTAS (VIEWS)
-- Una vista es una consulta guardada con nombre que se usa como tabla.
-- Conceptos: CREATE VIEW, CREATE OR REPLACE VIEW, vistas sobre vistas,
--            ALTER/DROP VIEW, SHOW FULL TABLES.
-- =====================================================================
SET NAMES utf8mb4;
USE tienda;

-- 8.1 Vista del catálogo: producto, categoría, proveedor, precio y stock.
CREATE OR REPLACE VIEW v_catalogo AS
SELECT p.id, p.nombre AS producto, c.nombre AS categoria,
       pr.nombre AS proveedor, p.precio_venta, p.stock
FROM productos p
JOIN categorias  c  ON c.id  = p.categoria_id
JOIN proveedores pr ON pr.id = p.proveedor_id
WHERE p.activo = 1;

-- Se usa igual que una tabla:
SELECT * FROM v_catalogo WHERE categoria = 'Audio' ORDER BY precio_venta;

-- 8.2 Vista de líneas de venta con su subtotal (sin cancelados).
CREATE OR REPLACE VIEW v_lineas_venta AS
SELECT pe.id AS pedido_id, pe.fecha, pe.cliente_id,
       d.producto_id, d.cantidad, d.precio_unitario,
       d.cantidad * d.precio_unitario AS subtotal
FROM pedidos pe
JOIN detalle_pedido d ON d.pedido_id = pe.id
WHERE pe.estatus <> 'cancelado';

-- 8.3 Vista basada en otra vista: resumen por pedido.
CREATE OR REPLACE VIEW v_resumen_pedidos AS
SELECT v.pedido_id, v.fecha, cl.nombre AS cliente,
       SUM(v.cantidad) AS articulos,
       SUM(v.subtotal) AS total
FROM v_lineas_venta v
JOIN clientes cl ON cl.id = v.cliente_id
GROUP BY v.pedido_id, v.fecha, cl.nombre;

SELECT * FROM v_resumen_pedidos ORDER BY total DESC LIMIT 5;

-- 8.4 Vista de clientes valiosos: los que han gastado más de $1,500.
CREATE OR REPLACE VIEW v_clientes_valiosos AS
SELECT cliente, COUNT(*) AS pedidos, SUM(total) AS gasto_total
FROM v_resumen_pedidos
GROUP BY cliente
HAVING SUM(total) > 1500;

SELECT * FROM v_clientes_valiosos ORDER BY gasto_total DESC;

-- 8.5 Vista de ventas por mes, lista para un reporte.
CREATE OR REPLACE VIEW v_ventas_mensuales AS
SELECT DATE_FORMAT(fecha, '%Y-%m') AS mes,
       COUNT(DISTINCT pedido_id)   AS pedidos,
       SUM(subtotal)               AS ventas
FROM v_lineas_venta
GROUP BY DATE_FORMAT(fecha, '%Y-%m');

SELECT * FROM v_ventas_mensuales ORDER BY mes;

-- 8.6 Ver qué vistas existen y cómo se definió una.
SHOW FULL TABLES WHERE Table_type = 'VIEW';
SHOW CREATE VIEW v_catalogo;

-- 8.7 Modifica una vista (CREATE OR REPLACE): agrega el margen al catálogo.
CREATE OR REPLACE VIEW v_catalogo AS
SELECT p.id, p.nombre AS producto, c.nombre AS categoria,
       pr.nombre AS proveedor, p.precio_venta, p.stock,
       p.precio_venta - p.precio_costo AS margen
FROM productos p
JOIN categorias  c  ON c.id  = p.categoria_id
JOIN proveedores pr ON pr.id = p.proveedor_id
WHERE p.activo = 1;

SELECT producto, precio_venta, margen FROM v_catalogo ORDER BY margen DESC LIMIT 3;

-- 8.8 Eliminar vistas (déjalo comentado si quieres conservarlas para otros ejercicios):
-- DROP VIEW IF EXISTS v_clientes_valiosos, v_ventas_mensuales, v_resumen_pedidos, v_lineas_venta, v_catalogo;
