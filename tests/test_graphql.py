import requests


def test_query_cursos(base_url):
    query = """
    query {
      cursos {
        id
        nombre
        descripcion
      }
    }
    """

    response = requests.post(
        f"{base_url}/graphql/",
        json={"query": query}
    )

    assert response.status_code == 200
    assert "data" in response.json()


def test_mutation_crear_curso(base_url):
    mutation = """
    mutation {
      crearCurso(
        nombre: "GraphQL Pytest",
        descripcion: "Creado desde prueba GraphQL"
      ) {
        id
        nombre
        descripcion
      }
    }
    """

    response = requests.post(
        f"{base_url}/graphql/",
        json={"query": mutation}
    )

    assert response.status_code == 200
    assert "data" in response.json()