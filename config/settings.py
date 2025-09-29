from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from contextlib import contextmanager
from typing import Generator
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy import create_engine

# Async
ASYNC_DATABASE_URL = "sqlite+aiosqlite:///./app.db"

engine = create_async_engine(ASYNC_DATABASE_URL, echo=True, future=True)
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, autocommit=False)

#Sync
DATABASE_URL = "sqlite:///./app.db"

db_engine = create_engine(DATABASE_URL)
db_session_maker = sessionmaker(bind=db_engine, autocommit=False)

Base = declarative_base()

@contextmanager
def acquire_session() -> Generator[Session, None, None]:
    session = db_session_maker()
    session.begin()
    try:
        yield session
        session.commit()
    except Exception as e:
        session.rollback()
        raise e
    finally:
        session.close()



async def get_db() -> AsyncSession:
    async with AsyncSessionLocal() as session:
        yield session