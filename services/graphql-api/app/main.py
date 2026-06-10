from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter

from .schema import schema

app = FastAPI(
    title="EduControl GraphQL API",
    description="Microservicio GraphQL para consultas y mutaciones de cursos",
    version="1.0.0"
)

graphql_app = GraphQLRouter(schema)

app.include_router(
    graphql_app,
    prefix="/graphql"
)


@app.get("/")
def root():
    return {
        "mensaje": "EduControl GraphQL API funcionando"
    }