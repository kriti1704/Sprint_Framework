import pytest
from time import time
from api.auth_api import AuthAPI
from api.notes_api import NotesAPI
from utils.logger import Logger

logger = Logger.get_logger(__name__)

# API tests for editing notes and validating invalid edit behavior.
@pytest.mark.api
def test_edit_note():

    ORIGINAL_TITLE = (f"Original API {int(time())}")
    UPDATED_TITLE = (f"Updated API {int(time())}")

    # Login
    auth_api = AuthAPI()
    login_response = auth_api.login()

    assert login_response.status_code == 200

    token = login_response.json()["data"]["token"]
    logger.info("Starting API edit note test")

    notes_api = NotesAPI()

    # Create Note First

    create_payload = {
        "title": ORIGINAL_TITLE,
        "description": "Original Desc",
        "category": "Home"
    }

    create_response = notes_api.create_note(token,create_payload)

    assert create_response.status_code == 200

    note_id = (create_response.json()["data"]["id"])

    # Update Note

    update_payload = {
        "title": UPDATED_TITLE,
        "description": "Updated Desc",
        "completed": False,
        "category": "Home"
    }

    update_response = notes_api.edit_note(token,note_id,update_payload)

    # Validations

    assert update_response.status_code == 200

    updated_note = (update_response.json()["data"])

    assert (updated_note["title"]== UPDATED_TITLE)

    assert (updated_note["description"]== "Updated Desc")

@pytest.mark.api
def test_edit_invalid_note():
    """Assert that editing a nonexistent note returns an error."""

    auth_api = AuthAPI()

    login_response = auth_api.login()

    token = (login_response.json()["data"]["token"])

    notes_api = NotesAPI()

    payload = {
        "title": "Updated",
        "description": "Updated Desc"
    }

    response = notes_api.edit_note(token,"invalid_note_id",payload)

    assert response.status_code in [400, 404]