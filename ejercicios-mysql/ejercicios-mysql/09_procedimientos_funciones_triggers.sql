-- =====================================================================
-- 09 · FUNCIONES, PROCEDIMIENTOS ALMACENADOS Y TRIGGERS
-- Conceptos: CREATE FUNCTION, CREATE PROCEDURE (IN / OUT), variables,
--            IF, WHILE, SIGNAL (errores propios), CREATE TRIGGER, DELIMITER.
-- IMPORTANTE: este archivo usa DELIMITER. Funciona en el cliente "mysql"
-- y en MySQL Workbench (ejecuta todo el script con el rayo ⚡).
-- Algunas extensiones de VS Code no soportan DELIMITER.
-- Se trabaja con la copia practica_productos para no tocar los datos reales.
-- =====================================================================
SET NAMES utf8mb4;
USE tienda;

DROP TABLE IF EXISTS bitacora_precios;
DROP TABLE IF EXISTS practica_productos;
DROP FUNCTION  IF EXISTS fn_margen_pct;
DROP FUNCTION  IF EXISTS fn_total_pedido;
DROP PROCEDURE IF EXISTS sp_pedidos_de_cliente;
DROP PROCEDURE IF EXISTS sp_ajustar_precios;
DROP PROCEDURE IF EXISTS sp_baja_stock;
DROP PROCEDURE IF EXISTS sp_tabla_multiplicar;

CREATE TABLE practica_productos LIKE productos;
INSERT INTO practica_productos SELECT * FROM productos;

CREATE TABLE bitacora_precios (
  id            INT AUTO_INCREMENT PRIMARY KEY,
  producto_id   INT           NOT NULL,
  precio_anterior DECIMAL(10,2) NOT NULL,
  precio_nuevo    DECIMAL(10,2) NOT NULL,
  cambiado_en   DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP
);

DELIMITER $$

-- 9.1 FUNCIÓN: margen porcentual sobre el costo.
CREATE FUNCTION fn_margen_pct(costo DECIMAL(10,2), venta DECIMAL(10,2))
RETURNS DECIMAL(6,1)
DETERMINISTIC
BEGIN
  IF costo = 0 THEN
    RETURN NULL;
  END IF;
  RETURN ROUND((venta - costo) / costo * 100, 1);
END$$

-- 9.2 FUNCIÓN: total de un pedido (consulta la base de datos).
CREATE FUNCTION fn_total_pedido(p_pedido INT)
RETURNS DECIMAL(10,2)
READS SQL DATA
BEGIN
  DECLARE v_total DECIMAL(10,2);
  SELECT IFNULL(SUM(cantidad * precio_unitario), 0)
    INTO v_total
    FROM detalle_pedido
   WHERE pedido_id = p_pedido;
  RETURN v_total;
END$$

-- 9.3 PROCEDIMIENTO: pedidos de un cliente con su total.
CREATE PROCEDURE sp_pedidos_de_cliente(IN p_cliente INT)
BEGIN
  SELECT p.id AS pedido, p.fecha, p.estatus, fn_total_pedido(p.id) AS total
  FROM pedidos p
  WHERE p.cliente_id = p_cliente
  ORDER BY p.fecha;
END$$

-- 9.4 PROCEDIMIENTO con parámetro de SALIDA (OUT):
--     sube o baja el precio de venta de una categoría y devuelve cuántas filas cambió.
CREATE PROCEDURE sp_ajustar_precios(IN p_categoria INT, IN p_porcentaje DECIMAL(5,2), OUT p_filas INT)
BEGIN
  UPDATE practica_productos
     SET precio_venta = ROUND(precio_venta * (1 + p_porcentaje / 100), 2)
   WHERE categoria_id = p_categoria;
  SET p_filas = ROW_COUNT();
END$$

-- 9.5 PROCEDIMIENTO con validación: baja stock y lanza un error propio si no alcanza.
CREATE PROCEDURE sp_baja_stock(IN p_producto INT, IN p_cantidad INT)
BEGIN
  DECLARE v_stock INT;
  SELECT stock INTO v_stock FROM practica_productos WHERE id = p_producto;

  IF v_stock IS NULL THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'El producto no existe';
  ELSEIF v_stock < p_cantidad THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Stock insuficiente';
  END IF;

  UPDATE practica_productos SET stock = stock - p_cantidad WHERE id = p_producto;
END$$

-- 9.6 PROCEDIMIENTO con ciclo WHILE: tabla de multiplicar.
CREATE PROCEDURE sp_tabla_multiplicar(IN p_numero INT)
BEGIN
  DECLARE i INT DEFAULT 1;
  DROP TEMPORARY TABLE IF EXISTS tmp_tabla;
  CREATE TEMPORARY TABLE tmp_tabla (operacion VARCHAR(30), resultado INT);
  WHILE i <= 10 DO
    INSERT INTO tmp_tabla VALUES (CONCAT(p_numero, ' x ', i), p_numero * i);
    SET i = i + 1;
  END WHILE;
  SELECT * FROM tmp_tabla;
  DROP TEMPORARY TABLE tmp_tabla;
END$$

-- 9.7 TRIGGER BEFORE INSERT: impide guardar un producto que se venda por debajo del costo.
CREATE TRIGGER trg_precio_valido
BEFORE INSERT ON practica_productos
FOR EACH ROW
BEGIN
  IF NEW.precio_venta < NEW.precio_costo THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'El precio de venta no puede ser menor al costo';
  END IF;
END$$

-- 9.8 TRIGGER AFTER UPDATE: guarda en la bitácora cada cambio de precio.
CREATE TRIGGER trg_bitacora_precio
AFTER UPDATE ON practica_productos
FOR EACH ROW
BEGIN
  IF OLD.precio_venta <> NEW.precio_venta THEN
    INSERT INTO bitacora_precios (producto_id, precio_anterior, precio_nuevo)
    VALUES (OLD.id, OLD.precio_venta, NEW.precio_venta);
  END IF;
END$$

DELIMITER ;

-- ------------------------- PRUEBAS -------------------------

-- Función 9.1 usada en una consulta
SELECT nombre, precio_costo, precio_venta, fn_margen_pct(precio_costo, precio_venta) AS margen_pct
FROM productos
ORDER BY margen_pct DESC
LIMIT 3;

-- Función 9.2
SELECT fn_total_pedido(1) AS total_pedido_1;

-- Procedimiento 9.3
CALL sp_pedidos_de_cliente(1);

-- Procedimiento 9.4 con variable de sesión para recibir el OUT
CALL sp_ajustar_precios(1, 10, @filas);
SELECT @filas AS productos_ajustados;

-- El trigger 9.8 registró los cambios de precio:
SELECT producto_id, precio_anterior, precio_nuevo FROM bitacora_precios ORDER BY producto_id;

-- Procedimiento 9.5 (caso correcto)
CALL sp_baja_stock(1, 5);
SELECT id, stock FROM practica_productos WHERE id = 1;

-- Procedimiento 9.6
CALL sp_tabla_multiplicar(7);

-- Pruebas de errores (descomenta UNA a la vez; cada una DEBE fallar con tu mensaje):
-- CALL sp_baja_stock(1, 9999);   -- Stock insuficiente
-- CALL sp_baja_stock(999, 1);    -- El producto no existe
-- INSERT INTO practica_productos (nombre, categoria_id, proveedor_id, precio_costo, precio_venta)
-- VALUES ('Producto con pérdida', 1, 1, 100, 50);   -- lo detiene el trigger 9.7

-- Ver lo que existe
SHOW FUNCTION STATUS WHERE Db = 'tienda';
SHOW PROCEDURE STATUS WHERE Db = 'tienda';
SHOW TRIGGERS;

-- Limpieza (déjala comentada si quieres seguir probando)
-- DROP TABLE bitacora_precios; DROP TABLE practica_productos;
