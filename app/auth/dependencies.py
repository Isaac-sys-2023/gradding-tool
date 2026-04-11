from app.models.user import User
from typing import Annotated
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from app.core.database import get_db
from sqlalchemy.orm import Session
from app.auth.jwt import decode_access_token
from app.exceptions.auth import InvalidTokenException, TokenExpiredException

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

async def get_current_user(
    token: Annotated[str, Depends(oauth2_scheme)],
    db: Annotated[Session, Depends(get_db)]
) -> User:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = decode_access_token(token)
        user_id: str = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except InvalidTokenException:
        raise HTTPException(401, detail="Token inválido")
    except TokenExpiredException:
        raise HTTPException(401, detail="Token expirado")
    
    # TODO: reemplazar con UserRepository.get_by_id cuando esté implementado
    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise credentials_exception
    return user