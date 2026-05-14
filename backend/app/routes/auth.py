from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.database import get_session
from app.models import User, UserRole
from pydantic import BaseModel

router = APIRouter()

class RegisterRequest(BaseModel):
    email: str
    password: str
    full_name: str
    phone: str
    role: UserRole

@router.post("/register")
def register(data: RegisterRequest, session: Session = Depends(get_session)):
    existing = session.exec(select(User).where(User.email == data.email)).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    # TODO: hash password with passlib before storing
    user = User(
        email=data.email,
        hashed_password=data.password,  # replace with hash
        full_name=data.full_name,
        phone=data.phone,
        role=data.role
    )
    session.add(user)
    session.commit()
    session.refresh(user)
    return {"message": "User created", "id": user.id}

@router.post("/login")
def login():
    # TODO: implement JWT login
    return {"message": "Login endpoint — coming soon"}
