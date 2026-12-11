-- =====================================================================
-- 07 · FUNCIONES DE TEXTO, NÚMEROS, FECHAS Y CONDICIONALES
-- Conceptos: CONCAT, UPPER, SUBSTRING_INDEX, ROUND, DATE_FORMAT, DATEDIFF,
--            TIMESTAMPDIFF, CASE, IF, IFNULL / COALESCE, NULLIF.
-- Se usa una fecha fija ('2026-12-31') en vez de CURDATE() para que el
-- resultado sea siempre el mismo.
-- =====================================================================
SET NAMES utf8mb4;
USE tienda;

-- 7.1 Nombre del cliente en mayúsculas y cuántos caracteres tiene.
SELECT nombre, UPPER(nombre) AS mayusculas, CHAR_LENGTH(nombre) AS longitud
FROM clientes;

-- 7.2 Dominio del correo (lo que va después de la arroba).
SELECT correo, SUBSTRING_INDEX(correo, '@', -1) AS dominio FROM clientes;

-- 7.3 Primer nombre de cada cliente.
SELECT nombre, SUBSTRING_INDEX(nombre, ' ', 1) AS primer_nombre FROM clientes;

-- 7.4 Etiqueta de producto: "Nombre (Categoría) - $precio".
SELECT CONCAT(p.nombre, ' (', c.nombre, ') - $', FORMAT(p.precio_venta, 2)) AS etiqueta
FROM productos p
JOIN categorias c ON c.id = p.categoria_id;

-- 7.5 Reemplaza "Bluetooth" por "BT" en los nombres de producto.
SELECT nombre, REPLACE(nombre, 'Bluetooth', 'BT') AS nombre_corto
FROM productos
WHERE nombre LIKE '%Bluetooth%';

-- 7.6 Margen porcentual sobre el costo, redondeado a 1 decimal.
SELECT nombre,
       precio_costo, precio_venta,
       ROUND((precio_venta - precio_costo) / precio_costo * 100, 1) AS margen_pct
FROM productos
ORDER BY margen_pct DESC
LIMIT 5;

-- 7.7 Redondeos: ROUND (normal), CEIL (hacia arriba), FLOOR (hacia abajo).
SELECT 12.567 AS valor, ROUND(12.567, 1) AS redondeo,
       CEIL(12.567) AS techo, FLOOR(12.567) AS piso;

-- 7.8 Pedidos del primer trimestre de 2026.
SELECT id, fecha, estatus
FROM pedidos
WHERE fecha BETWEEN '2026-01-01' AND '2026-03-31'
ORDER BY fecha;

-- 7.9 Año, mes y nombre del día de cada pedido (en español).
SET lc_time_names = 'es_MX';
SELECT id, fecha,
       YEAR(fecha)       AS anio,
       MONTH(fecha)      AS mes,
       MONTHNAME(fecha)  AS nombre_mes,
       DAYNAME(fecha)    AS dia_semana
FROM pedidos
ORDER BY fecha
LIMIT 8;

-- 7.10 Días que pasaron desde cada pedido hasta el 31/12/2026.
SELECT id, fecha, DATEDIFF('2026-12-31', fecha) AS dias_transcurridos
FROM pedidos
ORDER BY dias_transcurridos DESC
LIMIT 5;

-- 7.11 Antigüedad de cada cliente en meses al 31/12/2026.
SELECT nombre, fecha_registro,
       TIMESTAMPDIFF(MONTH, fecha_registro, '2026-12-31') AS meses_como_cliente
FROM clientes
ORDER BY meses_como_cliente DESC;

-- 7.12 Fecha estimada de entrega: 7 días después de cada pedido pendiente.
SELECT id, fecha, DATE_ADD(fecha, INTERVAL 7 DAY) AS entrega_estimada
FROM pedidos
WHERE estatus = 'pendiente';

-- 7.13 CASE: clasifica los productos por precio de venta.
SELECT nombre, precio_venta,
       CASE
         WHEN precio_venta < 150 THEN 'Económico'
         WHEN precio_venta < 350 THEN 'Medio'
         ELSE 'Premium'
       END AS segmento
FROM productos
ORDER BY precio_venta;

-- 7.14 IF y IFNULL: indica si hay stock y muestra "Sin teléfono" cuando es NULL.
SELECT nombre, IFNULL(telefono, 'Sin teléfono') AS telefono FROM clientes;
SELECT nombre, stock, IF(stock > 0, 'Disponible', 'Agotado') AS disponibilidad FROM productos;

-- 7.15 COALESCE devuelve el primer valor que no sea NULL.
SELECT nombre, COALESCE(telefono, correo) AS contacto FROM clientes;

-- 7.16 NULLIF evita la división entre cero: devuelve NULL si el divisor es 0.
SELECT nombre, stock,
       ROUND(1000 / NULLIF(stock, 0), 2) AS pedidos_de_1000_por_unidad
FROM productos
ORDER BY stock
LIMIT 4;

-- 7.17 Conteo condicional: pedidos entregados y cancelados en UNA sola fila.
SELECT SUM(estatus = 'entregado') AS entregados,
       SUM(estatus = 'cancelado') AS cancelados,
       COUNT(*)                   AS total
FROM pedidos;
