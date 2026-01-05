from fastapi import FastAPI
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager

from app.utils import utils
from app.database.connection import (
    engine,
    Base
)
from app.api.auth_routes import auth_router
from app.api.todo_routes import todo_router
from app.utils.exceptions import register_exception_handlers

@asynccontextmanager
async def lifespan(app: FastAPI):
    utils.wait_for_db()
    Base.metadata.create_all(bind = engine)

    yield

app = FastAPI(title = "User and Todo Management API", version = "1.0.0", lifespan = lifespan)

@app.get("/")
def hello()-> JSONResponse:
    return JSONResponse(    
        content = {"message": "Welcome to my API!"}
    )

@app.get("/health")
def health()-> JSONResponse:
    return JSONResponse(
        content = {"message": "Healthy"}
    )

app.include_router(auth_router)
app.include_router(todo_router)

register_exception_handlers(app)