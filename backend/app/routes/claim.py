"""Claim API routes."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import get_session
from ..services.claim_service import ClaimService
from ..models.schemas import ClaimCreate, ClaimRead

router = APIRouter()

@router.post("/", response_model=ClaimRead, status_code=status.HTTP_201_CREATED)
async def create_claim(claim_in: ClaimCreate, db: AsyncSession = Depends(get_session)):
    service = ClaimService(db)
    try:
        return await service.create_claim(claim_in)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{claim_id}", response_model=ClaimRead)
async def read_claim(claim_id: int, db: AsyncSession = Depends(get_session)):
    service = ClaimService(db)
    try:
        return await service.get_claim(claim_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="Claim not found")

@router.get("/", response_model=list[ClaimRead])
async def list_claims(db: AsyncSession = Depends(get_session)):
    service = ClaimService(db)
    return await service.list_claims()
