import requests


def test_login_y_crear_curso(base_url, token):
    response = requests.post(
        f"{base_url}/api/cursos/",
        headers={
            "Authorization": f"Bearer {token}"
        },
        json={
            "nombre": "Curso Integracion",
            "descripcion": "Prueba completa login y creación",
            "cupo": 40
        }
    )

    assert response.status_code == 200
    assert response.json()["nombre"] == "Curso Integracion"