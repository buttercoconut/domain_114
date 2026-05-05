"""Insurance product API routes."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import get_session
from ..services.insurance_product_service import InsuranceProductService
from ..models.schemas import InsuranceProductCreate, InsuranceProductRead

router = APIRouter()

@router.post("/", response_model=InsuranceProductRead, status_code=status.HTTP_201_CREATED)
async def create_product(product_in: InsuranceProductCreate, db: AsyncSession = Depends(get_session)):
    service = InsuranceProductService(db)
    try:
        return await service.create_product(product_in)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{product_id}", response_model=InsuranceProductRead)
async def read_product(product_id: int, db: AsyncSession = Depends(get_session)):
    service = InsuranceProductService(db)
    try:
        return await service.get_product(product_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="Product not found")

@router.get("/", response_model=list[InsuranceProductRead])
async def list_products(db: AsyncSession = Depends(get_session)):
    service = InsuranceProductService(db)
    return await service.list_products()
