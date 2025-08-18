from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.domain.users.repositories import IUserRepository
from app.domain.users.entities import User
from app.infrastructure.db.models.user_models import UserModel

class UserRepository(IUserRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_user_by_id(self, user_id: int) -> User:
        result = await self.session.execute(select(UserModel).where(UserModel.id == user_id))
        user_model = result.scalars().first()
        return User.from_orm(user_model) if user_model else None

    async def get_user_by_email(self, email: str) -> User:
        result = await self.session.execute(select(UserModel).where(UserModel.email == email))
        user_model = result.scalars().first()
        return User.from_orm(user_model) if user_model else None

    async def create_user(self, user: User) -> User:
        user_model = UserModel(**user.dict())
        self.session.add(user_model)
        await self.session.commit()
        await self.session.refresh(user_model)
        return User.from_orm(user_model)

    async def update_user(self, user: User) -> User:
        user_model = await self.get_user_by_id(user.id)
        if user_model:
            for key, value in user.dict(exclude_unset=True).items():
                setattr(user_model, key, value)
            await self.session.commit()
            await self.session.refresh(user_model)
            return User.from_orm(user_model)
        return None

    async def delete_user(self, user_id: int) -> None:
        user_model = await self.get_user_by_id(user_id)
        if user_model:
            await self.session.delete(user_model)
            await self.session.commit()