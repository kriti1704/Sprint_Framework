import pytest
from time import time
from pages.login_page import LoginPage
from pages.notes_page import NotesPage
from api.auth_api import AuthAPI
from api.notes_api import NotesAPI
from config.env import ConfigReader
from utils.logger import Logger

logger = Logger.get_logger(__name__)

# End-to-end test that creates a note in the UI and validates it via the Notes API.
@pytest.mark.e2e
def test_ui_to_api_validation(setup):
    """Create a note via UI, then verify it exists through the API."""

    driver = setup
    logger.info("Starting UI to API validation test")

    config = ConfigReader.read_config()
    EMAIL = config["email"]
    PASSWORD = config["password"]
    TITLE = f"Automation Note {int(time())}"
    DESCRIPTION = "UI API Hybrid Validation"

    # Page Objects
    lp = LoginPage(driver)
    np = NotesPage(driver)

    # Login via UI
    lp.click_login_link()
    lp.enter_email(EMAIL)
    lp.enter_password(PASSWORD)
    lp.click_login_button()

    # Create Note via UI
    np.click_add_note_button()
    np.enter_note_title(TITLE)
    np.enter_note_description(DESCRIPTION)
    np.click_create_button()
    np.wait_for_note_title(TITLE)
    logger.info("Note created via UI")

    # UI Validations
    assert TITLE in np.get_all_note_titles()
    assert DESCRIPTION in np.get_all_note_descriptions()
    logger.info("UI validations passed")

    # API Authentication
    auth_api = AuthAPI()
    login_response = auth_api.login()
    assert login_response.status_code == 200
    token = login_response.json()["data"]["token"]

    # GET Notes API
    notes_api = NotesAPI()
    start_time = time()
    response = notes_api.get_notes(token)
    end_time = time()
    response_time = end_time - start_time

    # API Validations
    assert response.status_code == 200
    assert response_time < 4
    notes_list = response.json()["data"]
    note_found = False

    for note in notes_list:
        api_title = note["title"]
        api_description = note["description"]
        if (
            api_title == TITLE and
            api_description == DESCRIPTION
        ):

            note_found = True
            logger.info("Created note found in API response")
            break

    logger.info("Validating note found in API response")
    assert note_found, "Created note not found in API response"