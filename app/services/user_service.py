from app.schemas.user import UserCreate, UserInDB
from app.security import get_password_hash, verify_password, create_access_token
from app.database import users_db
from fastapi import HTTPException



def create_user_service(user : UserCreate) -> UserInDB:
    if user.username in users_db:
        raise HTTPException(status_code=400, detail="Username already registered.") 

    hashed_password = get_password_hash(user.password)

    user_in_db = UserInDB(username=user.username, hashed_password=hashed_password)

    users_db[user.username] = user_in_db

    return user_in_db

def authenticate_user(username : str , password: str):
    user = users_db.get(username)

    if not user:
        return False
    
    if not verify_password(password, user.hashed_password):
        return False
    
    return user
