from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from jose import jwt, JWTError
from app.core.config import settings

# Pour auth JWT
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

# Database dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Current user
def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.JWT_ALGO]
        )
        return payload
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")
