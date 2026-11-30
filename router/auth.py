from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import select

from db import get_db
from schemas import UserCreate, UserLogin
from models import User
from security import hash_password, verify_password, create_access_token, get_current_user


router = APIRouter(prefix="/user", tags=["Authentication"])

@router.post("/register")
def register(user: UserCreate, db:Session = Depends(get_db)): # We are getting a session object from get_db func

  password = hash_password(user.password)

  new_user = User(
    name=user.name,
    email=user.email,
    hash_password=password
  )

  db.add(new_user)
  db.commit()
  db.refresh(new_user)

  return {
    "message": "User Registered Successfully",
    "user_id": new_user.id
  }


@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
  db_user = db.execute(select(User).where(User.email == user.email)).scalar_one_or_none()

  # Here we are selecting/getting the user whose email is equal to the email provided by the user 
  # .scalar_one_or_none means return the user or return none

  if not db_user:
    return{
      "error": "Invalid email or password"
    }

  print(db_user)

  verified = verify_password(user.password, db_user.hash_password)

  if not verified:
    return{
      "error": "Invalid email or password"
    }

  # Token Generation

  token = create_access_token(db_user.id)

  return {
    "message": "Logged In Succesfully",
    "access_token": token
  }


@router.get("/me")
def profile(current_user: User = Depends(get_current_user)):
  return {
    "id": current_user.id,
    "name": current_user.name,
    "email": current_user.email
  }