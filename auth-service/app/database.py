from collections.abc import Generator

from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy import create_engine

from app.config import settings


engine = create_engine(url=settings.database_url)
SessionLocal = sessionmaker[Session](bind=engine)


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()