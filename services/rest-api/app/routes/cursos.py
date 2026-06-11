from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import SessionLocal
from ..models import Curso
from ..schemas import CursoCreate, CursoResponse
from ..security import verify_token


router = APIRouter(
    prefix="/cursos",
    tags=["Cursos"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/", response_model=list[CursoResponse])
def listar_cursos(db: Session = Depends(get_db)):
    return db.query(Curso).all()


@router.get("/{curso_id}", response_model=CursoResponse)
def obtener_curso(curso_id: int, db: Session = Depends(get_db)):
    curso = db.query(Curso).filter(Curso.id == curso_id).first()

    if not curso:
        raise HTTPException(
            status_code=404,
            detail="Curso no encontrado"
        )

    return curso


@router.post("/", response_model=CursoResponse)
def crear_curso(
    curso: CursoCreate,
    db: Session = Depends(get_db),
    usuario=Depends(verify_token)
):
    nuevo_curso = Curso(
        nombre=curso.nombre,
        descripcion=curso.descripcion,
        cupo=curso.cupo
    )

    db.add(nuevo_curso)
    db.commit()
    db.refresh(nuevo_curso)

    return nuevo_curso


@router.put("/{curso_id}", response_model=CursoResponse)
def actualizar_curso(
    curso_id: int,
    datos: CursoCreate,
    db: Session = Depends(get_db),
    usuario=Depends(verify_token)
):
    curso = db.query(Curso).filter(
        Curso.id == curso_id
    ).first()

    if not curso:
        raise HTTPException(
            status_code=404,
            detail="Curso no encontrado"
        )

    curso.nombre = datos.nombre
    curso.descripcion = datos.descripcion
    curso.cupo = datos.cupo

    db.commit()
    db.refresh(curso)

    return curso


@router.delete("/{curso_id}")
def eliminar_curso(
    curso_id: int,
    db: Session = Depends(get_db),
    usuario=Depends(verify_token)
):
    curso = db.query(Curso).filter(
        Curso.id == curso_id
    ).first()

    if not curso:
        raise HTTPException(
            status_code=404,
            detail="Curso no encontrado"
        )

    db.delete(curso)
    db.commit()

    return {
        "mensaje": "Curso eliminado correctamente"
    }