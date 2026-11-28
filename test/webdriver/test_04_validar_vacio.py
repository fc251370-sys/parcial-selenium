"""
Ejercicio 4: Validar campo obligatorio (Prueba Negativa)
Herramienta: Selenium WebDriver (Python) + pytest
Proyecto:    CRUD de productos hecho con Flask

Objetivo:
    Comprobar que el sistema rechaza el envío del formulario y muestra
    un mensaje de advertencia si el usuario deja el nombre vacío.

Pasos que automatiza:
    1. Abrir el formulario de "Crear Producto".
    2. Llenar solo el precio y el stock (dejar el nombre en blanco).
    3. Hacer clic en guardar.
    4. Verificar que el navegador bloquea el envío y muestra la alerta de validación.

Requisitos:
    - El servidor Flask debe estar corriendo en http://127.0.0.1:5000
    - El HTML del formulario debe tener el atributo 'required' en el campo nombre.

Ejecución:
    pytest webdriver/test_04_validar_vacio.py -v
"""

from selenium.webdriver.common.by import By
from conftest import BASE_URL

def test_validar_campo_vacio(driver):
    # 1. Ir directo a la página de crear producto
    driver.get(f"{BASE_URL}/crear")

    # 2. Llenar los campos numéricos, pero NO el nombre
    driver.find_element(By.ID, "precio").send_keys("15.50")
    driver.find_element(By.ID, "stock").send_keys("5")

    # 3. Encontrar el campo nombre y verificar su estado ANTES del clic
    campo_nombre = driver.find_element(By.ID, "nombre")
    
    # Usar JavaScript para obtener el mensaje de validación nativo del navegador
    # Esto lee el "globo" de advertencia que Chrome muestra cuando falta un required
    mensaje_validacion = driver.execute_script("return arguments[0].validationMessage;", campo_nombre)
    
    # Verificar que el navegador considera el campo inválido (es decir, required funciona)
    assert "Please fill" in mensaje_validacion or "Rellena" in mensaje_validacion or "obligatorio" in mensaje_validacion.lower()
    print(f"Mensaje del navegador: {mensaje_validacion}")

    # 4. Intentar guardar el formulario
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    # 5. Verificar que seguimos en la misma página (el navegador bloqueó el envío)
    # Si el formulario se hubiera enviado, la URL habría cambiado a "/"
    assert "/crear" in driver.current_url