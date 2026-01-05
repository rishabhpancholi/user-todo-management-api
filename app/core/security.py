from typing import Dict
from jose import JWTError, jwt
from datetime import datetime, timedelta, timezone


from app.schemas import user_schema
from app.core.config import api_config

SECRET_KEY = api_config.jwt_secret_key
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def create_access_token(data : Dict):
    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(minutes = ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})

    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm = ALGORITHM)

    return encoded_jwt

def verify_access_token(token: str, credentials_exception):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms = [ALGORITHM])

        id: str = payload.get("user_id")
        email: str = payload.get("email")
        name: str = payload.get("name")
        password: str = payload.get("password")

        if id is None:
            raise credentials_exception
        token_data = user_schema.TokenData(
            id = id,
            email = email,
            username = name,
            password = password
        )

        return token_data
    except JWTError:
        raise credentials_exception
    

