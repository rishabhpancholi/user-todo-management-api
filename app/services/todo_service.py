from typing import Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from fastapi.encoders import jsonable_encoder

from app.database import models
from app.schemas import todo_schema


def create_todo(db: Session, user: models.User, todo: todo_schema.TodoCreate):
    new_todo = models.Todo(**todo.model_dump(), user_id=user.id)
    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)
    return jsonable_encoder(new_todo)


def get_todos(
    db: Session,
    user: models.User,
    status: Optional[str],
    limit: int,
    offset: int
):
    query = db.query(models.Todo).filter(
        models.Todo.user_id == user.id
    )

    if status:
        query = query.filter(models.Todo.status == status)

    todos = (
        query
        .limit(limit)
        .offset(offset)
        .all()
    )

    return jsonable_encoder(todos)


def get_todo_by_id(db: Session, user: models.User, todo_id: int):
    todo = (
        db.query(models.Todo)
        .filter(
            models.Todo.id == todo_id,
            models.Todo.user_id == user.id
        )
        .first()
    )

    if not todo:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not authorized to access the resource"
        )

    return jsonable_encoder(todo)


def update_todo(
    db: Session,
    user: models.User,
    todo_id: int,
    todo: todo_schema.TodoUpdate
):
    todo_to_update = (
        db.query(models.Todo)
        .filter(
            models.Todo.id == todo_id,
            models.Todo.user_id == user.id
        )
        .first()
    )

    if not todo_to_update:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not authorized to access the resource"
        )

    if todo.title:
        todo_to_update.title = todo.title
    if todo.description:
        todo_to_update.description = todo.description
    if todo.status:
        todo_to_update.status = todo.status

    db.commit()
    db.refresh(todo_to_update)

    return jsonable_encoder(todo_to_update)


def delete_todo(db: Session, user: models.User, todo_id: int):
    todo_to_delete = (
        db.query(models.Todo)
        .filter(
            models.Todo.id == todo_id,
            models.Todo.user_id == user.id
        )
        .first()
    )

    if not todo_to_delete:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not authorized to access the resource"
        )

    db.delete(todo_to_delete)
    db.commit()
