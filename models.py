# models.py
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from uuid import UUID, uuid4
from datetime import datetime


class UserBase(BaseModel):
    name: str = Field(..., example="Alice Smith")
    email: EmailStr = Field(..., example="alice@example.com")
    phone: str = Field(..., example="123-456-7890")


class User(UserBase):
    user_id: UUID
    wallet_balance: float = 0.0


class WalletUpdateRequest(BaseModel):
    amount: float = Field(..., example=100.0)


class Transaction(BaseModel):
    transaction_id: UUID
    user_id: UUID
    amount: float
    timestamp: datetime