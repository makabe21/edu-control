from fastapi import FastAPI
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from .database import SessionLocal
from .schemas import LoginRequest
from .security import create_access_token
from .security import verify_token
from .auth import authenticate_user

app = FastAPI(
    title="EduControl Auth API",
    description="Microservicio de autenticación con JWT",
    version="1.0.0"
)

def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()

@app.post("/login")
def login(
    data: LoginRequest,
    db: Session = Depends(get_db)
):

    user = authenticate_user(
        db,
        data.email,
        data.password
    )

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Credenciales inválidas"
        )

    token = create_access_token({
        "sub": user.email,
        "rol": user.rol
    })

    return {
        "access_token": token,
        "token_type": "bearer"
    }


# NUEVO ENDPOINT PROTEGIDO

@app.get("/perfil")
def perfil(
    usuario=Depends(verify_token)
):
    return {
        "mensaje": "Acceso autorizado",
        "usuario": usuario
    }