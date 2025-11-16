from sqlalchemy import Column, Integer, String, DateTime, JSON
from sqlalchemy.sql import func
from werkzeug.security import generate_password_hash, check_password_hash
from models.base import Base

# Total number of tasks
NUM_TASKS = 31

class User(Base):
    __tablename__ = "users"

    # === USER ACCOUNT INFO ===
    user_id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(255), unique=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    created_at = Column(DateTime, server_default=func.now())

    # === GLOBAL XP TRACKING ===
    total_xp = Column(Integer, default=0)

    total_xp_cat_1 = Column(Integer, default=0)
    total_xp_cat_2 = Column(Integer, default=0)
    total_xp_cat_3 = Column(Integer, default=0)
    total_xp_cat_4 = Column(Integer, default=0)
    total_xp_cat_5 = Column(Integer, default=0)
    total_xp_cat_6 = Column(Integer, default=0)

    # === PER-TASK JSON COLUMNS (task_1 ... task_31) ===
    task_1 = Column(JSON, default={})
    task_2 = Column(JSON, default={})
    task_3 = Column(JSON, default={})
    task_4 = Column(JSON, default={})
    task_5 = Column(JSON, default={})
    task_6 = Column(JSON, default={})
    task_7 = Column(JSON, default={})
    task_8 = Column(JSON, default={})
    task_9 = Column(JSON, default={})
    task_10 = Column(JSON, default={})
    task_11 = Column(JSON, default={})
    task_12 = Column(JSON, default={})
    task_13 = Column(JSON, default={})
    task_14 = Column(JSON, default={})
    task_15 = Column(JSON, default={})
    task_16 = Column(JSON, default={})
    task_17 = Column(JSON, default={})
    task_18 = Column(JSON, default={})
    task_19 = Column(JSON, default={})
    task_20 = Column(JSON, default={})
    task_21 = Column(JSON, default={})
    task_22 = Column(JSON, default={})
    task_23 = Column(JSON, default={})
    task_24 = Column(JSON, default={})
    task_25 = Column(JSON, default={})
    task_26 = Column(JSON, default={})
    task_27 = Column(JSON, default={})
    task_28 = Column(JSON, default={})
    task_29 = Column(JSON, default={})
    task_30 = Column(JSON, default={})
    task_31 = Column(JSON, default={})

    # === Authentication Helper Methods ===
    
    def set_password(self, password):
        """Hash and set the password"""
        self.hashed_password = generate_password_hash(password)
    
    def check_password(self, password):
        """Verify password against hash"""
        return check_password_hash(self.hashed_password, password)

    # === Task Helper Methods ===

    def get_task_state(self, task_id: int):
        """Returns the JSON for a specific task number."""
        return getattr(self, f"task_{task_id}")

    def update_task_state(self, task_id: int, new_state: dict):
        """Updates the JSON for a specific task."""
        setattr(self, f"task_{task_id}", new_state)
    
    def __repr__(self):
        return f'<User {self.username}>'
