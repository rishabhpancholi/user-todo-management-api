from pydantic import (
    BaseModel,
    Field
)
from typing import (
    Annotated,
    Optional,
    Literal
)   

class TodoCreate(BaseModel):
    title: Annotated[str, Field(max_length=50)]
    description: str

class TodoCreated(BaseModel):
    id: int
    title: Annotated[str, Field(max_length=50)]
    description: Optional[str] = Field(default = None)
    status: Literal["pending", "completed"]

    class Config:
        from_attributes = True

class TodoOut(BaseModel):
    id: int
    title: Annotated[str, Field(max_length=50)]
    description: Optional[str] = Field(default = None)
    status: Literal["pending", "completed"]

    class Config:
        from_attributes = True

class TodoUpdate(BaseModel):
    title: Optional[str] = Field(max_length = 50, default = None)
    description: Optional[str] = Field(default = None)
    status: Optional[Literal["pending", "completed"]] = None

