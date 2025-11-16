# src/backend/database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session
from config import Settings
from models.base import Base

def build_db_url():
    db = Settings()
    return f"mysql+pymysql://{db.DB_USER}:{db.DB_PASSWORD}@{db.DB_HOST}/{db.DB_NAME}"

engine = create_engine(
    build_db_url(),
    echo=False,
    future=True
)

SessionLocal = scoped_session(
    sessionmaker(bind=engine, autocommit=False, autoflush=False)
)

def initialize_database():
    """Create tables and columns if they don't exist."""
    Base.metadata.create_all(engine)
    print("Database tables created or already exist!")
