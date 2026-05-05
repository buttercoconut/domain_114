"""Pydantic schemas for API payloads."""

from datetime import date
from typing import Optional, List
from pydantic import BaseModel, EmailStr, Field
from enum import Enum

class PolicyStatus(str, Enum):
    ACTIVE = "active"
    CANCELLED = "cancelled"
    EXPIRED = "expired"

# User schemas
class UserBase(BaseModel):
    name: str
    email: EmailStr
    age: int

class UserCreate(UserBase):
    pass

class UserRead(UserBase):
    id: int

    class Config:
        orm_mode = True

# InsuranceProduct schemas
class InsuranceProductBase(BaseModel):
    name: str
    description: Optional[str] = None
    coverage_details: dict
    base_premium: int

class InsuranceProductCreate(InsuranceProductBase):
    pass

class InsuranceProductRead(InsuranceProductBase):
    id: int

    class Config:
        orm_mode = True

# Policy schemas
class PolicyBase(BaseModel):
    user_id: int
    product_id: int
    start_date: date
    end_date: date
    coverage_details: dict

class PolicyCreate(PolicyBase):
    pass

class PolicyRead(PolicyBase):
    id: int
    status: PolicyStatus

    class Config:
        orm_mode = True

# Claim schemas
class ClaimBase(BaseModel):
    policy_id: int
    claim_date: date
    amount: int
    description: Optional[str] = None

class ClaimCreate(ClaimBase):
    pass

class ClaimRead(ClaimBase):
    id: int
    status: str

    class Config:
        orm_mode = True
