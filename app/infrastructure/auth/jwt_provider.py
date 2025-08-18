from datetime import datetime, timedelta
from jose import jwt
from app.core.config import settings

class JWTProvider:
    def __init__(self):
        self.secret = settings.JWT_SECRET
        self.algorithm = settings.JWT_ALG

    def create_access_token(self, subject: str, org_id: str, roles: list, expires_delta: timedelta = None):
        to_encode = {"sub": subject, "org_id": org_id, "roles": roles}
        if expires_delta:
            expire = datetime.utcnow() + expires_delta
        else:
            expire = datetime.utcnow() + timedelta(minutes=15)  # Default access token expiration
        to_encode.update({"exp": expire})
        return jwt.encode(to_encode, self.secret, algorithm=self.algorithm)

    def decode_token(self, token: str):
        try:
            payload = jwt.decode(token, self.secret, algorithms=[self.algorithm])
            return payload
        except jwt.JWTError:
            return None