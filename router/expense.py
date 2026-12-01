from datetime import datetime
from calendar import monthrange

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from db import get_db
from models import Transaction, User
from schemas import TransactionCreate
from security import get_current_user

router = APIRouter(prefix="/transactions", tags=["Expenses"])

@router.post("/add")
def create_transaction(
  transaction: TransactionCreate,
  current_user: User = Depends(get_current_user),
  db: Session = Depends(get_db) 
):
  new_transaction = Transaction(
    amount = transaction.amount,
    type = transaction.type,
    category = transaction.category,
    description = transaction.description,
    user_id = current_user.id
  )

  db.add(new_transaction)
  db.commit()
  db.refresh(new_transaction)

  return {
    "message": "Transaction added successfully",
    "transaction_id": new_transaction.id
  }

@router.get("/all")
def get_all_transaction(
  current_user: User = Depends(get_current_user),
  db: Session = Depends(get_db)
):
  transactions = db.execute(select(Transaction).where(Transaction.user_id == current_user.id)).scalars().all()

  return transactions

@router.delete("/transaction_id")
def delete_transaction(
  transaction_id: int,
  current_user: User = Depends(get_current_user),
  db: Session = Depends(get_db)
):
  transaction = db.execute(select(Transaction).where(Transaction.id == transaction_id)).scalar_one_or_none()

  if not transaction:
    raise HTTPException(
      status_code=404, 
      detail="Transaction not found"
    )

  db.delete(transaction)
  db.commit()

  return {
    "message": "Transaction deleted successfully"
  }