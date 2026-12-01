from fastapi import FastAPI
from db import engine, Base
import models
from router import auth, expense


app = FastAPI()
app.include_router(auth.router)
app.include_router(expense.router)
Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
  return {
    "message": "Personal finance management app running"
  }
@app.get("/about")
def about():
  return {
    "message": "About Personal finance management app"
  }


