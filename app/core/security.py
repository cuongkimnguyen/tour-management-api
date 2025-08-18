from passlib.context import CryptContext
from jose import JWTError, jwt
from datetime import datetime, timedelta
from app.core.config import settings

class Security:
    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
    
    @classmethod
    def hash_password(cls, password: str) -> str:
        return cls.pwd_context.hash(password)

    @classmethod
    def verify_password(cls, plain_password: str, hashed_password: str) -> bool:
        return cls.pwd_context.verify(plain_password, hashed_password)

    @classmethod
    def create_jwt(cls, subject: str, org_id: str, roles: list[str], expires_delta: timedelta = None) -> str:
        to_encode = {"sub": subject, "org_id": org_id, "roles": roles}
        if expires_delta:
            to_encode.update({"exp": datetime.utcnow() + expires_delta})
        else:
            to_encode.update({"exp": datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)})
        return jwt.encode(to_encode, settings.JWT_SECRET, algorithm=settings.JWT_ALG)

    @classmethod
    def decode_jwt(cls, token: str):
        try:
            payload = jwt.decode(token, settings.JWT_SECRET, algorithms=[settings.JWT_ALG])
            return payload
        except JWTError:
            return None