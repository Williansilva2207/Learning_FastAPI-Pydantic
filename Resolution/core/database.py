from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from settings import Settings

settings = Settings()
engine = create_engine(settings.DATABASE_URL, echo = True, connect_args={"check_same_thread": False, "timeout": 30})
SessionLocal = sessionmaker(bind = engine, autoflush= False, autocommit = False)
Base = declarative_base()

def manager_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

