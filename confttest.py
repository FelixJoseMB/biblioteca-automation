import pytest
from selenium import webdriver

@pytest.fixture
def browser():
    print("\nIniciando navegador para prueba...")
    driver = webdriver.Chrome()
    yield driver
    print("\nCerrando navegador...")
    driver.quit()

@pytest.fixture
def driver(browser):
    return browser