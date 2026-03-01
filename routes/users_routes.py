from fastapi import APIRouter, Depends, FastAPI, HTTPException, status

users_router = APIRouter()

from sqlalchemy.orm import Session
from config.config import get_db
from models.users_model import User

@users_router.get("/users")
def get_users(db: Session = Depends(get_db)):
    return db.query(User).all()