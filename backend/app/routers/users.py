from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app.models import User, Role, Wallet
from app import schemas
from app.security import (
    hash_password,
    verify_password,
    create_access_token
)
from app.dependencies import get_current_user


router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.post("/register", response_model=schemas.UserResponse, status_code=201)
def register_user(
    user_data: schemas.UserCreate,
    db: Session = Depends(get_db)
):
    existing_user = db.query(User).filter(
        User.Email == user_data.Email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Email is already registered"
        )

    customer_role = db.query(Role).filter(
        Role.RoleName == "Customer"
    ).first()

    if not customer_role:
        raise HTTPException(
            status_code=500,
            detail="Customer role is not configured"
        )

    hashed_password = hash_password(user_data.Password)

    new_user = User(
        RoleID=customer_role.RoleID,
        FullName=user_data.FullName,
        Email=user_data.Email,
        Phone=user_data.Phone,
        PasswordHash=hashed_password
    )

    try:
        db.add(new_user)
        db.flush()

        new_wallet = Wallet(
            UserID=new_user.UserID,
            Balance=0,
            IsActive=True
        )

        db.add(new_wallet)

        db.commit()
        db.refresh(new_user)

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Could not register user. Email may already exist."
        )

    except Exception:
        db.rollback()
        raise

    return new_user


@router.post("/login", response_model=schemas.TokenResponse)
def login_user(
    login_data: schemas.UserLogin,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(
        User.Email == login_data.Email
    ).first()

    if not user or not verify_password(
        login_data.Password,
        user.PasswordHash
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    if not user.IsActive:
        raise HTTPException(
            status_code=403,
            detail="Account is inactive"
        )

    access_token = create_access_token(
        data={"sub": str(user.UserID)}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


@router.get("/me", response_model=schemas.UserResponse)
def read_current_user(
    current_user: User = Depends(get_current_user)
):
    return current_user
