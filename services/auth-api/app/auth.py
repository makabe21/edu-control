from sqlalchemy.orm import Session

from .models import Usuario

def authenticate_user(
    db: Session,
    email: str,
    password: str
):

    user = db.query(Usuario).filter(
        Usuario.email == email
    ).first()

    if not user:
        return None

    if user.password != password:
        return None

    return user