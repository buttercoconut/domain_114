"""Service layer for claim operations."""

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from ..models import Claim
from ..models.schemas import ClaimCreate, ClaimRead

class ClaimService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_claim(self, claim_in: ClaimCreate) -> ClaimRead:
        claim = Claim(**claim_in.dict())
        self.db.add(claim)
        await self.db.commit()
        await self.db.refresh(claim)
        return ClaimRead.from_orm(claim)

    async def get_claim(self, claim_id: int) -> ClaimRead:
        result = await self.db.execute(select(Claim).where(Claim.id == claim_id))
        claim = result.scalar_one_or_none()
        if not claim:
            raise ValueError("Claim not found")
        return ClaimRead.from_orm(claim)

    async def list_claims(self) -> list[ClaimRead]:
        result = await self.db.execute(select(Claim))
        claims = result.scalars().all()
        return [ClaimRead.from_orm(c) for c in claims]
