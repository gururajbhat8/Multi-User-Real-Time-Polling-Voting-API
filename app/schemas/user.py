from pydantic import BaseModel, field_validator

class UserBase(BaseModel):
    username: str


class UserCreate(UserBase):
    password: str

    @field_validator('password')
    @classmethod
    def password_lenght(cls,v:str) -> str :
        if len(v.encode('utf-8'))> 72:
            raise ValueError('Password cannot be longer than 72 characters.')

        return v
    
    
class User(UserBase):
    pass 

class UserInDB(UserBase):
    hashed_password : str