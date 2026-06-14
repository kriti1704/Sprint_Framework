import pytest
from time import time
from pages.login_page import LoginPage
from pages.notes_page import NotesPage
from api.auth_api import AuthAPI
from api.notes_api import NotesAPI
from config.env import ConfigReader
from utils.logger import Logger

logger = Logger.get_logger(__name__)

# End-to-end test that deletes a note through API and verifies UI removal.
@pytest.mark.e2e
def test_api_delete_reflects_in_ui(setup):
    """Delete a note through the API and verify it disappears from the UI."""

    driver = setup
    logger.info("Starting API delete reflection in UI test")

    config = ConfigReader.read_config()
    EMAIL = config["email"]
    PASSWORD = config["password"]
    TITLE = f"Delete Note {int(time())}"
    DESCRIPTION = "API UI Delete Validation"

    # UI Login
    lp = LoginPage(driver)
    lp.click_login_link()
    lp.enter_email(EMAIL)
    lp.enter_password(PASSWORD)
    lp.click_login_button()

    # Create Note via UI
    np = NotesPage(driver)
    np.click_add_note_button()
    np.enter_note_title(TITLE)
    np.enter_note_description(DESCRIPTION)
    np.click_create_button()
    np.wait_for_note_title(TITLE)

    logger.info("Note created via UI")
    assert np.is_note_present(TITLE)

    # API Login
    auth_api = AuthAPI()
    login_response = auth_api.login()

    assert login_response.status_code == 200

    token = login_response.json()["data"]["token"]

    # Get Note Details
    notes_api = NotesAPI()
    note = notes_api.get_note_by_title(
        token,
        TITLE
    )

    assert note is not None

    note_id = note["id"]

    # Delete Note via API
    delete_response = notes_api.delete_note(
        token,
        note_id
    )

    assert delete_response.status_code in [200, 204]

    # Validate Deleted from API
    note_after_delete = notes_api.get_note_by_title(
        token,
        TITLE
    )

    logger.info("Validating note removed from API")
    assert note_after_delete is None

    # Refresh UI
    np.refresh_page()

    # Validate Note Removed from UI
    logger.info("Validating note removed from UI")
    assert not np.is_note_present(TITLE)