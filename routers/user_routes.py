# routers/user_routes.py
from fastapi import APIRouter, HTTPException, Path, Body
from typing import List
from uuid import UUID
from models import WalletUpdateRequest
from schemas import UserResponse, WalletUpdateResponse, TransactionResponse
import data_store

router = APIRouter()


@router.get("/", response_model=List[UserResponse], summary="List all users with wallet balance")
def list_users():
    """
    Retrieve a list of all users with their wallet balances.
    """
    return data_store.get_all_users()


@router.put(
    "/{user_id}/wallet",
    response_model=WalletUpdateResponse,
    summary="Add or update wallet amount for a user",
)
def update_wallet(
    user_id: UUID = Path(..., description="The ID of the user to update wallet for"),
    wallet_update: WalletUpdateRequest = Body(...),
):
    """
    Add or update the wallet balance of a specific user.
    """
    user = data_store.get_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if wallet_update.amount == 0:
        raise HTTPException(status_code=400, detail="Amount must not be zero")

    updated_user = data_store.update_wallet(user_id, wallet_update.amount)
    return WalletUpdateResponse(user_id=user_id, wallet_balance=updated_user.wallet_balance)


@router.get(
    "/{user_id}/transactions",
    response_model=List[TransactionResponse],
    summary="Get all wallet transactions for a user",
)
def get_transactions(user_id: UUID = Path(..., description="The ID of the user to get transactions for")):
    """
    Retrieve all wallet transactions for a specific user.
    """
    user = data_store.get_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    txns = data_store.get_transactions(user_id)
    return txns
