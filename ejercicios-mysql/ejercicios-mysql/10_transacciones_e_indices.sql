-- =====================================================================
-- 10 · TRANSACCIONES, ÍNDICES Y EXPLAIN
-- Parte A: transacciones (COMMIT, ROLLBACK, SAVEPOINT).
-- Parte B: índices y cómo comprobar con EXPLAIN que una consulta los usa.
-- Se usan tablas propias de práctica; los datos reales no se tocan.
-- =====================================================================
SET NAMES utf8mb4;
USE tienda;

-- ============================ PARTE A ============================
DROP TABLE IF EXISTS practica_cuentas;
CREATE TABLE practica_cuentas (
  id      INT AUTO_INCREMENT PRIMARY KEY,
  titular VARCHAR(50)   NOT NULL,
  saldo   DECIMAL(10,2) NOT NULL CHECK (saldo >= 0)
) ENGINE = InnoDB;   -- InnoDB es el motor que soporta transacciones

INSERT INTO practica_cuentas (titular, saldo) VALUES ('Ana', 1000), ('Luis', 500);

-- 10.1 Transferencia de $300 de Ana a Luis, confirmada con COMMIT.
START TRANSACTION;
UPDATE practica_cuentas SET saldo = saldo - 300 WHERE titular = 'Ana';
UPDATE practica_cuentas SET saldo = saldo + 300 WHERE titular = 'Luis';
COMMIT;
SELECT * FROM practica_cuentas;     -- Ana 700, Luis 800

-- 10.2 Otra transferencia, pero nos arrepentimos: ROLLBACK la deshace.
START TRANSACTION;
UPDATE practica_cuentas SET saldo = saldo - 500 WHERE titular = 'Ana';
SELECT * FROM practica_cuentas;     -- dentro de la transacción Ana tiene 200
ROLLBACK;
SELECT * FROM practica_cuentas;     -- todo vuelve a Ana 700, Luis 800

-- 10.3 SAVEPOINT: deshacer solo una parte de la transacción.
START TRANSACTION;
UPDATE practica_cuentas SET saldo = saldo + 100 WHERE titular = 'Ana';    -- paso 1
SAVEPOINT despues_del_paso_1;
UPDATE practica_cuentas SET saldo = saldo + 999 WHERE titular = 'Luis';   -- paso 2 (error nuestro)
ROLLBACK TO SAVEPOINT despues_del_paso_1;                                  -- deshace solo el paso 2
COMMIT;
SELECT * FROM practica_cuentas;     -- Ana 800, Luis 800

-- 10.4 Atomicidad en la práctica: un pedido completo en una sola transacción.
--      Descuenta stock del producto 1 y registra el movimiento; si algo falla, se deshace todo.
--      (Se hace sobre una copia de productos y se revierte al final.)
DROP TABLE IF EXISTS practica_inventario;
CREATE TABLE practica_inventario LIKE productos;
INSERT INTO practica_inventario SELECT * FROM productos;

START TRANSACTION;
UPDATE practica_inventario SET stock = stock - 2 WHERE id = 1;
UPDATE practica_inventario SET stock = stock - 1 WHERE id = 5;
SELECT id, nombre, stock FROM practica_inventario WHERE id IN (1, 5);
ROLLBACK;   -- cambia a COMMIT para confirmar el "pedido"
SELECT id, nombre, stock FROM practica_inventario WHERE id IN (1, 5);

DROP TABLE practica_inventario;
DROP TABLE practica_cuentas;

-- ============================ PARTE B ============================
-- Se crea una tabla con 20,000 filas generadas con una CTE recursiva
-- para que la diferencia entre usar índice y no usarlo sea evidente.
DROP TABLE IF EXISTS practica_pedidos;
CREATE TABLE practica_pedidos (
  id         INT AUTO_INCREMENT PRIMARY KEY,
  cliente_id INT           NOT NULL,
  fecha      DATE          NOT NULL,
  total      DECIMAL(10,2) NOT NULL
);

SET SESSION cte_max_recursion_depth = 20000;
INSERT INTO practica_pedidos (cliente_id, fecha, total)
WITH RECURSIVE n AS (
  SELECT 1 AS i
  UNION ALL
  SELECT i + 1 FROM n WHERE i < 20000
)
SELECT 1 + (i MOD 500),
       DATE_ADD('2025-01-01', INTERVAL (i MOD 700) DAY),
       ROUND(100 + (i MOD 900), 2)
FROM n;

SELECT COUNT(*) AS filas FROM practica_pedidos;

-- 10.5 Sin índice: EXPLAIN muestra type = ALL (recorre TODA la tabla)
--      y rows ≈ 20000.
EXPLAIN SELECT * FROM practica_pedidos WHERE cliente_id = 123;

-- 10.6 Crea un índice sobre cliente_id y vuelve a mirar el plan:
--      ahora type = ref, key = idx_cliente y rows baja a ≈ 40.
CREATE INDEX idx_cliente ON practica_pedidos (cliente_id);
EXPLAIN SELECT * FROM practica_pedidos WHERE cliente_id = 123;

-- 10.7 Índice compuesto: sirve para filtrar por cliente Y por fecha a la vez.
--      Un índice (cliente_id, fecha) también cubre las búsquedas solo por cliente,
--      así que el índice simple anterior ya no hace falta y se elimina.
--      El orden importa: primero la columna de igualdad y luego la de rango.
DROP INDEX idx_cliente ON practica_pedidos;
CREATE INDEX idx_cliente_fecha ON practica_pedidos (cliente_id, fecha);
EXPLAIN SELECT * FROM practica_pedidos
WHERE cliente_id = 123 AND fecha BETWEEN '2025-06-01' AND '2025-12-31';
--      Resultado esperado: key = idx_cliente_fecha, type = range.

-- 10.8 Un índice NO se aprovecha si aplicas una función a la columna.
--      Mal:  WHERE YEAR(fecha) = 2025 AND MONTH(fecha) = 3   -> recorre toda la tabla (type = ALL)
--      Bien: WHERE fecha >= '2025-03-01' AND fecha < '2025-04-01' -> usa el índice (type = range)
CREATE INDEX idx_fecha ON practica_pedidos (fecha);
EXPLAIN SELECT * FROM practica_pedidos WHERE YEAR(fecha) = 2025 AND MONTH(fecha) = 3;
EXPLAIN SELECT * FROM practica_pedidos WHERE fecha >= '2025-03-01' AND fecha < '2025-04-01';

-- 10.9 Ver los índices de la tabla y eliminar uno.
SHOW INDEX FROM practica_pedidos;
DROP INDEX idx_fecha ON practica_pedidos;

-- 10.10 EXPLAIN ANALYZE ejecuta la consulta y muestra tiempos reales (MySQL 8.0.18+).
EXPLAIN ANALYZE SELECT * FROM practica_pedidos WHERE cliente_id = 123 AND fecha >= '2025-06-01';

-- Limpieza
DROP TABLE practica_pedidos;
