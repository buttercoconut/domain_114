"""Service layer for insurance product operations."""

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from ..models import InsuranceProduct
from ..models.schemas import InsuranceProductCreate, InsuranceProductRead

class InsuranceProductService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_product(self, product_in: InsuranceProductCreate) -> InsuranceProductRead:
        product = InsuranceProduct(**product_in.dict())
        self.db.add(product)
        await self.db.commit()
        await self.db.refresh(product)
        return InsuranceProductRead.from_orm(product)

    async def get_product(self, product_id: int) -> InsuranceProductRead:
        result = await self.db.execute(select(InsuranceProduct).where(InsuranceProduct.id == product_id))
        product = result.scalar_one_or_none()
        if not product:
            raise ValueError("Product not found")
        return InsuranceProductRead.from_orm(product)

    async def list_products(self) -> list[InsuranceProductRead]:
        result = await self.db.execute(select(InsuranceProduct))
        products = result.scalars().all()
        return [InsuranceProductRead.from_orm(p) for p in products]
