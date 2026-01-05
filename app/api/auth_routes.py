from fastapi import (
    APIRouter,
    Depends,
    status
)
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.schemas import user_schema
from app.services import user_service

auth_router = APIRouter(tags=["Authentication"])


@auth_router.post(
    "/auth/signup",
    status_code=status.HTTP_201_CREATED,
    response_model=user_schema.UserCreated
)
def signup(
    user: user_schema.UserCreate,
    db: Session = Depends(get_db)
):
    return user_service.signup(db, user)


@auth_router.post(
    "/auth/login",
    response_model=user_schema.Token
)
def login(
    user_credentials: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    return user_service.login(db, user_credentials)
