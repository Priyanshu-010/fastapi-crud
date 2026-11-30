# We have to write this just once and copy it in all other projects. It is a standard way to connect to the database.
# Check notes.txt for more details.

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase



DATABASE_URL = "sqlite:///./expense_tracker.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(bind=engine)

def get_db():
  db = SessionLocal()
  try:
    yield db
  finally:
    db.close()

class Base(DeclarativeBase):
  pass