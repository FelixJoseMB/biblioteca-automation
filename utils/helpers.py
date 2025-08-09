import random
import string
import time
import logging
from datetime import datetime
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.config import Config  

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def generate_random_string(length=8, prefix="", suffix=""):
    chars = string.ascii_letters + string.digits
    random_part = ''.join(random.choice(chars) for _ in range(length))
    return f"{prefix}{random_part}{suffix}"

def get_timestamp(format="%Y%m%d_%H%M%S"):
    return datetime.now().strftime(format)

def take_screenshot(driver: WebDriver, name=""):
    Config.setup_directories()
    timestamp = get_timestamp()
    filename = f"{Config.SCREENSHOTS_DIR}/{timestamp}_{name}.png"
    driver.save_screenshot(filename)
    logger.info(f"Screenshot guardado como: {filename}")
    return filename

def wait_for_page_load(driver: WebDriver, timeout=Config.WAIT_TIME):
    try:
        WebDriverWait(driver, timeout).until(
            lambda d: d.execute_script("return document.readyState") == "complete"
        )
    except Exception as e:
        logger.warning(f"Timeout esperando carga de página: {str(e)}")

def highlight_element(driver: WebDriver, element, duration=1):
    original_style = element.get_attribute("style")
    driver.execute_script(
        "arguments[0].setAttribute('style', arguments[1]);",
        element,
        "border: 2px solid red;"
    )
    time.sleep(duration)
    driver.execute_script(
        "arguments[0].setAttribute('style', arguments[1]);",
        element,
        original_style
    )

def get_environment_config():
    return {
        'base_url': Config.BASE_URL,
        'admin_email': Config.ADMIN_EMAIL,
        'headless': Config.HEADLESS
    }

def compare_lists(actual_list, expected_list, ignore_order=False):
    if ignore_order:
        return sorted(actual_list) == sorted(expected_list)
    return actual_list == expected_list