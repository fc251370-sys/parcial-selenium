# Pasos para ejecutar el proyecto con Selenium Grid

## TERMINAL 1: Servidor Web (Flask)

### 1. Abrir terminal en la carpeta web
cd C:\Users\USUARIO\Desktop\tarea-selenium\web

### 2. Activar el entorno virtual
venv\Scripts\Activate.ps1

*(Si PowerShell da error de permisos, ejecuta primero: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`)*

### 3. Iniciar el servidor Flask
python app.py

### 4. Verificar en el navegador (opcional)
http://127.0.0.1:5000

---

## TERMINAL 2: Servidor Selenium Grid

### 1. Abrir una terminal NUEVA en la carpeta grid
cd C:\Users\USUARIO\Desktop\tarea-selenium\test\grid

### 2. Iniciar Selenium Grid (modo Standalone)
java -jar selenium-server-4.54.0.jar standalone

### 3. Verificar panel de Grid en el navegador (opcional)
http://localhost:4444

*(Aquí podrás ver las sesiones y navegadores ejecutándose en vivo).*

---

## TERMINAL 3: Ejecutar Pruebas (Pytest conectado al Grid)

### 1. Abrir una terminal NUEVA en la carpeta test
cd C:\Users\USUARIO\Desktop\tarea-selenium\test

### 2. Activar el entorno virtual de pruebas
venv\Scripts\Activate.ps1

### 3. Ejecutar TODAS las pruebas en el Grid
pytest webdriver -v

### 4. Ejecutar UNA sola prueba en el Grid
pytest webdriver/test_01_crear_producto.py -v
pytest webdriver/test_02_editar_producto.py -v
pytest webdriver/test_03_eliminar_producto.py -v
pytest webdriver/test_04_validar_vacio.py -v
pytest webdriver/test_05_navegacion.py -v

### 5. Ejecutar todas las pruebas EN PARALELO (si tienes pytest-xdist)
pytest webdriver -v -n 5

### 6. Ver los print() en pantalla
pytest webdriver -v -s

---

## Para detener todo al terminar

* **Detener Flask (Terminal 1):** `Ctrl + C`
* **Detener Selenium Grid (Terminal 2):** `Ctrl + C`
* **Salir de los entornos virtuales (Terminales 1 y 3):** `deactivate`

---

## Cosas importantes con Grid

* **Orden obligatorio:** Flask (Terminal 1) y Selenium Grid (Terminal 2) deben estar encendidos **antes** de ejecutar `pytest` en la Terminal 3.
* **Error `MaxRetryError` o `Connection refused` en 4444:** El servidor de Selenium Grid (Terminal 2) no está corriendo.
* **Error `ERR_CONNECTION_REFUSED` en 5000:** El servidor Flask (Terminal 1) no está corriendo.
* **Código en `conftest.py`:** Debe usar `webdriver.Remote(command_executor="http://localhost:4444/wd/hub", options=options)` en lugar de `webdriver.Chrome()`.
