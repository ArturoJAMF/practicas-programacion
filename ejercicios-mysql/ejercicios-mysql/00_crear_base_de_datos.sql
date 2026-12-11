-- =====================================================================
-- 00 · CREAR LA BASE DE DATOS DE PRÁCTICA  (tienda)
-- Ejecuta este script PRIMERO. Se puede volver a ejecutar cuando quieras:
-- borra y recrea todo para dejar los datos como al inicio.
-- Compatible con MySQL 8.0 o superior.
--
-- Modelo (tienda en línea):
--   categorias (1) ──< productos >── (1) proveedores
--   clientes   (1) ──< pedidos (1) ──< detalle_pedido >── (1) productos
-- =====================================================================
SET NAMES utf8mb4;

DROP DATABASE IF EXISTS tienda;
CREATE DATABASE tienda CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;
USE tienda;

CREATE TABLE categorias (
  id     INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(60) NOT NULL UNIQUE
);

CREATE TABLE proveedores (
  id     INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(80) NOT NULL,
  pais   VARCHAR(40) NOT NULL
);

CREATE TABLE productos (
  id            INT AUTO_INCREMENT PRIMARY KEY,
  nombre        VARCHAR(100)  NOT NULL,
  categoria_id  INT           NOT NULL,
  proveedor_id  INT           NOT NULL,
  precio_costo  DECIMAL(10,2) NOT NULL,
  precio_venta  DECIMAL(10,2) NOT NULL,
  stock         INT           NOT NULL DEFAULT 0,
  activo        TINYINT(1)    NOT NULL DEFAULT 1,
  CONSTRAINT fk_prod_categoria FOREIGN KEY (categoria_id) REFERENCES categorias (id),
  CONSTRAINT fk_prod_proveedor FOREIGN KEY (proveedor_id) REFERENCES proveedores (id),
  CONSTRAINT ck_precio CHECK (precio_venta >= precio_costo),
  CONSTRAINT ck_stock  CHECK (stock >= 0)
);

CREATE TABLE clientes (
  id             INT AUTO_INCREMENT PRIMARY KEY,
  nombre         VARCHAR(100) NOT NULL,
  correo         VARCHAR(120) NOT NULL UNIQUE,
  telefono       VARCHAR(20)  NULL,
  ciudad         VARCHAR(60)  NOT NULL,
  estado         VARCHAR(60)  NOT NULL,
  fecha_registro DATE         NOT NULL
);

CREATE TABLE pedidos (
  id         INT AUTO_INCREMENT PRIMARY KEY,
  cliente_id INT  NOT NULL,
  fecha      DATE NOT NULL,
  estatus    ENUM('pendiente','pagado','enviado','entregado','cancelado') NOT NULL DEFAULT 'pendiente',
  CONSTRAINT fk_ped_cliente FOREIGN KEY (cliente_id) REFERENCES clientes (id)
);

CREATE TABLE detalle_pedido (
  id              INT AUTO_INCREMENT PRIMARY KEY,
  pedido_id       INT           NOT NULL,
  producto_id     INT           NOT NULL,
  cantidad        INT           NOT NULL CHECK (cantidad > 0),
  precio_unitario DECIMAL(10,2) NOT NULL,
  UNIQUE KEY uq_pedido_producto (pedido_id, producto_id),
  CONSTRAINT fk_det_pedido   FOREIGN KEY (pedido_id)   REFERENCES pedidos (id) ON DELETE CASCADE,
  CONSTRAINT fk_det_producto FOREIGN KEY (producto_id) REFERENCES productos (id)
);

INSERT INTO categorias (nombre) VALUES
  ('Audio'),
  ('Cargadores y cables'),
  ('Iluminación'),
  ('Accesorios de cómputo'),
  ('Hogar'),
  ('Belleza');

INSERT INTO proveedores (nombre, pais) VALUES
  ('Shenzhen Sound Co.', 'China'),
  ('Guangzhou Lumen Ltd.', 'China'),
  ('Yiwu Home Trading', 'China'),
  ('Dongguan Tech Parts', 'China'),
  ('Ningbo Beauty Supply', 'China'),
  ('Distribuidora del Bajío', 'México');

INSERT INTO productos (nombre, categoria_id, proveedor_id, precio_costo, precio_venta, stock, activo) VALUES
  ('Audífonos Bluetooth TWS', 1, 1, 140, 349, 35, 1),
  ('Bocina Bluetooth Portátil', 1, 1, 210, 499, 18, 1),
  ('Audífonos con Cable Manos Libres', 1, 1, 35, 99, 80, 1),
  ('Micrófono de Solapa USB', 1, 4, 90, 229, 0, 1),
  ('Cargador Rápido USB-C 20W', 2, 4, 70, 199, 60, 1),
  ('Cable USB-C a Lightning 1 m', 2, 4, 40, 129, 120, 1),
  ('Power Bank 10000 mAh', 2, 4, 180, 449, 22, 1),
  ('Cable HDMI 2 m', 2, 4, 55, 149, 45, 1),
  ('Lámpara LED de Escritorio', 3, 2, 110, 259, 14, 1),
  ('Tira LED RGB 5 m', 3, 2, 85, 219, 40, 1),
  ('Foco Inteligente WiFi', 3, 2, 65, 179, 3, 1),
  ('Mouse Inalámbrico', 4, 4, 95, 279, 50, 1),
  ('Teclado Mecánico Compacto', 4, 4, 380, 899, 9, 1),
  ('Soporte para Laptop de Aluminio', 4, 3, 150, 389, 17, 1),
  ('Hub USB de 4 Puertos', 4, 4, 75, 199, 0, 1),
  ('Organizador de Cables', 5, 3, 25, 79, 150, 1),
  ('Difusor de Aromas Ultrasónico', 5, 3, 120, 329, 11, 1),
  ('Termo de Acero 750 ml', 5, 6, 90, 249, 28, 1),
  ('Rizador de Pestañas Eléctrico', 6, 5, 60, 169, 33, 1),
  ('Set de Brochas de Maquillaje', 6, 5, 80, 219, 6, 0);

INSERT INTO clientes (nombre, correo, telefono, ciudad, estado, fecha_registro) VALUES
  ('María Fernanda López', 'maria.lopez@example.com', '442 555 0101', 'Querétaro', 'Querétaro', '2025-02-10'),
  ('José Luis Hernández', 'jose.hernandez@example.com', NULL, 'Ciudad de México', 'Ciudad de México', '2025-03-22'),
  ('Ana Sofía Ramírez', 'ana.ramirez@example.com', '333 555 0103', 'Guadalajara', 'Jalisco', '2025-04-05'),
  ('Carlos Eduardo Martínez', 'carlos.martinez@example.com', '818 555 0104', 'Monterrey', 'Nuevo León', '2025-05-18'),
  ('Laura Patricia Gómez', 'laura.gomez@example.com', '442 555 0105', 'Querétaro', 'Querétaro', '2025-06-30'),
  ('Miguel Ángel Torres', 'miguel.torres@example.com', NULL, 'San Juan del Río', 'Querétaro', '2025-07-14'),
  ('Daniela Cruz Vázquez', 'daniela.cruz@example.com', '222 555 0107', 'Puebla', 'Puebla', '2025-08-09'),
  ('Ricardo Salinas Ortega', 'ricardo.salinas@example.com', '477 555 0108', 'León', 'Guanajuato', '2025-09-01'),
  ('Valeria Mendoza Ruiz', 'valeria.mendoza@example.com', '551 555 0109', 'Ciudad de México', 'Ciudad de México', '2025-10-12'),
  ('Jorge Alberto Castillo', 'jorge.castillo@example.com', '442 555 0110', 'Querétaro', 'Querétaro', '2025-11-03'),
  ('Fernanda Aguilar Soto', 'fernanda.aguilar@example.com', NULL, 'Guadalajara', 'Jalisco', '2025-12-15'),
  ('Héctor Manuel Rojas', 'hector.rojas@example.com', '818 555 0112', 'Monterrey', 'Nuevo León', '2026-01-20'),
  ('Paola Jiménez Luna', 'paola.jimenez@example.com', '442 555 0113', 'Querétaro', 'Querétaro', '2026-02-11'),
  ('Andrés Villanueva Paz', 'andres.villanueva@example.com', '222 555 0114', 'Puebla', 'Puebla', '2026-03-08'),
  ('Mariana Estrada Cano', 'mariana.estrada@example.com', '477 555 0115', 'León', 'Guanajuato', '2026-04-27');

INSERT INTO pedidos (id, cliente_id, fecha, estatus) VALUES
  (1, 4, '2026-01-08', 'entregado'),
  (2, 2, '2026-01-17', 'enviado'),
  (3, 7, '2026-01-18', 'entregado'),
  (4, 4, '2026-01-20', 'entregado'),
  (5, 7, '2026-01-21', 'entregado'),
  (6, 11, '2026-02-18', 'entregado'),
  (7, 5, '2026-02-21', 'pendiente'),
  (8, 13, '2026-02-26', 'entregado'),
  (9, 8, '2026-03-03', 'enviado'),
  (10, 12, '2026-03-17', 'cancelado'),
  (11, 2, '2026-03-25', 'entregado'),
  (12, 10, '2026-03-27', 'pagado'),
  (13, 6, '2026-04-16', 'entregado'),
  (14, 5, '2026-04-26', 'pendiente'),
  (15, 11, '2026-04-27', 'pendiente'),
  (16, 13, '2026-04-29', 'pendiente'),
  (17, 1, '2026-05-04', 'entregado'),
  (18, 2, '2026-05-10', 'pagado'),
  (19, 11, '2026-05-25', 'pagado'),
  (20, 13, '2026-05-27', 'entregado'),
  (21, 4, '2026-06-28', 'entregado'),
  (22, 10, '2026-08-07', 'pendiente'),
  (23, 11, '2026-08-09', 'entregado'),
  (24, 9, '2026-08-22', 'entregado'),
  (25, 10, '2026-09-20', 'pagado'),
  (26, 2, '2026-10-11', 'enviado'),
  (27, 11, '2026-10-19', 'entregado'),
  (28, 6, '2026-11-02', 'entregado'),
  (29, 3, '2026-11-03', 'enviado'),
  (30, 8, '2026-11-09', 'pendiente');

INSERT INTO detalle_pedido (pedido_id, producto_id, cantidad, precio_unitario) VALUES
  (1, 3, 2, 99),
  (2, 10, 2, 219),
  (2, 2, 2, 499),
  (2, 13, 1, 899),
  (3, 13, 1, 899),
  (3, 8, 1, 149),
  (3, 19, 3, 169),
  (4, 9, 1, 259),
  (5, 13, 1, 899),
  (5, 7, 3, 449),
  (5, 18, 1, 249),
  (5, 17, 3, 329),
  (6, 9, 2, 259),
  (6, 7, 2, 449),
  (7, 12, 1, 279),
  (7, 2, 1, 499),
  (8, 10, 3, 219),
  (8, 3, 1, 99),
  (8, 5, 1, 199),
  (8, 11, 3, 179),
  (9, 6, 3, 129),
  (9, 10, 2, 219),
  (9, 3, 2, 99),
  (9, 5, 1, 199),
  (10, 14, 2, 389),
  (10, 13, 2, 899),
  (10, 5, 1, 199),
  (10, 3, 1, 99),
  (11, 16, 2, 79),
  (11, 3, 2, 99),
  (12, 1, 2, 349),
  (12, 5, 1, 199),
  (12, 12, 3, 279),
  (13, 16, 1, 79),
  (13, 7, 3, 449),
  (13, 9, 3, 259),
  (14, 19, 3, 169),
  (14, 5, 1, 199),
  (15, 6, 1, 129),
  (15, 13, 2, 899),
  (16, 12, 2, 279),
  (17, 11, 1, 179),
  (17, 9, 2, 259),
  (17, 1, 1, 349),
  (18, 6, 1, 129),
  (19, 10, 1, 219),
  (19, 16, 2, 79),
  (20, 14, 2, 389),
  (20, 13, 2, 899),
  (20, 9, 1, 259),
  (21, 12, 1, 279),
  (22, 9, 1, 259),
  (22, 1, 3, 349),
  (23, 3, 1, 99),
  (23, 2, 1, 499),
  (24, 18, 1, 249),
  (24, 8, 3, 149),
  (24, 10, 2, 219),
  (25, 18, 1, 249),
  (25, 16, 1, 79),
  (26, 16, 3, 79),
  (26, 19, 1, 169),
  (26, 9, 3, 259),
  (27, 14, 3, 389),
  (28, 8, 2, 149),
  (28, 19, 2, 169),
  (29, 10, 1, 219),
  (29, 17, 1, 329),
  (30, 2, 3, 499);

-- Comprobación rápida: cuántos registros tiene cada tabla
SELECT 'categorias' AS tabla, COUNT(*) AS registros FROM categorias
UNION ALL SELECT 'proveedores', COUNT(*) FROM proveedores
UNION ALL SELECT 'productos', COUNT(*) FROM productos
UNION ALL SELECT 'clientes', COUNT(*) FROM clientes
UNION ALL SELECT 'pedidos', COUNT(*) FROM pedidos
UNION ALL SELECT 'detalle_pedido', COUNT(*) FROM detalle_pedido;
