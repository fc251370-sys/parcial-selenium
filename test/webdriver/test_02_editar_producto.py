"""
Ejercicio 2: Editar producto
Herramienta: Selenium WebDriver (Python) + pytest
Proyecto:    CRUD de productos hecho con Flask

Objetivo:
    Comprobar que el formulario "Editar Producto" carga correctamente los 
    datos existentes, permite modificar un campo y guarda los cambios, 
    reflejándose finalmente en la tabla de la lista.

Pasos que automatiza:
    1. Abrir la aplicación en la lista de productos.
    2. Hacer clic en el botón "Editar" del primer producto (Laptop).
    3. Limpiar el campo de nombre y escribir un nuevo nombre.
    4. Guardar el formulario.
    5. Verificar que el producto actualizado aparezca en la tabla.

Requisitos:
    - El servidor Flask debe estar corriendo en http://127.0.0.1:5000
    - El navegador lo abre y cierra la fixture "driver" de conftest.py

Ejecución:
    pytest test_03_editar_producto.py -v
"""

import time                                   # Para generar un nombre único y evitar duplicados
from selenium.webdriver.common.by import By   # Para buscar elementos (por ID, CSS, XPath)
from conftest import BASE_URL                 # Dirección de la app, definida en conftest.py

def test_editar_producto(driver):
    # "driver" es el navegador que abre y cierra conftest.py automáticamente

    # Generamos un nombre único usando la hora actual para que la prueba sea repetible
    nuevo_nombre = f"Editado-{int(time.time())}"

    # 1. Abrir la aplicación (página principal con la lista)
    driver.get(BASE_URL)

    # 2. Hacer clic en el primer botón de "Editar" que encuentre en la tabla
    #    Usamos el selector CSS ".btn-editar" que es la clase de esos botones
    driver.find_element(By.CSS_SELECTOR, ".btn-editar").click()

    # 3. Encontrar el campo de texto "Nombre" por su ID
    campo_nombre = driver.find_element(By.ID, "nombre")
    
    # Limpiar el campo (borra "Laptop" que venía por defecto)
    campo_nombre.clear()
    
    # Escribir el nuevo nombre en el campo
    campo_nombre.send_keys(nuevo_nombre)

    # 4. Hacer clic en el botón de guardar
    #    Busca el botón que tenga el atributo type="submit" (el botón "Editar")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    # 5. Verificar que el producto se actualizó correctamente en la tabla.
    #    XPath: busca una fila <tr> que contenga una celda <td> con el nuevo nombre.
    #    Si el nombre no está en la página, find_element lanzará un error y la prueba fallará.
    fila_actualizada = driver.find_element(By.XPATH, f"//tr[td[normalize-space()='{nuevo_nombre}']]")

    # Confirma que la fila encontrada realmente se ve en pantalla
    assert fila_actualizada.is_displayed()