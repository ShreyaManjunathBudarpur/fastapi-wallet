# schemas.py
from pydantic import BaseModel
from uuid import UUID
from datetime import datetime


class UserResponse(BaseModel):
    user_id: UUID
    name: str
    email: str
    phone: str
    wallet_balance: float


class WalletUpdateResponse(BaseModel):
    user_id: UUID
    wallet_balance: float


class TransactionResponse(BaseModel):
    transaction_id: UUID
    amount: float
    timestamp: datetime