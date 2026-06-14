import pytest
from time import sleep, time
from pages.login_page import LoginPage
from pages.notes_page import NotesPage
from config.env import ConfigReader
from utils.logger import Logger
from utils.performance_helper import report_ui_navigation
from utils.screenshot_helper import ScreenshotHelper

logger = Logger.get_logger(__name__)

# UI tests for creating notes and validating empty-note behavior.
@pytest.mark.ui
def test_create_note(setup):
    """Create a note through the UI and validate it appears in the notes list."""

    driver = setup
    report_ui_navigation(driver, "test_create_note", "initial_page")
    logger.info("Starting create note test")

    config = ConfigReader.read_config()
    EMAIL = config["email"]
    PASSWORD = config["password"]
    TITLE = f"Automation Note {int(time())}"
    DESCRIPTION = "This is automation testing note"

    lp = LoginPage(driver)
    np = NotesPage(driver)

    # Login
    lp.click_login_link()
    lp.enter_email(EMAIL)
    lp.enter_password(PASSWORD)
    lp.click_login_button()

    # Create Note
    sleep(2)
    np.click_add_note_button()
    np.enter_note_title(TITLE)
    np.enter_note_description(DESCRIPTION)
    np.click_create_button()
    np.wait_for_note_title(TITLE)

    logger.info("Note created successfully")

    # Validations
    sleep(2)
    assert TITLE in np.get_all_note_titles()
    assert DESCRIPTION in np.get_all_note_descriptions()

@pytest.mark.ui
def test_create_note_invalid(setup):
    """Attempt to create a note without required fields and verify validation."""

    driver = setup

    config = ConfigReader.read_config()
    EMAIL = config["email"]
    PASSWORD = config["password"]

    lp = LoginPage(driver)
    np = NotesPage(driver)

    logger.info(
        "Starting empty note validation test"
    )

    # Login

    lp.click_login_link()
    lp.enter_email(EMAIL)
    lp.enter_password(PASSWORD)
    lp.click_login_button()

    # Open Create Note
    np.click_add_note_button()
    np.click_create_button()
    sleep(2)
    # Validation
    validation_message = np.get_validation_message()
    assert ("Title is required" in validation_message)
    screenshot_path = ScreenshotHelper.take_screenshot(driver, "create_note_invalid")
    logger.info("Screenshot saved: %s", screenshot_path)
    logger.info("Validation message verified successfully")

