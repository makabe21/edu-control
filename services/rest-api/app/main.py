from fastapi import FastAPI

from .database import Base, engine
from .routes.cursos import router as cursos_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="EduControl REST API",
    description="Microservicio REST para gestión de cursos",
    version="1.0.0"
)

app.include_router(cursos_router)


@app.get("/")
def root():
    return {"mensaje": "EduControl REST API funcionando"}