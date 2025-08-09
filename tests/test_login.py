import pytest
from pages.loginpage import LoginPage
from utils.helpers import take_screenshot

def test_login_camino_feliz(driver):
    login = LoginPage(driver)
    login.open()
    login.login("admin", "1234") 
    assert login.is_logged_in(), "No se pudo iniciar sesión con credenciales válidas"
    take_screenshot(driver, "login_camino_feliz")

def test_login_negativo(driver):
    login = LoginPage(driver)
    login.open()
    login.login("usuario_invalido", "clave_invalida")
    assert login.get_error_message() is not None, "No se mostró mensaje de error"
    take_screenshot(driver, "login_negativo")

def test_login_limites(driver):
    login = LoginPage(driver)
    login.open()
    login.login("", "")  # Campos vacíos
    assert login.get_error_message() is not None, "No se mostró error con campos vacíos"
    take_screenshot(driver, "login_limites")