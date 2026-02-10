from pydantic import BaseModel, EmailStr

class User(BaseModel):
    email: EmailStr
    password: str
    is_admin: bool = True  # single admin user
