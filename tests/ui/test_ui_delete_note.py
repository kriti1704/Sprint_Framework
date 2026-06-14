import pytest
from time import time
from pages.login_page import LoginPage
from pages.notes_page import NotesPage
from config.env import ConfigReader
from time import sleep
from utils.logger import Logger

logger = Logger.get_logger(__name__)

# UI test that creates and then deletes a note to verify cleanup behavior.
@pytest.mark.ui
def test_delete_note(setup):
    """Create and delete a note via the UI, then verify the note is removed."""

    driver = setup
    logger.info("Starting UI delete note test")

    config = ConfigReader.read_config()
    EMAIL = config["email"]
    PASSWORD = config["password"]
    TITLE = f"Delete UI {int(time())}"
    DESCRIPTION = "Delete Note"

    lp = LoginPage(driver)
    np = NotesPage(driver)

    # Login
    lp.click_login_link()
    lp.enter_email(EMAIL)
    lp.enter_password(PASSWORD)
    lp.click_login_button()

    # Create Note
    np.click_add_note_button()
    np.enter_note_title(TITLE)
    np.enter_note_description(DESCRIPTION)
    np.click_create_button()
    np.wait_for_note_title(TITLE)

    logger.info("Created UI note for delete validation: %s", TITLE)
    assert np.is_note_present(TITLE)

    # Delete Note
    np.click_delete_button1()
    sleep(2)
    np.click_delete_button2()
    sleep(2)

    # Validation
    assert not np.is_note_present(TITLE)