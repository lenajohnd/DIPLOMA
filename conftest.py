import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from helpers.kinopoisk_api import KinopoiskAPI
from helpers.kinopoisk_ui import KinopoiskUI


@pytest.fixture
def api_client():
    """Фикстура для клиента API"""
    return KinopoiskAPI()


@pytest.fixture
def driver():
    """Фикстура для инициализации драйвера"""
    options = ChromeOptions()
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--ignore-certificate-errors")
    options.add_argument("--disable-gpu")
    options.add_argument("--log-level=3")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)
    yield driver
    driver.quit()


@pytest.fixture
def ui_client(driver):
    """Фикстура для UI клиента"""
    return KinopoiskUI(driver)
