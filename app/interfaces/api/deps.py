from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from app.core.config import settings
from app.infrastructure.auth.jwt_provider import JWTProvider
from app.infrastructure.db.repositories.user_repo import UserRepository

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, settings.JWT_SECRET, algorithms=[settings.JWT_ALG])
        user_id = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
        return {"user_id": user_id, "org_id": payload.get("org_id"), "roles": payload.get("roles", [])}
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")

def require_permissions(required: list[str]):
    def wrapper(user=Depends(get_current_user), repo: UserRepository = Depends()):
        if "ADMIN" in user["roles"]:
            return user
        perms = repo.get_permissions(user_id=user["user_id"], org_id=user["org_id"])
        if not set(required).issubset(perms):
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Forbidden")
        return user
    return wrapper