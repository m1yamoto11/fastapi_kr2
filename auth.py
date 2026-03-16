from fastapi import APIRouter, HTTPException, Response, Cookie
from pydantic import BaseModel
import uuid
from itsdangerous import URLSafeTimedSerializer
import os
import time
from typing import Optional

router = APIRouter()

SECRET_KEY = "my-super-secret-key-2024"
serializer = URLSafeTimedSerializer(SECRET_KEY)

class LoginData(BaseModel):
    username: str
    password: str

VALID_CREDENTIALS = {"user123": "password123", "admin": "admin123"}

@router.post("/login")
async def login(login_data: LoginData, response: Response):
    if login_data.username not in VALID_CREDENTIALS or \
       VALID_CREDENTIALS[login_data.username] != login_data.password:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    user_id = str(uuid.uuid4())
    timestamp = int(time.time())
    token_data = f"{user_id}.{timestamp}"
    signature = serializer.dumps(token_data)
    
    response.set_cookie(
        key="session_token",
        value=signature,
        httponly=True,
        max_age=300,
        secure=False
    )
    
    return {"message": "Login successful"}

@router.get("/user")
async def get_user(session_token: Optional[str] = Cookie(None)):
    if not session_token:
        raise HTTPException(status_code=401, detail="Unauthorized")
    try:
        token_data = serializer.loads(session_token, max_age=300)
        return {"message": "Authenticated"}
    except:
        raise HTTPException(status_code=401, detail="Invalid session")
