from fastapi import APIRouter, Depends, HTTPException
from app.schemas.user import UserCreate, User
from app.services.user_service import create_user_service
from app.security import create_access_token
from fastapi.security import OAuth2PasswordRequestForm
from app.services.user_service import create_user_service, authenticate_user


router = APIRouter()

@router.post("/register", response_model= User, status_code=201)
def create_user(user: UserCreate):
    return create_user_service(user=user)

@router.post("/token")
def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends()):

    user = authenticate_user(form_data.username, form_data.password)

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Incorrect username and password",
            headers={"WWW-Authenticate": "Bearer"}
        )
    
    access_token = create_access_token(data={"sub":user.username})

    return{
        "access_token": access_token,
        "token_type": "bearer"
    }