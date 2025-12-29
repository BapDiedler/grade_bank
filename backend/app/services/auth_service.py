from sqlalchemy.orm import Session
from app.models.user import User
from app.core.security import verify_password, hash_password, create_token
from fastapi import HTTPException

def authenticate_user(db: Session, email: str, password: str):
    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    if not verify_password(password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_token({
        "user_id": user.id,
        "cabinet_id": user.cabinet_id,
        "role": user.role
    })

    return token


def create_user(
    db: Session,
    cabinet_id: int,
    email: str,
    password: str,
    role: str
):
    user = User(
        cabinet_id=cabinet_id,
        email=email,
        password_hash=hash_password(password),
        role=role
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
