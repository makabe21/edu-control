from sqlalchemy import Column, Integer, String

from .database import Base


class CursoModel(Base):
    __tablename__ = "cursos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    descripcion = Column(String(255))
    cupo = Column(Integer, nullable=False)
    creador_id = Column(Integer)