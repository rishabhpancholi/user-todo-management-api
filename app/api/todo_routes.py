from typing import List, Optional, Literal
from fastapi import (
    APIRouter,
    Query,
    Path,
    Depends,
    status
)
from sqlalchemy.orm import Session

from app.database import models
from app.api.deps import get_current_user, get_db
from app.schemas import todo_schema
from app.services import todo_service

todo_router = APIRouter(tags=["Todo"])


@todo_router.post("/todo", status_code=status.HTTP_201_CREATED, response_model=todo_schema.TodoCreated)
def create_todo(
    todo: todo_schema.TodoCreate,
    db: Session = Depends(get_db),
    user: models.User = Depends(get_current_user)
):
    return todo_service.create_todo(db, user, todo)


@todo_router.get("/todos", response_model=List[todo_schema.TodoOut])
def get_todos(
    status: Optional[Literal["pending", "completed"]] = Query(default=None),
    limit: int = Query(10, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
    user: models.User = Depends(get_current_user)
):
    return todo_service.get_todos(db, user, status, limit, offset)


@todo_router.get("/todo/{todo_id}", response_model=todo_schema.TodoOut)
def get_todo(
    todo_id: int = Path(..., gt=0),
    db: Session = Depends(get_db),
    user: models.User = Depends(get_current_user)
):
    return todo_service.get_todo_by_id(db, user, todo_id)


@todo_router.put("/todo/{todo_id}", response_model=todo_schema.TodoOut)
def update_todo(
    todo: todo_schema.TodoUpdate,
    todo_id: int = Path(..., gt=0),
    db: Session = Depends(get_db),
    user: models.User = Depends(get_current_user)
):
    return todo_service.update_todo(db, user, todo_id, todo)


@todo_router.delete("/todo/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(
    todo_id: int = Path(..., gt=0),
    db: Session = Depends(get_db),
    user: models.User = Depends(get_current_user)
):
    todo_service.delete_todo(db, user, todo_id)
