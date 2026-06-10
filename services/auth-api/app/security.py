from datetime import datetime, timedelta

from jose import jwt
from jose import JWTError

from fastapi import HTTPException
from fastapi import Depends

from fastapi.security import HTTPBearer
from fastapi.security import HTTPAuthorizationCredentials


SECRET_KEY = "educontrol-secret-key"
ALGORITHM = "HS256"

security = HTTPBearer()


def create_access_token(data: dict):

    payload = data.copy()

    expire = datetime.utcnow() + timedelta(hours=2)

    payload.update({
        "exp": expire
    })

    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )


def verify_token(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):

    token = credentials.credentials

    print("\n========== JWT DEBUG ==========")
    print("TOKEN RECIBIDO:")
    print(token)

    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        print("PAYLOAD DECODIFICADO:")
        print(payload)
        print("================================\n")

        return payload

    except JWTError as e:

        print("\n========== JWT ERROR ==========")
        print("TOKEN:")
        print(token)
        print("ERROR:")
        print(str(e))
        print("================================\n")

        raise HTTPException(
            status_code=401,
            detail="Token inválido"
        )