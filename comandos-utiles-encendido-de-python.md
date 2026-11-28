# Pasos para iniciar el proyecto

## 1. Abrir terminal en la carpeta del proyecto
cd C:\Users\USUARIO\Desktop\tarea-selenium\web

## 2. Activar el entorno virtual
venv\Scripts\Activate.ps1

(Verás "(venv)" al inicio de la línea. Si PowerShell da error de permisos,
ejecuta primero:
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass)

## 3. Iniciar el servidor Flask
python app.py

## 4. Abrir en el navegador
http://127.0.0.1:5000

## 5. Para detener el servidor
Ctrl + C

## 6. Para salir del entorno virtual (opcional)
deactivate

-------------------------------------------------------

## comando para saber si esta flask instalado o no 

pip list


---------------------------------------------------------------------------------


TERMINAL 2: Pruebas (test)
1. Abrir una terminal NUEVA en la carpeta test

cd C:\Users\USUARIO\Desktop\tarea-selenium\test

2. Activar el entorno virtual de pruebas

venv\Scripts\Activate.ps1

(Debe decir "(venv)" y la ruta debe terminar en \test. Si dice "(.venv)" es otro entorno: ejecuta "deactivate" y activa el correcto.)

3. Ejecutar TODAS las pruebas

pytest webdriver -v

4. Ejecutar UNA sola prueba

pytest webdriver/test_01_crear_producto.py -v

pytest webdriver/test_02_editar_producto.py -v

pytest webdriver/test_03_eliminar_producto.py -v

pytest webdriver/test_04_validar_vacio.py -v

pytest webdriver/test_05_navegacion.py -v


5. Ver también los print() en pantalla

pytest webdriver -v -s

6. Salir del entorno virtual (opcional)

deactivate

---------------------------------------------------------------------

Cosas importantes
Los archivos test_*.py se ejecutan con "pytest", NO con "python archivo.py". Con "python" solo se define la función y no pasa nada.

Si pytest falla con "connection refused" o "ERR_CONNECTION_REFUSED", el servidor Flask (Terminal 1) no está corriendo.

Las carpetas pycache y .pytest_cache las crea Python/pytest solas. No se editan.
Si VS Code subraya "import selenium" en amarillo: Ctrl+Shift+P -> Python: Select Interpreter -> test\venv\Scripts\python.exe