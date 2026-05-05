"""Service layer for policy operations and recommendation logic."""

from datetime import date
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from ..models import Policy, InsuranceProduct, User
from ..models.schemas import PolicyCreate, PolicyRead

class PolicyService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_policy(self, policy_in: PolicyCreate) -> PolicyRead:
        policy = Policy(**policy_in.dict())
        self.db.add(policy)
        await self.db.commit()
        await self.db.refresh(policy)
        return PolicyRead.from_orm(policy)

    async def get_policy(self, policy_id: int) -> PolicyRead:
        result = await self.db.execute(select(Policy).where(Policy.id == policy_id))
        policy = result.scalar_one_or_none()
        if not policy:
            raise ValueError("Policy not found")
        return PolicyRead.from_orm(policy)

    async def list_policies(self) -> List[PolicyRead]:
        result = await self.db.execute(select(Policy))
        policies = result.scalars().all()
        return [PolicyRead.from_orm(p) for p in policies]

    # Simple recommendation: return products that cover user's age and are within date range
    async def recommend_products(self, user_id: int, start: date, end: date) -> List[InsuranceProduct]:
        # For demo purposes, we just return all products; real logic would filter
        result = await self.db.execute(select(InsuranceProduct))
        products = result.scalars().all()
        return products
