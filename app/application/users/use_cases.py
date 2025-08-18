from app.domain.users.entities import User
from app.domain.users.repositories import IUserRepository
from app.core.security import PasswordHasher
from app.core.config import settings

class RegisterUser:
    def __init__(self, user_repo: IUserRepository, password_hasher: PasswordHasher):
        self.user_repo = user_repo
        self.password_hasher = password_hasher

    def execute(self, email: str, password: str) -> User:
        hashed_password = self.password_hasher.hash(password)
        user = User(email=email, password_hash=hashed_password)
        return self.user_repo.add(user)

class LoginUser:
    def __init__(self, user_repo: IUserRepository, password_hasher: PasswordHasher):
        self.user_repo = user_repo
        self.password_hasher = password_hasher

    def execute(self, email: str, password: str) -> User:
        user = self.user_repo.get_by_email(email)
        if user and self.password_hasher.verify(password, user.password_hash):
            return user
        raise ValueError("Invalid credentials")

class AssignRole:
    def __init__(self, user_repo: IUserRepository):
        self.user_repo = user_repo

    def execute(self, user_id: int, role_code: str):
        user = self.user_repo.get(user_id)
        user.assign_role(role_code)
        self.user_repo.update(user)