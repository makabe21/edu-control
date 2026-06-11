from fastapi import FastAPI

from .database import Base, engine
from .routes.cursos import router as cursos_router
from .routes.inscripciones import router as inscripciones_router
from .routes.usuarios import router as usuarios_router


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="EduControl REST API",
    description="Microservicio REST para gestión de cursos",
    version="1.0.0"
)

app.include_router(cursos_router)
app.include_router(inscripciones_router)
app.include_router(usuarios_router)


@app.get("/")
def root():
    return {"mensaje": "EduControl REST API funcionando"}