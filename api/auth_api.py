"""Authentication API client used by tests for login and token retrieval."""

from api.base_api import BaseAPI
from config.env import ConfigReader

class AuthAPI(BaseAPI):
    """API client for authentication endpoints."""

    def __init__(self):
        config = ConfigReader.read_config()
        base_url = config["base_url"]
        if base_url.endswith("/app"):
            base_url = base_url[:-4] + "/api"
        super().__init__(base_url)
        self.config = config

    def login(self):

        endpoint = "/users/login"
        payload = {
            "email": self.config["email"],
            "password": self.config["password"]
        }
        response = self.post(
            endpoint=endpoint,
            json=payload
        )

        return response