from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from .database import Base

class Usuario(Base):

    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True)
    nombre = Column(String(100))
    email = Column(String(100))
    password = Column(String(255))
    rol = Column(String(20))