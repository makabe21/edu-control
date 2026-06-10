import requests


def test_listar_cursos(base_url):
    response = requests.get(f"{base_url}/api/cursos/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_crear_curso(base_url, token):
    response = requests.post(
        f"{base_url}/api/cursos/",
        headers={
            "Authorization": f"Bearer {token}"
        },
        json={
            "nombre": "Curso Pytest",
            "descripcion": "Curso creado desde prueba",
            "cupo": 25
        }
    )

    assert response.status_code == 200
    assert response.json()["nombre"] == "Curso Pytest"


def test_obtener_curso(base_url):
    response = requests.get(f"{base_url}/api/cursos/1")

    assert response.status_code in [200, 404]