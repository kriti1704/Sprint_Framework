import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from config.env import ConfigReader

@pytest.fixture(scope="function")
def setup():

    config = ConfigReader.read_config()
    browser = config["browser"]
    headless = config.get("headless", True)

    if browser.lower() == "chrome":
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
            options.add_argument("--window-size=1920,1080")
            options.add_argument("--disable-gpu")
            options.add_argument("--disable-dev-shm-usage")
            options.add_argument("--no-sandbox")
        driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options,
        )

    driver.maximize_window()
    driver.get(config["base_url"])
    yield driver
    driver.quit()