from pydantic import BaseModel


class CursoBase(BaseModel):
    nombre: str
    descripcion: str
    cupo: int


class CursoCreate(CursoBase):
    pass


class CursoResponse(CursoBase):
    id: int

    class Config:
        from_attributes = True
class InscripcionCreate(BaseModel):
    usuario_id: int
    curso_id: int


class InscripcionResponse(BaseModel):
    id: int
    usuario_id: int
    curso_id: int

    class Config:
        from_attributes = True