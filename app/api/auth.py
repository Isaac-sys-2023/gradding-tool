from app.core.config import settings
from fastapi.responses import RedirectResponse
import urllib.parse
from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends
from app.core.database import get_db
import httpx
from app.models.user import User
from app.auth.jwt import create_access_token
from fastapi import APIRouter
from sqlalchemy import select

router = APIRouter()

@router.get("/google")
async def login_google():
    params = {
        "client_id": settings.GOOGLE_CLIENT_ID,
        "redirect_uri": settings.GOOGLE_REDIRECT_URI,
        "response_type": "code",
        "scope": "openid email profile",
        "access_type": "offline",
    }
    
    url = f"https://accounts.google.com/o/oauth2/v2/auth?{urllib.parse.urlencode(params)}"
    return RedirectResponse(url)
    
@router.get("/google/callback")
async def auth_google_callback(
    code: str, 
    db: Annotated[AsyncSession, Depends(get_db)]
):
    token_url = "https://oauth2.googleapis.com/token"
    data = {
        "code": code,
        "client_id": settings.GOOGLE_CLIENT_ID,
        "client_secret": settings.GOOGLE_CLIENT_SECRET,
        "redirect_uri": settings.GOOGLE_REDIRECT_URI,
        "grant_type": "authorization_code",
    }
    
    async with httpx.AsyncClient() as client:
        token_response = await client.post(token_url, data=data)
        token_data = token_response.json()
        access_token = token_data.get("access_token")
        
        user_info_url = "https://www.googleapis.com/oauth2/v3/userinfo"
        user_info_response = await client.get(
            user_info_url, 
            headers={"Authorization": f"Bearer {access_token}"}
        )
        user_info = user_info_response.json()
    
    google_id = user_info.get("sub")
    email = user_info.get("email")
    name = user_info.get("name")
    
    #TODO: reemplazar por repository
    result = await db.execute(select(User).where(User.google_id == google_id))
    user_exists = result.scalar_one_or_none()
    
    if not user_exists:
        new_user = User(
            google_id=google_id,
            email=email,
            name=name
        )
        db.add(new_user)
        await db.commit()
        await db.refresh(new_user)
        user = new_user
    else:
        user = user_exists
    
    access_token = create_access_token(data={"sub": str(user.id)})
    
    return {"access_token": access_token, "token_type": "bearer"}