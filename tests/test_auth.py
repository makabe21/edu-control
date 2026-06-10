import requests
def test_login_correcto(base_url):
    response = requests.post(
        f"{base_url}/auth/login",
        json={
            "email": "admin@educontrol.com",
            "password": "123456"
        }
    )

    assert response.status_code == 200
    assert "access_token" in response.json()