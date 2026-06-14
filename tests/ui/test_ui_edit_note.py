import pytest
from time import time
from pages.login_page import LoginPage
from pages.notes_page import NotesPage
from config.env import ConfigReader
from utils.logger import Logger

logger = Logger.get_logger(__name__)

# UI test for editing an existing note and validating the updated title.
@pytest.mark.ui
def test_edit_note(setup):
    """Edit a note and confirm the updated title is visible on the page."""

    driver = setup
    logger.info("Starting UI edit note test")

    config = ConfigReader.read_config()
    EMAIL = config["email"]
    PASSWORD = config["password"]
    ORIGINAL_TITLE = f"Original {int(time())}"
    UPDATED_TITLE = f"Updated {int(time())}"
    DESCRIPTION = "Original Description"
    UPDATED_DESCRIPTION = "Updated Description"

    lp = LoginPage(driver)
    np = NotesPage(driver)

    # Login
    lp.click_login_link()
    lp.enter_email(EMAIL)
    lp.enter_password(PASSWORD)
    lp.click_login_button()

    # Create Note
    np.click_add_note_button()
    np.enter_note_title(ORIGINAL_TITLE)
    np.enter_note_description(DESCRIPTION)
    np.click_create_button()
    np.wait_for_note_title(ORIGINAL_TITLE)

    logger.info("Created original note for edit test: %s", ORIGINAL_TITLE)
    assert np.is_note_present(ORIGINAL_TITLE)

    # Edit Note
    np.click_edit_button(ORIGINAL_TITLE)
    np.clear_note_title()
    np.enter_note_title(UPDATED_TITLE)
    np.clear_note_description()
    np.enter_note_description(UPDATED_DESCRIPTION)
    np.click_update_button()
    np.wait_for_note_title(UPDATED_TITLE)

    # Validations
    assert np.is_note_present(UPDATED_TITLE)