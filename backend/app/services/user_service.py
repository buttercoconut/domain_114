"""Service layer for user operations."""

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from ..models import User
from ..models.schemas import UserCreate, UserRead

class UserService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_user(self, user_in: UserCreate) -> UserRead:
        user = User(**user_in.dict())
        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)
        return UserRead.from_orm(user)

    async def get_user(self, user_id: int) -> UserRead:
        result = await self.db.execute(select(User).where(User.id == user_id))
        user = result.scalar_one_or_none()
        if not user:
            raise ValueError("User not found")
        return UserRead.from_orm(user)

    async def list_users(self) -> list[UserRead]:
        result = await self.db.execute(select(User))
        users = result.scalars().all()
        return [UserRead.from_orm(u) for u in users]
