from fastapi import APIRouter, HTTPException, Depends
from app.application.users.use_cases import RegisterUser, LoginUser
from app.interfaces.api.deps import get_current_user

router = APIRouter()

@router.post("/auth/register")
async def register_user(email: str, password: str, org_id: str):
    user = await RegisterUser(email=email, password=password, org_id=org_id)
    if not user:
        raise HTTPException(status_code=400, detail="User registration failed")
    return {"message": "User registered successfully"}

@router.post("/auth/login")
async def login_user(email: str, password: str):
    tokens = await LoginUser(email=email, password=password)
    if not tokens:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return tokens

@router.get("/auth/me")
async def get_me(current_user=Depends(get_current_user)):
    return current_user