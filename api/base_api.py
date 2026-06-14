"""Base API client providing HTTP helpers and API response attachments."""

import json
import requests
import allure

class BaseAPI:
    """Shared API client for REST operations with request logging."""

    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()

    def _attach_api_response(self, response):
        try:
            content = json.dumps(response.json(), indent=2)
            attachment_type = allure.attachment_type.JSON
        except ValueError:
            content = response.text
            attachment_type = allure.attachment_type.TEXT

        allure.attach(
            content,
            name=f"API response: {response.request.method} {response.url}",
            attachment_type=attachment_type
        )

    def get(self, endpoint, headers=None, params=None):
        response = self.session.get(
            f"{self.base_url}{endpoint}",
            headers=headers,
            params=params,
            timeout=30
        )
        self._attach_api_response(response)
        return response

    def post(self, endpoint, headers=None, json=None):
        response = self.session.post(
            f"{self.base_url}{endpoint}",
            headers=headers,
            json=json,
            timeout=30
        )
        self._attach_api_response(response)
        return response

    def put(self, endpoint, headers=None, json=None):
        response = self.session.put(
            f"{self.base_url}{endpoint}",
            headers=headers,
            json=json,
            timeout=30
        )
        self._attach_api_response(response)
        return response

    def delete(self, endpoint, headers=None):
        response = self.session.delete(
            f"{self.base_url}{endpoint}",
            headers=headers,
            timeout=30
        )
        self._attach_api_response(response)
        return response