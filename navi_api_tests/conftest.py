import pytest
import requests


@pytest.fixture(scope='session')
def base_url():
    """Base URL for the navigation API"""
    return "http://nav-backed.test/api/v1"


@pytest.fixture(scope='session')
def auth_headers():
    """Common headers with API Key or token"""

    return {"Authorization": "Bearer Your_API_KEY",
            "Content Type": "application/json"}

@pytest.fixture
def api_client(base_url, auth_headers):
    """Reusable requests client with Base URL and Auth"""

    class APIClient:
        def __init__(self, base, headers):
            self.base = base
            self.headers = headers

        def get(self, endpoint, params=None):
            return requests.get(f"{self.base}{endpoint}", headers=self.headers, params=params, timeout=10)

        def post(self, endpoint, json_data):
            return requests.post(f"{self.base}{endpoint}", headers=self.headers, json=json_data, timeout=10)

    return APIClient(base_url, auth_headers)



