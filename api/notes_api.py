"""Notes API client used for create, read, update and delete operations."""

from api.base_api import BaseAPI
from config.env import ConfigReader

class NotesAPI(BaseAPI):
    """API client for note-related endpoints."""

    def __init__(self):
        config = ConfigReader.read_config()
        base_url = config["base_url"]
        if base_url.endswith("/app"):
            base_url = base_url[:-4] + "/api"
        super().__init__(base_url)

    def create_note(self, token, payload):
        endpoint = "/notes"
        headers = {
            "x-auth-token": token
        }
        response = self.post(
            endpoint=endpoint,
            headers=headers,
            json=payload
        )
        return response
    
    def get_notes(self, token):
        endpoint = "/notes"
        headers = {
            "x-auth-token": token
        }
        response = self.get(
            endpoint=endpoint,
            headers=headers
        )
        return response
    
    def delete_note(self, token, note_id):
        endpoint = f"/notes/{note_id}"
        headers = {"x-auth-token": token
        }
        response = self.delete(
            endpoint=endpoint,
            headers=headers
        )
        return response
    
    def get_note_by_title(self, token, title):
        response = self.get_notes(token)
        notes = response.json()["data"]
        for note in notes:
            if note["title"] == title:
                return note
        return None
    
    def edit_note(self, token, note_id, payload):
        endpoint = f"/notes/{note_id}"
        headers = {
            "x-auth-token": token
        }
        response = self.put(
            endpoint=endpoint,
            headers=headers,
            json=payload
        )
        return response