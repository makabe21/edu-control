from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from ..database import SessionLocal


router = APIRouter(
    prefix="/usuarios",
    tags=["Usuarios"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/")
def listar_usuarios(
    db: Session = Depends(get_db)
):

    resultado = db.execute(
        text("""
            SELECT id, nombre
            FROM usuarios
        """)
    )

    usuarios = []

    for row in resultado:
        usuarios.append({
            "id": row[0],
            "nombre": row[1]
        })

    return usuarios


@router.post("/")
def crear_usuario(
    datos: dict,
    db: Session = Depends(get_db)
):

    db.execute(
        text("""
            INSERT INTO usuarios
            (
                nombre,
                email,
                password,
                rol
            )
            VALUES
            (
                :nombre,
                :email,
                :password,
                'alumno'
            )
        """),
        {
            "nombre": datos["nombre"],
            "email": datos["email"],
            "password": datos["password"]
        }
    )

    db.commit()

    return {
        "mensaje": "Alumno creado correctamente"
    }