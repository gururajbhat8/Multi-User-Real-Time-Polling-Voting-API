from fastapi import APIRouter
from app.schemas.user import UserCreate, User
from app.services.user_service import create_user_service

router = APIRouter()

@router.post("/register", response_model= User, status_code=201)
def create_user(user: UserCreate):
    return create_user_service(user=user)