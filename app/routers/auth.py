from fastapi import APIRouter, HTTPException
from passlib.context import CryptContext
from app.database import users_collection
from app.schemas.user_schema import UserCreate, UserLogin

router = APIRouter()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str):
    return pwd_context.hash(password)

def verify_password(password, hashed):
    return pwd_context.verify(password, hashed)

@router.post("/signup")
async def signup(user: UserCreate):
    if await users_collection.find_one({"email": user.email}):
        raise HTTPException(400, "User already exists")

    await users_collection.insert_one({
        "email": user.email,
        "password": hash_password(user.password)
    })
    return {"message": "Signup successful"}

@router.post("/login")
async def login(user: UserLogin):
    db_user = await users_collection.find_one({"email": user.email})
    if not db_user or not verify_password(user.password, db_user["password"]):
        raise HTTPException(401, "Invalid credentials")

    return {"message": "Login successful"}
