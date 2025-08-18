from app.domain.users.entities import User, Role
from app.domain.users.value_objects import Email, PasswordHash
from app.infrastructure.db.repositories.user_repo import IUserRepository

class UserService:
    def __init__(self, user_repository: IUserRepository):
        self.user_repository = user_repository

    def register_user(self, email: Email, password: str) -> User:
        password_hash = PasswordHash.create_hash(password)
        user = User(email=email, password_hash=password_hash)
        return self.user_repository.add(user)

    def get_user_by_email(self, email: Email) -> User:
        return self.user_repository.get_by_email(email)

    def assign_role(self, user: User, role: Role) -> None:
        self.user_repository.assign_role(user, role)