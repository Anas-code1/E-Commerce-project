from fastapi import APIRouter, HTTPException, status
from app.schemas.user import UserCreate, UserResponse, UserLogin
from app.core.security import hash_password, verify_password
from app.core.jwt import create_access_token
from app.crud.user import create_user, get_user_by_email
from app.core.dependencies import get_current_user
from fastapi import Depends
from sqlalchemy.orm import Session
from app.core.db import get_db

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)
@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(user: UserCreate, db: Session = Depends(get_db)):
    return create_user(db, user)


@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    db_user = get_user_by_email(db, user.email)

    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    if not verify_password(user.password, db_user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    access_token = create_access_token(
        data={"sub": db_user.email}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

@router.get("/me")
def read_current_user(current_user=Depends(get_current_user)):
    return {
        "message": "You are authenticated",
        "user": current_user
    }