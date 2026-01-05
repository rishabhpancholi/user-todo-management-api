from typing import (
    Annotated,
    Optional
)
from pydantic import (
    BaseModel,
    Field,
    EmailStr
)

class UserCreate(BaseModel):
    name: Annotated[str, Field(max_length=50)]
    password: Annotated[str, Field(max_length=255)]
    email: Annotated[EmailStr, Field(max_length=255)]

class UserCreated(BaseModel):
    id: int
    name: Annotated[str, Field(max_length=50)]
    email: Annotated[EmailStr, Field(max_length=255)]

    class Config:
        from_attributes = True

class UserLogin(BaseModel):
    name: Annotated[str, Field(max_length=50)]
    email: Annotated[EmailStr, Field(max_length=255)]
    password: Annotated[str, Field(max_length=255)]

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id: Optional[int] = None
    email: Annotated[EmailStr, Field(max_length=255)] = None
    name: Annotated[str, Field(max_length=50)] = None
    password: Annotated[str, Field(max_length=255)] = None