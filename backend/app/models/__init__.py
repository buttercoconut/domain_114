"""SQLAlchemy ORM models for the application."""

from sqlalchemy import Column, Integer, String, Date, JSON, ForeignKey, Enum
from sqlalchemy.orm import relationship
from .database import Base
import enum

class PolicyStatus(str, enum.Enum):
    ACTIVE = "active"
    CANCELLED = "cancelled"
    EXPIRED = "expired"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    age = Column(Integer, nullable=False)

    policies = relationship("Policy", back_populates="user")

class InsuranceProduct(Base):
    __tablename__ = "insurance_products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String)
    coverage_details = Column(JSON, nullable=False)
    base_premium = Column(Integer, nullable=False)

    policies = relationship("Policy", back_populates="product")

class Policy(Base):
    __tablename__ = "policies"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    product_id = Column(Integer, ForeignKey("insurance_products.id"), nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    status = Column(Enum(PolicyStatus), default=PolicyStatus.ACTIVE, nullable=False)
    coverage_details = Column(JSON, nullable=False)

    user = relationship("User", back_populates="policies")
    product = relationship("InsuranceProduct", back_populates="policies")
    claims = relationship("Claim", back_populates="policy")

class Claim(Base):
    __tablename__ = "claims"

    id = Column(Integer, primary_key=True, index=True)
    policy_id = Column(Integer, ForeignKey("policies.id"), nullable=False)
    claim_date = Column(Date, nullable=False)
    amount = Column(Integer, nullable=False)
    description = Column(String)
    status = Column(String, default="pending", nullable=False)

    policy = relationship("Policy", back_populates="claims")
