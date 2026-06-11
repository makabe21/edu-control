import strawberry

from .database import SessionLocal
from .models import CursoModel


@strawberry.type
class Usuario:
    id: int
    nombre: str
    email: str
    rol: str


@strawberry.type
class Curso:
    id: int
    nombre: str
    descripcion: str
    cupo: int
    creador_id: int | None


@strawberry.type
class CursoConCreador:
    id: int
    nombre: str
    descripcion: str
    cupo: int
    creador: Usuario | None


@strawberry.type
class Mensaje:
    mensaje: str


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
                descripcion=curso.descripcion,
                cupo=curso.cupo,
                creador_id=curso.creador_id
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
            descripcion=curso_db.descripcion,
            cupo=curso_db.cupo,
            creador_id=curso_db.creador_id
        )


@strawberry.type
class Mutation:

    @strawberry.mutation
    def crear_curso(
        self,
        nombre: str,
        descripcion: str,
        cupo: int
    ) -> Curso:
        db = SessionLocal()

        nuevo = CursoModel(
            nombre=nombre,
            descripcion=descripcion,
            cupo=cupo,
            creador_id=1
        )

        db.add(nuevo)
        db.commit()
        db.refresh(nuevo)

        curso_respuesta = Curso(
            id=nuevo.id,
            nombre=nuevo.nombre,
            descripcion=nuevo.descripcion,
            cupo=nuevo.cupo,
            creador_id=nuevo.creador_id
        )

        db.close()

        return curso_respuesta

    @strawberry.mutation
    def actualizar_curso(
        self,
        id: int,
        nombre: str,
        descripcion: str,
        cupo: int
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
        curso.cupo = cupo

        db.commit()
        db.refresh(curso)

        curso_respuesta = Curso(
            id=curso.id,
            nombre=curso.nombre,
            descripcion=curso.descripcion,
            cupo=curso.cupo,
            creador_id=curso.creador_id
        )

        db.close()

        return curso_respuesta


schema = strawberry.Schema(
    query=Query,
    mutation=Mutation
)