"""
Ejercicio 1: Crear producto
Herramienta: Selenium WebDriver (Python) + pytest
Proyecto:    CRUD de productos hecho con Flask

Objetivo:
    Comprobar que el formulario "Crear Producto" guarda un producto nuevo
    y que este aparece en la tabla de la lista.

Pasos que automatiza:
    1. Abrir la aplicación.
    2. Hacer clic en "Crear Producto".
    3. Llenar nombre, precio y stock.
    4. Guardar el formulario.
    5. Verificar que el producto aparezca en la tabla.

Requisitos:
    - El servidor Flask debe estar corriendo en http://127.0.0.1:5000
    - El navegador lo abre y cierra la fixture "driver" de conftest.py

Ejecución:
    pytest webdriver/test_01_crear_producto.py -v
"""

import time                                   # para generar un nombre único

from selenium.webdriver.common.by import By   # para buscar elementos (por ID, CSS, XPath)

from conftest import BASE_URL                 # dirección de la app, definida en conftest.py


def test_crear_producto(driver):
    # "driver" es el navegador que abre y cierra conftest.py automáticamente

    # Nombre único con la hora actual, para no repetir productos entre ejecuciones
    nombre = f"Producto-{int(time.time())}"

    # 1. Abrir la aplicación
    driver.get(BASE_URL)

    # 2. Clic en el enlace "Crear Producto" (su id es nav-crear)
    driver.find_element(By.ID, "nav-crear").click()

    # 3. Llenar el formulario escribiendo en cada campo
    driver.find_element(By.ID, "nombre").send_keys(nombre)
    driver.find_element(By.ID, "precio").send_keys("30")
    driver.find_element(By.ID, "stock").send_keys("20")

    # 4. Clic en el botón de guardar
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    # 5. Verificar que el producto aparezca en la tabla.
    #    XPath: busca una fila <tr> que tenga una celda <td> con el nombre creado.
    #    Si no existe, find_element lanza un error y la prueba falla.
    fila = driver.find_element(By.XPATH, f"//tr[td[normalize-space()='{nombre}']]")

    # Confirma que la fila encontrada realmente se ve en pantalla
    assert fila.is_displayed()