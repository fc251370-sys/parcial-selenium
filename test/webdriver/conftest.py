"""
conftest.py: configuración común de pytest para las pruebas con Selenium.

pytest carga este archivo automáticamente antes de ejecutar las pruebas.
Aquí se define la "fixture" driver, que abre el navegador antes de cada
prueba y lo cierra al terminar, para no repetir ese código en cada archivo.

Dos modos de ejecución, según una variable de entorno:
    - WebDriver local: el navegador se abre en esta computadora.
    - Selenium Grid:   la prueba se envía a un servidor Grid, que abre el
                       navegador en uno de sus nodos.
"""

import os                      # NUEVO: para leer la variable de entorno

import pytest
from selenium import webdriver

# Dirección de la aplicación Flask que se va a probar
BASE_URL = "http://127.0.0.1:5000"

# NUEVO: dirección del servidor Grid. Se lee de la variable de entorno
# SELENIUM_REMOTE_URL. Si no existe, vale None y se usa el modo local.
GRID_URL = os.getenv("SELENIUM_REMOTE_URL")   # ej: http://localhost:4444


@pytest.fixture
def driver():
    # NUEVO: opciones del navegador. Grid las necesita para saber qué
    # navegador pedir (aquí, Chrome).
    opciones = webdriver.ChromeOptions()

    if GRID_URL:
        # NUEVO, modo Grid: en lugar de abrir Chrome aquí, se manda la
        # solicitud al servidor Grid (webdriver.Remote). El Grid elige un
        # nodo con Chrome disponible y ejecuta ahí la prueba.
        d = webdriver.Remote(command_executor=GRID_URL, options=opciones)
    else:
        # Modo local: Chrome se abre directamente en esta computadora
        d = webdriver.Chrome(options=opciones)

    d.maximize_window()
    d.implicitly_wait(3)   # espera hasta 3 s a que aparezcan los elementos
    yield d                # aquí se ejecuta la prueba
    d.quit()               # al terminar la prueba, siempre se cierra el navegador