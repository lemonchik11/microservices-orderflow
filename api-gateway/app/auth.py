import jwt

from pydantic import ValidationError
from fastapi import HTTPException, status, Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.schemas import CurrentUser
from app.config import settings



def decode_access_token(
    token: str
) -> CurrentUser:
    try:
        payload = jwt.decode(
            jwt=token,
            key=settings.jwt_secret.get_secret_value(),
            algorithms=[settings.jwt_algorithm]
        )
        return CurrentUser(id=payload['user_id'], email=payload['email'])
    except (jwt.PyJWTError, ValidationError):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)



def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(HTTPBearer())
) -> CurrentUser:
    if credentials is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

    return decode_access_token(credentials.credentials)