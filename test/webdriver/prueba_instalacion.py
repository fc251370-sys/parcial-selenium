from selenium import webdriver

driver = webdriver.Chrome()          # abre Chrome
driver.get("http://127.0.0.1:5000")  # abre tu app
print("Título de la página:", driver.title)
driver.quit()                        # cierra el navegador