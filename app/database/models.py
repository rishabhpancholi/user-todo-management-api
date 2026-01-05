import enum
from sqlalchemy.orm import relationship
from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Enum,
    ForeignKey,
    DateTime,
    func,
    text
)

from app.database.connection import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    email = Column(String(255), nullable = False, unique = True, index = True)
    name = Column(String(50), nullable = False)
    password = Column(String(255), nullable = False)
    created_at = Column(
        DateTime(timezone = True), 
        server_default = func.now(), 
        nullable = False
    )
    todos = relationship("Todo", back_populates = "user", cascade = "all, delete-orphan")

class TodoStatus(enum.Enum):
    pending = "pending"
    completed = "completed"

class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete = "CASCADE"), nullable = False)
    title = Column(String(50), nullable = False)
    description = Column(Text, nullable = True)
    status = Column(
        Enum(TodoStatus, name = "todo_status"), 
        nullable = False, 
        server_default = text("'pending'")
    )

    user = relationship("User", back_populates = "todos")