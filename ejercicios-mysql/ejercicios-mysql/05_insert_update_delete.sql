-- =====================================================================
-- 05 · INSERT, UPDATE Y DELETE (manipulación de datos)
-- Para NO dañar los datos originales, aquí se trabaja sobre una copia:
-- la tabla practica_productos. El script se puede ejecutar varias veces.
-- Conceptos: INSERT (uno, varios, desde SELECT), UPDATE, UPDATE con JOIN,
--            DELETE, ON DUPLICATE KEY UPDATE, TRUNCATE.
-- =====================================================================
SET NAMES utf8mb4;
USE tienda;

DROP TABLE IF EXISTS practica_productos;
CREATE TABLE practica_productos LIKE productos;   -- misma estructura (sin llaves foráneas)
INSERT INTO practica_productos SELECT * FROM productos;

SELECT COUNT(*) AS filas_iniciales FROM practica_productos;

-- 5.1 Inserta un producto nuevo indicando las columnas.
INSERT INTO practica_productos (nombre, categoria_id, proveedor_id, precio_costo, precio_venta, stock)
VALUES ('Webcam Full HD', 4, 4, 160, 399, 20);

-- 5.2 Inserta varios productos en una sola instrucción.
INSERT INTO practica_productos (nombre, categoria_id, proveedor_id, precio_costo, precio_venta, stock)
VALUES ('Ventilador USB', 5, 3, 45, 129, 40),
       ('Humidificador Mini', 5, 3, 95, 259, 12),
       ('Espejo LED de Mesa', 6, 5, 70, 189, 25);

-- 5.3 INSERT ... SELECT: copia a la tabla los productos de la categoría 3
-- con otro nombre (agrega " (copia)").
INSERT INTO practica_productos (nombre, categoria_id, proveedor_id, precio_costo, precio_venta, stock)
SELECT CONCAT(nombre, ' (copia)'), categoria_id, proveedor_id, precio_costo, precio_venta, stock
FROM productos
WHERE categoria_id = 3;

SELECT COUNT(*) AS filas_despues_de_insertar FROM practica_productos;

-- 5.4 Actualiza UN producto: cambia el precio de venta del producto 1 a $369.
UPDATE practica_productos
SET precio_venta = 369
WHERE id = 1;
SELECT id, nombre, precio_venta FROM practica_productos WHERE id = 1;

-- 5.5 Actualiza VARIOS: sube 10% el precio de venta de la categoría 1 (Audio).
UPDATE practica_productos
SET precio_venta = ROUND(precio_venta * 1.10, 2)
WHERE categoria_id = 1;

-- 5.6 UPDATE con CASE: reabastece el stock según su nivel.
--     0 -> 50 unidades | menos de 10 -> +20 | el resto se queda igual.
UPDATE practica_productos
SET stock = CASE
              WHEN stock = 0  THEN 50
              WHEN stock < 10 THEN stock + 20
              ELSE stock
            END;

-- 5.7 UPDATE con JOIN: desactiva los productos de la categoría "Belleza".
UPDATE practica_productos pp
JOIN categorias c ON c.id = pp.categoria_id
SET pp.activo = 0
WHERE c.nombre = 'Belleza';

SELECT nombre, activo FROM practica_productos WHERE categoria_id = 6;

-- 5.8 DELETE con condición: borra los productos inactivos.
DELETE FROM practica_productos
WHERE activo = 0;

-- 5.9 DELETE con ORDER BY y LIMIT: borra los 2 productos más baratos.
DELETE FROM practica_productos
ORDER BY precio_venta ASC
LIMIT 2;

-- 5.10 Insertar o actualizar (upsert): como el id 1 ya existe, se actualiza
--      su stock; si no existiera, se insertaría.
INSERT INTO practica_productos (id, nombre, categoria_id, proveedor_id, precio_costo, precio_venta, stock)
VALUES (1, 'Audífonos Bluetooth TWS', 1, 1, 140, 369, 100)
ON DUPLICATE KEY UPDATE stock = VALUES(stock);
SELECT id, nombre, stock FROM practica_productos WHERE id = 1;

-- 5.11 Resultado final de la tabla de práctica.
SELECT id, nombre, precio_venta, stock, activo FROM practica_productos ORDER BY id;

-- 5.12 TRUNCATE vacía la tabla completa (más rápido que DELETE sin WHERE
--      y reinicia el AUTO_INCREMENT). OJO: no se puede deshacer.
TRUNCATE TABLE practica_productos;
SELECT COUNT(*) AS filas_tras_truncate FROM practica_productos;

-- Limpieza
DROP TABLE practica_productos;
