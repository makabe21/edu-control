from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text

from ..database import SessionLocal
from ..models import Inscripcion, Curso
from ..schemas import InscripcionCreate, InscripcionResponse
from ..security import verify_token


router = APIRouter(
    prefix="/inscripciones",
    tags=["Inscripciones"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/", response_model=list[InscripcionResponse])
def listar_inscripciones(
    db: Session = Depends(get_db),
    usuario=Depends(verify_token)
):
    return db.query(Inscripcion).all()


@router.get("/resumen")
def resumen_inscripciones(
    db: Session = Depends(get_db),
    usuario=Depends(verify_token)
):
    resultado = db.execute(
        text("""
            SELECT
                c.id AS curso_id,
                c.nombre AS curso,
                u.id AS usuario_id,
                u.nombre AS alumno
            FROM inscripciones i
            INNER JOIN cursos c
                ON i.curso_id = c.id
            INNER JOIN usuarios u
                ON i.usuario_id = u.id
            ORDER BY c.nombre, u.nombre
        """)
    )

    resumen = {}

    for row in resultado:
        curso_id = row[0]
        curso_nombre = row[1]
        usuario_id = row[2]
        alumno_nombre = row[3]

        if curso_id not in resumen:
            resumen[curso_id] = {
                "curso_id": curso_id,
                "curso": curso_nombre,
                "alumnos": []
            }

        resumen[curso_id]["alumnos"].append({
            "usuario_id": usuario_id,
            "nombre": alumno_nombre
        })

    return list(resumen.values())


@router.post("/", response_model=InscripcionResponse)
def crear_inscripcion(
    datos: InscripcionCreate,
    db: Session = Depends(get_db),
    usuario=Depends(verify_token)
):
    curso = db.query(Curso).filter(
        Curso.id == datos.curso_id
    ).first()

    if not curso:
        raise HTTPException(
            status_code=404,
            detail="Curso no encontrado"
        )

    if curso.cupo <= 0:
        raise HTTPException(
            status_code=400,
            detail="No hay cupos disponibles"
        )

    nueva = Inscripcion(
        usuario_id=datos.usuario_id,
        curso_id=datos.curso_id
    )

    curso.cupo = curso.cupo - 1

    db.add(nueva)
    db.commit()
    db.refresh(nueva)

    return nueva