import allure
import json
from time import time
from api.auth_api import AuthAPI
from api.notes_api import NotesAPI
from utils.performance_helper import log_trend
def test_create_note():

    TITLE = f"API Create {int(time())}"
    DESCRIPTION = "Created via API"

    # API Login
    auth_api = AuthAPI()
    login_response = auth_api.login()
    assert login_response.status_code == 200
    token = login_response.json()["data"]["token"]

    # Notes API

    notes_api = NotesAPI()
    payload = {
        "title": TITLE,
        "description": DESCRIPTION,
        "category": "Home"
    }
    start_time = time()
    response = notes_api.create_note(token,payload)
    response_time = time() - start_time

    log_trend(
        "test_create_note",
        "api_create_note",
        "/notes",
        response_time,
        "ok" if response_time < 2 else "slow",
        f"status_code={response.status_code}",
    )

    # Validations

    assert response.status_code == 200

    response_data = response.json()["data"]

    assert response_data["title"] == TITLE

    assert (response_data["description"]== DESCRIPTION)

def test_create_note_empty_payload():

    auth_api = AuthAPI()

    login_response = auth_api.login()

    token = (login_response.json()["data"]["token"])

    notes_api = NotesAPI()

    payload = {
        "title": "",
        "description": ""
    }

    response = notes_api.create_note(
        token,
        payload
    )

    assert response.status_code in [400, 422]