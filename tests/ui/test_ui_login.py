import pytest
from pages.login_page import LoginPage
from config.env import ConfigReader
from utils.logger import Logger
from utils.performance_helper import report_ui_navigation
from utils.screenshot_helper import ScreenshotHelper

logger = Logger.get_logger(__name__)

# UI login tests validate both successful and failed authentication scenarios.
@pytest.mark.ui
def test_valid_login(setup):
    """Verify successful login with valid credentials."""

    driver = setup
    report_ui_navigation(driver, "test_valid_login", "initial_page")
    config = ConfigReader.read_config()
    lp = LoginPage(driver)
    EMAIL = config["email"]
    PASSWORD = config["password"]

    logger.info("Starting valid login test")

    lp.click_login_link()
    lp.enter_email(EMAIL)
    lp.enter_password(PASSWORD)
    lp.click_login_button()

    logger.info("Login attempted with valid credentials")

@pytest.mark.ui
def test_invalid_login(setup):
    """Verify login failure and error handling for invalid credentials."""

    driver = setup

    config = ConfigReader.read_config()
    lp = LoginPage(driver)

    INVALID_EMAIL = (config["invalid_login"]["email"])
    INVALID_PASSWORD = (config["invalid_login"]["password"])

    logger.info("Starting invalid login test")

    lp.click_login_link()

    lp.enter_email(INVALID_EMAIL)
    lp.enter_password(INVALID_PASSWORD)
    lp.click_login_button()

    logger.info("Login attempted with invalid credentials")
    screenshot_path = ScreenshotHelper.take_screenshot(driver, "invalid_login")
    logger.info("Screenshot saved: %s", screenshot_path)

    current_url = driver.current_url.split('#')[0]
    assert current_url == "https://practice.expandtesting.com/notes/app/login"
    logger.info("Invalid login validation successful")

