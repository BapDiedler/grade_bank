from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.services.auth_service import authenticate_user

router = APIRouter()

@router.post("/login")
def login(payload: dict, db: Session = Depends(get_db)):
    """
    payload = {
        "email": "...",
        "password": "..."
    }
    """
    token = authenticate_user(
        db,
        payload["email"],
        payload["password"]
    )
    return {"access_token": token, "token_type": "bearer"}
