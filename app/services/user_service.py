from app.schemas.user import UserCreate, UserInDB
from app.security import get_password_hash
from app.database import users_db
from fastapi import HTTPException

def create_user_service(user : UserCreate) -> UserInDB:
    if user.username in users_db:
        raise HTTPException(status_code=400, detail="Username already registered.") 

    hashed_password = get_password_hash(user.password)

    user_in_db = UserInDB(username=user.username, hashed_password=hashed_password)

    users_db[user.username] = user_in_db

    return user_in_db