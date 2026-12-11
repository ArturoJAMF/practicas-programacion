-- =====================================================================
-- 06 · DDL: CREAR Y MODIFICAR TABLAS Y RESTRICCIONES
-- Conceptos: CREATE TABLE, tipos de datos, PRIMARY KEY, FOREIGN KEY,
--            UNIQUE, CHECK, DEFAULT, ALTER TABLE, DROP, DESCRIBE.
-- Se crea la tabla "resenas" (opiniones de clientes sobre productos).
-- =====================================================================
SET NAMES utf8mb4;
USE tienda;

DROP TABLE IF EXISTS resenas;

-- 6.1 Crea la tabla resenas con:
--   · llave primaria autoincremental
--   · llaves foráneas a clientes y productos
--   · calificación de 1 a 5 (CHECK)
--   · un cliente solo puede reseñar un producto una vez (UNIQUE)
--   · fecha con valor por defecto
CREATE TABLE resenas (
  id            INT AUTO_INCREMENT PRIMARY KEY,
  cliente_id    INT          NOT NULL,
  producto_id   INT          NOT NULL,
  calificacion  TINYINT      NOT NULL,
  comentario    VARCHAR(255) NULL,
  fecha         DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_res_cliente  FOREIGN KEY (cliente_id)  REFERENCES clientes (id)  ON DELETE CASCADE,
  CONSTRAINT fk_res_producto FOREIGN KEY (producto_id) REFERENCES productos (id) ON DELETE CASCADE,
  CONSTRAINT ck_calificacion CHECK (calificacion BETWEEN 1 AND 5),
  CONSTRAINT uq_cliente_producto UNIQUE (cliente_id, producto_id)
);

-- 6.2 Revisa la estructura.
DESCRIBE resenas;
SHOW CREATE TABLE resenas;

-- 6.3 Inserta reseñas de prueba.
INSERT INTO resenas (cliente_id, producto_id, calificacion, comentario) VALUES
  (1, 1, 5, 'Excelente sonido y batería.'),
  (2, 1, 4, 'Buenos, pero tardaron en llegar.'),
  (3, 5, 5, 'Carga muy rápido.'),
  (1, 12, 3, NULL);

-- 6.4 Prueba las restricciones. Cada una de estas instrucciones DEBE dar error;
--     quita los "--" de UNA a la vez para verlo (si no, el script se detiene).
-- INSERT INTO resenas (cliente_id, producto_id, calificacion) VALUES (1, 1, 2);   -- UNIQUE: ya reseñó ese producto
-- INSERT INTO resenas (cliente_id, producto_id, calificacion) VALUES (3, 2, 9);   -- CHECK: calificación fuera de 1 a 5
-- INSERT INTO resenas (cliente_id, producto_id, calificacion) VALUES (999, 2, 4); -- FOREIGN KEY: cliente inexistente

-- 6.5 Agrega una columna: si la reseña fue de compra verificada.
ALTER TABLE resenas ADD COLUMN compra_verificada TINYINT(1) NOT NULL DEFAULT 0 AFTER comentario;

-- 6.6 Cambia el tamaño del comentario a 500 caracteres.
ALTER TABLE resenas MODIFY COLUMN comentario VARCHAR(500) NULL;

-- 6.7 Renombra la columna "fecha" a "creada_en".
ALTER TABLE resenas RENAME COLUMN fecha TO creada_en;

-- 6.8 Agrega un índice para buscar rápido por producto.
ALTER TABLE resenas ADD INDEX idx_producto (producto_id);

-- 6.9 Elimina la columna compra_verificada.
ALTER TABLE resenas DROP COLUMN compra_verificada;

-- 6.10 Revisa el resultado final y los índices.
DESCRIBE resenas;
SHOW INDEX FROM resenas;
SELECT * FROM resenas;

-- 6.11 Al borrar un cliente se borran sus reseñas (ON DELETE CASCADE).
--      Se prueba dentro de una transacción y se deshace con ROLLBACK.
START TRANSACTION;
DELETE FROM resenas WHERE cliente_id = 1;
SELECT COUNT(*) AS resenas_sin_cliente_1 FROM resenas;
ROLLBACK;
SELECT COUNT(*) AS resenas_tras_rollback FROM resenas;

-- Limpieza: DROP TABLE elimina la tabla y sus datos.
DROP TABLE resenas;
