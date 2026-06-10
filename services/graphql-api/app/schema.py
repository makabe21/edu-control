import strawberry

from .database import SessionLocal
from .models import CursoModel


@strawberry.type
class Curso:
    id: int
    nombre: str
    descripcion: str


@strawberry.type
class Query:

    @strawberry.field
    def cursos(self) -> list[Curso]:
        db = SessionLocal()
        cursos_db = db.query(CursoModel).all()
        db.close()

        return [
            Curso(
                id=curso.id,
                nombre=curso.nombre,
                descripcion=curso.descripcion
            )
            for curso in cursos_db
        ]

    @strawberry.field
    def curso(self, id: int) -> Curso | None:
        db = SessionLocal()
        curso_db = db.query(CursoModel).filter(
            CursoModel.id == id
        ).first()
        db.close()

        if not curso_db:
            return None

        return Curso(
            id=curso_db.id,
            nombre=curso_db.nombre,
            descripcion=curso_db.descripcion
        )


@strawberry.type
class Mutation:

    @strawberry.mutation
    def crear_curso(
        self,
        nombre: str,
        descripcion: str
    ) -> Curso:
        db = SessionLocal()

        nuevo = CursoModel(
            nombre=nombre,
            descripcion=descripcion
        )

        db.add(nuevo)
        db.commit()
        db.refresh(nuevo)
        db.close()

        return Curso(
            id=nuevo.id,
            nombre=nuevo.nombre,
            descripcion=nuevo.descripcion
        )

    @strawberry.mutation
    def actualizar_curso(
        self,
        id: int,
        nombre: str,
        descripcion: str
    ) -> Curso | None:
        db = SessionLocal()

        curso = db.query(CursoModel).filter(
            CursoModel.id == id
        ).first()

        if not curso:
            db.close()
            return None

        curso.nombre = nombre
        curso.descripcion = descripcion

        db.commit()
        db.refresh(curso)
        db.close()

        return Curso(
            id=curso.id,
            nombre=curso.nombre,
            descripcion=curso.descripcion
        )


schema = strawberry.Schema(
    query=Query,
    mutation=Mutation
)