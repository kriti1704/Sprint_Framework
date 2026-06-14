import pytest
from time import time
from api.auth_api import AuthAPI
from api.notes_api import NotesAPI
from utils.logger import Logger

logger = Logger.get_logger(__name__)

# API test to create and delete a note, then verify deletion.
@pytest.mark.api
def test_delete_note():
    """Create a note, delete it, and verify it is no longer returned."""

    TITLE = f"Delete API Note {int(time())}"
    DESCRIPTION = "Delete API Validation"

    # API Login
    auth_api = AuthAPI()
    login_response = auth_api.login()
    
    assert login_response.status_code == 200

    token = login_response.json()["data"]["token"]

    # Notes API Object
    notes_api = NotesAPI()

    # Create Note via API
    create_payload = {
        "title": TITLE,
        "description": DESCRIPTION,
        "category": "Home"
    }

    create_response = notes_api.create_note(token,create_payload)

    assert create_response.status_code == 200

    created_note = create_response.json()["data"]
    note_id = created_note["id"]

    # Delete Note
    delete_response = notes_api.delete_note(token,note_id)

    assert delete_response.status_code in [200, 204]

    # Validate Note Removed
    note_after_delete = notes_api.get_note_by_title(token,TITLE)

    assert note_after_delete is None

@pytest.mark.api
def test_delete_invalid_note():
    """Attempt to delete a note with an invalid ID and confirm the API returns an error."""

    auth_api = AuthAPI()

    login_response = auth_api.login()

    token = (login_response.json()["data"]["token"])

    notes_api = NotesAPI()

    response = notes_api.delete_note(token,"invalid_note_id")

    assert response.status_code in [400, 404]