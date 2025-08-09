from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.username_field = (By.NAME, "username")
        self.password_field = (By.NAME, "password")
        self.login_button = (By.CSS_SELECTOR, "button[type='submit']")
        self.error_message = (By.CSS_SELECTOR, ".error-message") 
        self.dashboard_indicator = (By.XPATH, "//h1[contains(text(),'Lista de Libros')]") 

    def open(self):
        self.driver.get("http://127.0.0.1:5000/login")

    def login(self, username, password):
        WebDriverWait(self.driver, 5).until(
            EC.visibility_of_element_located(self.username_field)
        ).send_keys(username)
        self.driver.find_element(*self.password_field).send_keys(password)
        self.driver.find_element(*self.login_button).click()

    def get_error_message(self):
        try:
            return WebDriverWait(self.driver, 3).until(
                EC.visibility_of_element_located(self.error_message)
            ).text
        except:
            return None

    def is_logged_in(self):
        try:
            WebDriverWait(self.driver, 3).until(
                EC.visibility_of_element_located(self.dashboard_indicator)
            )
            return True
        except:
            return False
