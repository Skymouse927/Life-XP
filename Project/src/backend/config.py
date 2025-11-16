import os

class Settings:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev")
    FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5173")
    # DB variables are defined for future use but not used yet
    DB_HOST = os.getenv("DB_HOST")
    DB_PORT = int(os.getenv("DB_PORT", "3306"))
    DB_USER = os.getenv("DB_USER")
    DB_PASSWORD = os.getenv("DB_PASSWORD")
    DB_NAME = os.getenv("DB_NAME")
    # Server settings
    PORT: int = int(os.getenv("PORT", 5050))
    DEBUG: bool = os.getenv("FLASK_DEBUG", "1") == "1"
    # CORS
    FRONTEND_URL: str = os.getenv("FRONTEND_URL", "http://localhost:5173")
    # Session
    SECRET_KEY: str = os.getenv("SECRET_KEY", "dev-secret-key-change-in-production")