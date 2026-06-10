import pytest
import requests

BASE_URL = "http://localhost:80"


@pytest.fixture
def base_url():
    return BASE_URL


@pytest.fixture
def token(base_url):
    response = requests.post(
        f"{base_url}/auth/login",
        json={
            "email": "admin@educontrol.com",
            "password": "123456"
        }
    )

    assert response.status_code == 200

    return response.json()["access_token"]