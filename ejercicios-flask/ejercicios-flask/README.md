# Ejercicios resueltos de Flask

10 ejercicios de básico a intermedio. Cada carpeta es una app independiente con su
`app.py` (enunciado arriba y solución comentada). Se prueba una a la vez.

Probado con Flask 3.1.3 (requiere Python 3.9 o superior).

## Cómo usarlo en Windows (VS Code + PowerShell)

1. Instala Python desde python.org (marca **"Add python.exe to PATH"** al instalar).
2. Extrae el .zip y abre la carpeta con *File → Open Folder* (la que contiene `requirements.txt`).
3. Abre la terminal de VS Code (`Ctrl + ñ`) y ejecuta:
   ```
   python -m venv venv
   venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
   Si no funciona `python`, prueba con `py` (ej. `py -m venv venv`).

   **Si PowerShell dice que la ejecución de scripts está deshabilitada**, ejecuta esto una vez y repite el paso anterior:
   ```
   Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
   ```
4. Entra a un ejercicio y ejecútalo:
   ```
   cd 01_hola_mundo
   python app.py
   ```
   (equivale a `flask --app app run --debug`).
5. Abre http://127.0.0.1:5000 en el navegador. Detén el servidor con `Ctrl + C`.
   Para cambiar de ejercicio: `cd ..` y entra a otra carpeta.

Cuando el entorno virtual está activo, verás `(venv)` al inicio de la línea de la terminal.
Si VS Code te pregunta qué intérprete de Python usar, elige el de `venv`.

## Contenido

| # | Carpeta | Conceptos |
|---|---------|-----------|
| 01 | `01_hola_mundo` | Flask(), @app.route, vistas |
| 02 | `02_rutas_y_parametros` | Parámetros en URL, convertidores, 404 |
| 03 | `03_plantillas_jinja` | Jinja2: herencia, bucles, condicionales, filtros propios |
| 04 | `04_formularios_get_post` | request.args, request.form, GET y POST |
| 05 | `05_validacion_y_flash` | Validación en servidor, flash, POST-Redirect-GET |
| 06 | `06_sesiones_login` | session, contraseñas cifradas, rutas protegidas |
| 07 | `07_crud_sqlite` | CRUD con SQLite, consultas parametrizadas |
| 08 | `08_api_rest_json` | API REST, jsonify, códigos HTTP |
| 09 | `09_consumo_api_externa` | requests, timeouts, errores de red (necesita internet) |
| 10 | `10_mini_proyecto_catalogo` | Catálogo con búsqueda, filtros y CRUD completo |

## Probar la API del ejercicio 8

Opción A (recomendada): instala la extensión **REST Client** en VS Code, abre
`08_api_rest_json/pruebas.http` y da clic en "Send Request" sobre cada bloque.

Opción B (PowerShell). Nota: en PowerShell `curl` es un alias distinto, usa `Invoke-RestMethod`:
```
Invoke-RestMethod http://127.0.0.1:5000/api/libros
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:5000/api/libros -ContentType "application/json" -Body '{"titulo":"Nuevo","autor":"Alguien"}'
```

## Notas
- Las bases de datos SQLite (`tareas.db`, `catalogo.db`) se crean solas al ejecutar los ejercicios 7 y 10.
- Las `secret_key` de los ejemplos son solo para practicar; en un proyecto real usa una clave secreta aleatoria guardada fuera del código.
