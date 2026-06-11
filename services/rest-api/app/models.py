from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import DateTime

from sqlalchemy.sql import func

from .database import Base


class Curso(Base):
    __tablename__ = "cursos"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    nombre = Column(
        String(100),
        nullable=False
    )

    descripcion = Column(
        String(255)
    )

    cupo = Column(
        Integer,
        nullable=False
    )


class Inscripcion(Base):
    __tablename__ = "inscripciones"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    usuario_id = Column(
        Integer,
        nullable=False
    )

    curso_id = Column(
        Integer,
        nullable=False
    )

    fecha = Column(
        DateTime,
        server_default=func.now()
    )