"""User API routes."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import get_session
from ..services.user_service import UserService
from ..models.schemas import UserCreate, UserRead

router = APIRouter()

@router.post("/", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def create_user(user_in: UserCreate, db: AsyncSession = Depends(get_session)):
    service = UserService(db)
    try:
        return await service.create_user(user_in)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{user_id}", response_model=UserRead)
async def read_user(user_id: int, db: AsyncSession = Depends(get_session)):
    service = UserService(db)
    try:
        return await service.get_user(user_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="User not found")

@router.get("/", response_model=list[UserRead])
async def list_users(db: AsyncSession = Depends(get_session)):
    service = UserService(db)
    return await service.list_users()
