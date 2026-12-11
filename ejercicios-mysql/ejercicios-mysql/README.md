# Ejercicios resueltos de MySQL

12 archivos .sql, de básico a avanzado, sobre una tienda en línea de práctica
(base de datos `tienda`: categorías, proveedores, productos, clientes, pedidos y detalle de pedidos).
Cada ejercicio tiene su enunciado como comentario y la solución justo debajo.

Probado con MySQL 8.0. Funciona en MySQL 8.0 o superior (incluidas las versiones 9.x).

## Contenido (ejecuta primero el 00)

| Archivo | Tema |
|---|---|
| `00_crear_base_de_datos.sql` | Crea la base `tienda` con tablas y datos. **Ejecutar primero.** Se puede repetir para reiniciar todo. |
| `01_select_basico.sql` | SELECT, WHERE, IN, BETWEEN, LIKE, NULL, ORDER BY, LIMIT, DISTINCT |
| `02_agregacion_group_by.sql` | COUNT, SUM, AVG, MIN, MAX, GROUP BY, HAVING |
| `03_joins.sql` | INNER, LEFT, auto-join, UNION, 3 y 4 tablas |
| `04_subconsultas.sql` | IN, EXISTS, ALL, correlacionadas, tablas derivadas |
| `05_insert_update_delete.sql` | INSERT, UPDATE, DELETE, upsert, TRUNCATE (sobre una copia) |
| `06_ddl_crear_y_modificar_tablas.sql` | CREATE/ALTER/DROP, llaves, CHECK, UNIQUE |
| `07_funciones_texto_fecha_case.sql` | Funciones de texto, números y fechas, CASE, IFNULL |
| `08_vistas.sql` | CREATE VIEW, vistas sobre vistas |
| `09_procedimientos_funciones_triggers.sql` | Funciones, procedimientos, IN/OUT, SIGNAL, triggers |
| `10_transacciones_e_indices.sql` | COMMIT, ROLLBACK, SAVEPOINT, índices, EXPLAIN |
| `11_cte_y_funciones_ventana.sql` | WITH, CTE recursivas, ROW_NUMBER, RANK, LAG, NTILE |

Los ejercicios del 05 al 10 usan tablas de práctica propias (`practica_*`), así que
**no alteran** los datos de la base `tienda`. Todos se pueden ejecutar varias veces.

## Cómo usarlo en Windows

### 1. Instala MySQL
Descarga **MySQL Community Server** (instalador MSI) desde https://dev.mysql.com/downloads/mysql/
e instálalo. Durante la instalación define una contraseña para el usuario `root` y anótala.
También necesitas un cliente para escribir consultas, por ejemplo **MySQL Workbench**
(https://dev.mysql.com/downloads/workbench/), DBeaver o una extensión de VS Code.

### 2A. Con MySQL Workbench
1. Abre una conexión a tu servidor local (usuario `root`).
2. *File → Open SQL Script* y elige `00_crear_base_de_datos.sql`.
3. Presiona el rayo ⚡ para ejecutar **todo** el script.
4. Abre `01_select_basico.sql` y ejecútalo igual, o ejecuta una sola consulta con el cursor
   sobre ella y `Ctrl + Enter`.

### 2B. Con la línea de comandos
```
mysql -u root -p --default-character-set=utf8mb4
```
Ya dentro de `mysql>`, usa barras normales (/) en la ruta:
```
source C:/Users/artur/Desktop/ejercicios-mysql/00_crear_base_de_datos.sql
source C:/Users/artur/Desktop/ejercicios-mysql/01_select_basico.sql
```
Si `mysql` no se reconoce, usa la terminal "MySQL Command Line Client" del menú Inicio.

### 3. Comprobar que funcionó
```sql
USE tienda;
SHOW TABLES;
SELECT COUNT(*) FROM productos;   -- debe dar 20
```

## Consejos
- Para estudiar: lee el enunciado, **escribe tu propia consulta** y luego compara con la solución.
- Si algo queda a medias o quieres los datos originales, vuelve a ejecutar `00_crear_base_de_datos.sql`.
- En los archivos 06 y 09 hay pruebas de errores comentadas con `--`: quita los guiones de UNA a la vez para ver el error que produce cada restricción.
- El archivo 09 usa `DELIMITER`; funciona en Workbench y en el cliente `mysql`, pero algunas extensiones de VS Code no lo soportan.
