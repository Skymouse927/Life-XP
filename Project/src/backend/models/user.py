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
        task_state = getattr(self, f"task_{task_id}", {})
        # Ensure we return an empty dict instead of None
        if task_state is None:
            task_state = {}
        return task_state

    @property
    def max_streak(self):
        """Calculate the maximum streak across all tasks (only active streaks)"""
        from datetime import datetime, timezone
        
        max_streak = 0
        now = datetime.now(timezone.utc)
        current_date = now.date()
        
        for task_id in range(1, 32):
            task_state = self.get_task_state(task_id)
            if task_state:
                stored_streak = task_state.get('streak', 0)
                last_completed_str = task_state.get('last_completed')
                
                # Only count the streak if it's still active
                if stored_streak > 0 and last_completed_str:
                    try:
                        last_completed = datetime.fromisoformat(last_completed_str.replace('Z', '+00:00'))
                        if last_completed.tzinfo is None:
                            last_completed = last_completed.replace(tzinfo=timezone.utc)
                        
                        last_date = last_completed.date()
                        days_diff = (current_date - last_date).days
                        
                        # Streak is only active if completed today or yesterday
                        if days_diff <= 1:
                            max_streak = max(max_streak, stored_streak)
                    except:
                        pass
        
        return max_streak

    def update_task_state(self, task_id: int, new_state: dict):
        """Updates the JSON for a specific task."""
        from sqlalchemy.orm.attributes import flag_modified
        setattr(self, f"task_{task_id}", new_state)
        # Mark the field as modified so SQLAlchemy knows to update it
        flag_modified(self, f"task_{task_id}")
    
    def complete_task(self, task_id: int, xp_value: int, category: int):
        """
        Complete a task and award XP.
        Updates total XP, category XP, and task state with streak tracking.
        
        Streak logic:
        - First completion: streak = 1
        - Consecutive day completion (after midnight): streak increments
        - Skip a full day (>48 hours since last completion): streak resets to 1
        - Same day completion: streak stays the same
        
        Streak bonuses (awarded once per milestone):
        - 2 days: +50 XP
        - 5 days: +100 XP
        - 10 days: +500 XP
        
        Returns the updated user.
        """
        from datetime import datetime, timezone
        
        # Update total XP (handle None for tests)
        if self.total_xp is None:
            self.total_xp = 0
        
        # Track bonus XP awarded
        bonus_xp = 0
        
        # Update category XP
        category_field = f"total_xp_cat_{category}"
        current_cat_xp = getattr(self, category_field, 0)
        if current_cat_xp is None:
            current_cat_xp = 0
        
        # Get current task state or create new one
        task_state = self.get_task_state(task_id)
        if task_state is None:
            task_state = {}
        
        # Calculate streak
        now = datetime.now(timezone.utc)
        current_streak = task_state.get('streak', 0)
        last_completed_str = task_state.get('last_completed')
        
        if not last_completed_str:
            # First time completing this task
            new_streak = 1
        else:
            # Parse last completion time
            last_completed = datetime.fromisoformat(last_completed_str.replace('Z', '+00:00'))
            if last_completed.tzinfo is None:
                last_completed = last_completed.replace(tzinfo=timezone.utc)
            
            # Calculate time difference
            time_diff = now - last_completed
            hours_diff = time_diff.total_seconds() / 3600
            
            # Get the dates (midnight to midnight)
            last_date = last_completed.date()
            current_date = now.date()
            days_diff = (current_date - last_date).days
            
            if days_diff == 0:
                # Same day - keep streak the same, but ensure minimum of 1
                new_streak = max(current_streak, 1)
            elif days_diff == 1:
                # Next day - increment streak (or start at 2 if it was 0)
                new_streak = max(current_streak, 1) + 1
            else:
                # Missed a day (2+ days) - reset streak to 1
                new_streak = 1
        
        # Check for streak bonuses (only award once per milestone)
        bonus_2_claimed = task_state.get('bonus_2_claimed', False)
        bonus_5_claimed = task_state.get('bonus_5_claimed', False)
        bonus_10_claimed = task_state.get('bonus_10_claimed', False)
        
        # Award bonuses if milestones are reached and not yet claimed
        if new_streak >= 2 and not bonus_2_claimed:
            bonus_xp += 50
            bonus_2_claimed = True
        
        if new_streak >= 5 and not bonus_5_claimed:
            bonus_xp += 100
            bonus_5_claimed = True
        
        if new_streak >= 10 and not bonus_10_claimed:
            bonus_xp += 500
            bonus_10_claimed = True
        
        # Reset bonus flags if streak was broken (new_streak == 1 and had a previous streak)
        if new_streak == 1 and current_streak > 1:
            bonus_2_claimed = False
            bonus_5_claimed = False
            bonus_10_claimed = False
        
        # Add task XP and bonus XP to total
        self.total_xp += xp_value + bonus_xp
        
        # Add task XP and bonus XP to category
        setattr(self, category_field, current_cat_xp + xp_value + bonus_xp)
        
        # Update task state with streak and completion info
        new_state = {
            "id": task_id,
            "last_completed": now.isoformat(),
            "total_completions": task_state.get('total_completions', 0) + 1,
            "streak": new_streak,
            "completed": True,
            "bonus_2_claimed": bonus_2_claimed,
            "bonus_5_claimed": bonus_5_claimed,
            "bonus_10_claimed": bonus_10_claimed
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
