# data_store.py
from typing import Dict, List
from models import User, Transaction
from uuid import UUID, uuid4
from datetime import datetime

# In-memory data stores
users: Dict[UUID, User] = {}
transactions: Dict[UUID, List[Transaction]] = {}


# Initialize with 2 sample users for testing
def init_data():
    from models import User
    user1 = User(
        user_id=uuid4(),
        name="Alice Smith",
        email="alice@example.com",
        phone="123-456-7890",
        wallet_balance=0.0,
    )
    user2 = User(
        user_id=uuid4(),
        name="Bob Johnson",
        email="bob@example.com",
        phone="987-654-3210",
        wallet_balance=0.0,
    )
    users[user1.user_id] = user1
    users[user2.user_id] = user2
    transactions[user1.user_id] = []
    transactions[user2.user_id] = []


def get_all_users():
    return list(users.values())


def get_user(user_id: UUID):
    return users.get(user_id)


def update_wallet(user_id: UUID, amount: float):
    user = users.get(user_id)
    if user:
        user.wallet_balance += amount
        # Log transaction
        txn = Transaction(
            transaction_id=uuid4(),
            user_id=user_id,
            amount=amount,
            timestamp=datetime.utcnow(),
        )
        transactions[user_id].append(txn)
        return user
    return None


def get_transactions(user_id: UUID):
    return transactions.get(user_id, [])


init_data()