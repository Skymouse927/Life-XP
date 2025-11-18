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
        return getattr(self, f"task_{task_id}", {})

    def update_task_state(self, task_id: int, new_state: dict):
        """Updates the JSON for a specific task."""
        setattr(self, f"task_{task_id}", new_state)
    
    def complete_task(self, task_id: int, xp_value: int, category: int):
        """
        Complete a task and award XP.
        Updates total XP, category XP, and task state.
        Returns the updated user.
        """
        from datetime import datetime
        
        # Update total XP
        self.total_xp += xp_value
        
        # Update category XP
        category_field = f"total_xp_cat_{category}"
        current_cat_xp = getattr(self, category_field, 0)
        setattr(self, category_field, current_cat_xp + xp_value)
        
        # Get current task state or create new one
        task_state = self.get_task_state(task_id)
        
        # Update task state with timestamp only (for future feature implementation)
        new_state = {
            "id": task_id,
            "last_completed": datetime.utcnow().isoformat(),
            "total_completions": task_state.get('total_completions', 0) + 1
        }
        
        self.update_task_state(task_id, new_state)
        return self
    
    # === Level & Rank Calculation ===
    
    @property
    def level(self):
        """Calculate user level based on total XP"""
        from task_config import get_level_from_xp
        return get_level_from_xp(self.total_xp)
    
    @property
    def rank_tier(self):
        """Get current rank tier (1-30, matches level)"""
        from task_config import get_rank_tier
        return get_rank_tier(self.total_xp)
    
    @property
    def xp_to_next_level(self):
        """XP needed to reach next level"""
        from task_config import get_xp_for_current_level
        _, xp_needed = get_xp_for_current_level(self.total_xp)
        return xp_needed
    
    @property
    def xp_in_current_level(self):
        """XP progress in current level"""
        from task_config import get_xp_for_current_level
        xp_in_current, _ = get_xp_for_current_level(self.total_xp)
        return xp_in_current
    
    def get_rank_progress(self):
        """Get detailed rank progression info"""
        from task_config import get_xp_to_next_rank
        current_rank, next_rank, xp_needed = get_xp_to_next_rank(self.total_xp)
        return {
            "current_rank": current_rank,
            "next_rank": next_rank,
            "xp_to_next_rank": xp_needed,
            "total_xp": self.total_xp
        }
    
    def __repr__(self):
        return f'<User {self.username}>'
