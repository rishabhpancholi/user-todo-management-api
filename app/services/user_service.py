from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from fastapi.security.oauth2 import OAuth2PasswordRequestForm

from app.utils import utils
from app.database import models
from app.schemas import user_schema
from app.core.security import create_access_token


def signup(db: Session, user: user_schema.UserCreate):
    existing_user = db.query(models.User).filter(
        models.User.email == user.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User already exists"
        )

    hashed_password = utils.hash(user.password)
    user.password = hashed_password

    new_user = models.User(**user.model_dump())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


def login(db: Session, user_credentials: OAuth2PasswordRequestForm):
    user = db.query(models.User).filter(
        models.User.email == user_credentials.username
    ).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid Credentials"
        )

    if not utils.verify(user_credentials.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid Credentials"
        )

    access_token = create_access_token(
        data={
            "user_id": user.id,
            "email": user.email,
            "name": user.name,
            "password": user.password
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }
