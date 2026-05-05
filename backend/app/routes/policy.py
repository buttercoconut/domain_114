"""Policy API routes."""

from fastapi import APIRouter, Depends, HTTPException, status
from datetime import date
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import get_session
from ..services.policy_service import PolicyService
from ..models.schemas import PolicyCreate, PolicyRead

router = APIRouter()

@router.post("/", response_model=PolicyRead, status_code=status.HTTP_201_CREATED)
async def create_policy(policy_in: PolicyCreate, db: AsyncSession = Depends(get_session)):
    service = PolicyService(db)
    try:
        return await service.create_policy(policy_in)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{policy_id}", response_model=PolicyRead)
async def read_policy(policy_id: int, db: AsyncSession = Depends(get_session)):
    service = PolicyService(db)
    try:
        return await service.get_policy(policy_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="Policy not found")

@router.get("/", response_model=list[PolicyRead])
async def list_policies(db: AsyncSession = Depends(get_session)):
    service = PolicyService(db)
    return await service.list_policies()

@router.get("/recommend", response_model=list[PolicyRead])
async def recommend_policies(user_id: int, start: date, end: date, db: AsyncSession = Depends(get_session)):
    service = PolicyService(db)
    products = await service.recommend_products(user_id, start, end)
    # Convert to PolicyRead for demo; in real case we would build Policy objects
    return []
