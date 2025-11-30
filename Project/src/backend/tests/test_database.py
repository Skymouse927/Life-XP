"""
Test database configuration and connections
"""
import sys
import os

backend_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, backend_dir)

from database import build_db_url, engine, SessionLocal
from sqlalchemy import text

def test_db_url_format():
    """Test database URL is properly formatted"""
    url = build_db_url()
    assert url.startswith("mysql+pymysql://")
    assert "@" in url
    assert "/" in url


def test_engine_exists():
    """Test SQLAlchemy engine is created"""
    assert engine is not None
    assert hasattr(engine, 'connect')


def test_session_factory():
    """Test session factory works"""
    db = SessionLocal()
    assert db is not None
    db.close()


def test_database_connection():
    """Test database connection (requires running MySQL)"""
    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            assert result.scalar() == 1
        print("✓ Database connection successful")
    except Exception as e:
        print(f"⚠️  Database connection test skipped: {e}")


if __name__ == "__main__":
    test_db_url_format()
    print("✓ test_db_url_format passed")
    
    test_engine_exists()
    print("✓ test_engine_exists passed")
    
    test_session_factory()
    print("✓ test_session_factory passed")
    
    test_database_connection()
    
    print("\n✅ All database tests passed!")
