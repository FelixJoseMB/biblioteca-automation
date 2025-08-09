import os
from selenium.webdriver.common.by import By

class Config:
    BASE_URL = 'http://127.0.0.1:5000'
    LOGIN_URL = f"{BASE_URL}/login"
    BOOKS_URL = f"{BASE_URL}/libros"

    ADMIN_EMAIL = 'admin@test.com'
    ADMIN_PASSWORD = 'Test1234'

    WAIT_TIME = 10
    POLL_FREQUENCY = 0.5
    HEADLESS = False
    BROWSER = "chrome"

    ALERT_LOCATOR = (By.CSS_SELECTOR, ".alert")
    ERROR_LOCATOR = (By.CSS_SELECTOR, ".error")
    LOADING_LOCATOR = (By.ID, "loading-spinner")

    SCREENSHOTS_DIR = "screenshots"
    REPORTS_DIR = "reports"

    @classmethod
    def setup_directories(cls):
        os.makedirs(cls.SCREENSHOTS_DIR, exist_ok=True)
        os.makedirs(cls.REPORTS_DIR, exist_ok=True)