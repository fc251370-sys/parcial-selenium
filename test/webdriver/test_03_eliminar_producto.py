"""
Ejercicio 3: Eliminar producto
Herramienta: Selenium WebDriver (Python) + pytest
Proyecto:    CRUD de productos hecho con Flask

Objetivo:
    Comprobar que al hacer clic en el botón "Eliminar" de un producto y 
    aceptar la ventana de confirmación del navegador, el producto desaparece 
    de la tabla de la lista.

Pasos que automatiza:
    1. Abrir la aplicación en la lista de productos.
    2. Contar cuántos productos hay en la tabla antes de eliminar.
    3. Hacer clic en el botón "Eliminar" del primer producto.
    4. Aceptar la alerta de confirmación de JavaScript.
    5. Verificar que ahora hay un producto menos en la tabla.

Requisitos:
    - El servidor Flask debe estar corriendo en http://127.0.0.1:5000
    - El navegador lo abre y cierra la fixture "driver" de conftest.py

Ejecución:
    pytest test_03_eliminar_producto.py -v
"""

from selenium.webdriver.common.by import By                       # Para buscar elementos
from selenium.webdriver.support.ui import WebDriverWait           # Para esperas explícitas
from selenium.webdriver.support import expected_conditions as EC  # Condiciones de espera
from conftest import BASE_URL                                     # Dirección de la app

def test_eliminar_producto(driver):
    # "driver" es el navegador que abre y cierra conftest.py automáticamente

    # 1. Abrir la aplicación (página principal con la lista)
    driver.get(BASE_URL)

    # 2. Contar cuántas filas (productos) hay antes de eliminar.
    #    Buscamos todos los elementos que tengan la clase "fila-producto" y los contamos.
    filas_antes = len(driver.find_elements(By.CLASS_NAME, "fila-producto"))

    # 3. Hacer clic en el primer botón de "Eliminar" que encuentre en la tabla.
    #    Usamos el selector CSS ".btn-eliminar".
    driver.find_element(By.CSS_SELECTOR, ".btn-eliminar").click()

    # 4. Manejar la ventana de confirmación (popup).
    #    Cuando damos clic en "Eliminar", el HTML tiene un onclick="return confirm(...)"
    #    que abre un cuadro de diálogo nativo del navegador.
    #    Usamos WebDriverWait para esperar hasta 5 segundos a que la alerta aparezca.
    alerta = WebDriverWait(driver, 5).until(EC.alert_is_present())
    
    # Aceptamos la alerta (simula hacer clic en "Aceptar" o "OK")
    alerta.accept()

    # 5. Volver a contar las filas después de eliminar.
    #    Nota: Le damos un pequeño tiempo de espera al driver para que la página
    #    se recargue tras aceptar la alerta. (En WebDriver a veces es necesario).
    driver.implicitly_wait(2)
    filas_despues = len(driver.find_elements(By.CLASS_NAME, "fila-producto"))

    # 6. Verificar que el número de filas haya disminuido exactamente en 1.
    #    Si las filas antes eran 3 y ahora son 2, la prueba pasa.
    assert filas_despues == filas_antes - 1, f"Se esperaban {filas_antes - 1} filas, pero hay {filas_despues}"