"""
Ejercicio 5: Navegación del menú
Herramienta: Selenium WebDriver (Python) + pytest
Proyecto:    CRUD de productos hecho con Flask

Objetivo:
    Comprobar que los enlaces del menú de navegación funcionan correctamente
    y redirigen a las URLs esperadas.

Pasos que automatiza:
    1. Abrir la página principal (lista de productos).
    2. Hacer clic en "Crear Producto" y verificar la URL.
    3. Hacer clic en "Ver Productos" y verificar que vuelve al inicio.

Requisitos:
    - El servidor Flask debe estar corriendo en http://127.0.0.1:5000

Ejecución:
    pytest test_05_navegacion.py -v
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from conftest import BASE_URL

def test_navegacion_menu(driver):
    # 1. Empezar en la página principal
    driver.get(BASE_URL)

    # 2. Hacer clic en el enlace "Crear Producto"
    driver.find_element(By.ID, "nav-crear").click()

    # Usamos WebDriverWait para esperar a que la URL cambie a /crear
    WebDriverWait(driver, 5).until(EC.url_contains("/crear"))
    
    # Verificar que la URL actual contiene "/crear"
    assert "/crear" in driver.current_url

    # 3. Hacer clic en el enlace "Ver Productos" para volver
    driver.find_element(By.ID, "nav-lista").click()

    # Esperar a que la URL vuelva a ser la raíz "/"
    WebDriverWait(driver, 5).until(EC.url_contains("/"))
    
    # Verificar que estamos en la página principal
    assert driver.current_url.endswith("/")