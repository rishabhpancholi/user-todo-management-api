import time
import bcrypt
import hashlib
from sqlalchemy.exc import OperationalError

from app.database.connection import engine

def wait_for_db(max_retries: int = 10, sleep_time: int = 5) -> None:
    for attempt in range(1, max_retries + 1):
        try:
            with engine.connect():
                print("Database is ready")
                return
        except OperationalError:
            print(f"Waiting for database... ({attempt}/{max_retries})")
            time.sleep(sleep_time)
    raise RuntimeError("Database not available after retries")

def hash(password: str)-> str:
    sha = hashlib.sha256(password.encode("utf-8")).digest()
    hashed = bcrypt.hashpw(sha, bcrypt.gensalt())
    return hashed.decode("utf-8")

def verify(plain_password: str, hashed_password: str)-> bool:
    sha = hashlib.sha256(plain_password.encode("utf-8")).digest()
    return bcrypt.checkpw(sha, hashed_password.encode("utf-8"))