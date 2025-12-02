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
        """
        Calculate the maximum streak across all tasks (only active streaks).
        
        This property is used to display the user's longest current streak on their profile.
        It iterates through all 31 tasks and finds the highest streak that is still active.
        
        A streak is considered "active" if the task was completed either:
        - Today (same calendar day)
        - Yesterday (1 day ago)
        
        If a task hasn't been completed in 2+ days, its streak is considered broken
        and won't be counted toward the max streak.
        
        Returns:
            int: The highest active streak count across all tasks, or 0 if no active streaks
        """
        from datetime import datetime, timezone
        
        max_streak = 0
        now = datetime.now(timezone.utc)
        current_date = now.date()
        
        # Check all 31 tasks to find the maximum active streak
        for task_id in range(1, 32):
            task_state = self.get_task_state(task_id)
            if task_state:
                stored_streak = task_state.get('streak', 0)
                last_completed_str = task_state.get('last_completed')
                
                # Only count the streak if it's still active (has a value and completion date)
                if stored_streak > 0 and last_completed_str:
                    try:
                        # Parse the ISO format timestamp
                        last_completed = datetime.fromisoformat(last_completed_str.replace('Z', '+00:00'))
                        if last_completed.tzinfo is None:
                            last_completed = last_completed.replace(tzinfo=timezone.utc)
                        
                        # Calculate how many days have passed since last completion
                        last_date = last_completed.date()
                        days_diff = (current_date - last_date).days
                        
                        # Streak is only active if completed today (0 days) or yesterday (1 day)
                        # If 2+ days have passed, the streak is broken and not counted
                        if days_diff <= 1:
                            max_streak = max(max_streak, stored_streak)
                    except:
                        # If there's any error parsing the date, skip this task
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
        Complete a task and award XP with streak bonuses.
        
        This is the core method for task completion. It handles:
        1. Updating the user's total XP and category-specific XP
        2. Managing task streaks (increment, maintain, or reset)
        3. Calculating and applying streak bonus XP
        4. Recording task completion metadata
        
        === STREAK LOGIC ===
        Streaks encourage daily task completion:
        - First completion: streak = 1
        - Consecutive day completion (next calendar day): streak increments by 1
        - Same day completion: streak stays the same (prevents spam)
        - Skip a full day (2+ days since last completion): streak resets to 1
        
        === STREAK BONUSES ===
        Bonus XP is awarded based on streak length:
        - Formula: bonus_xp = max(0, streak - 1)
        - Examples:
          * 1-day streak: +0 bonus (base XP only)
          * 2-day streak: +1 bonus XP
          * 5-day streak: +4 bonus XP
          * 10-day streak: +9 bonus XP
        
        Args:
            task_id (int): The task ID (1-31)
            xp_value (int): Base XP value for the task
            category (int): Category ID (1-6) for category-specific XP tracking
        
        Returns:
            User: The updated user object (self)
        """
        from datetime import datetime, timezone
        
        # === INITIALIZE XP VALUES ===
        # Ensure total_xp is not None (can happen in tests)
        if self.total_xp is None:
            self.total_xp = 0
        
        # Get or initialize category XP
        category_field = f"total_xp_cat_{category}"
        current_cat_xp = getattr(self, category_field, 0)
        if current_cat_xp is None:
            current_cat_xp = 0
        
        # === GET CURRENT TASK STATE ===
        # Retrieve existing task data or create new empty state
        task_state = self.get_task_state(task_id)
        if task_state is None:
            task_state = {}
        
        # === CALCULATE STREAK ===
        now = datetime.now(timezone.utc)
        current_streak = task_state.get('streak', 0)
        last_completed_str = task_state.get('last_completed')
        
        if not last_completed_str:
            # First time completing this task - start streak at 1
            new_streak = 1
        else:
            # Parse last completion timestamp
            last_completed = datetime.fromisoformat(last_completed_str.replace('Z', '+00:00'))
            if last_completed.tzinfo is None:
                last_completed = last_completed.replace(tzinfo=timezone.utc)
            
            # Compare calendar dates (not timestamps) to determine streak status
            last_date = last_completed.date()
            current_date = now.date()
            days_diff = (current_date - last_date).days
            
            if days_diff == 0:
                # Same day completion - keep streak the same (prevents farming)
                # Ensure minimum of 1 in case streak was somehow 0
                new_streak = max(current_streak, 1)
            elif days_diff == 1:
                # Next day completion - increment streak!
                # This is the ideal case for building streaks
                new_streak = max(current_streak, 1) + 1
            else:
                # Missed a day (2+ days passed) - streak is broken, reset to 1
                new_streak = 1
        
        # === CALCULATE XP WITH STREAK BONUS ===
        # Bonus XP: +1 XP for each day of streak after the first
        # Examples: Streak 1 = +0, Streak 2 = +1, Streak 3 = +2, etc.
        streak_bonus = max(0, new_streak - 1)
        total_xp_awarded = xp_value + streak_bonus
        
        # === UPDATE USER XP ===
        # Add task XP + streak bonus to both total and category XP
        self.total_xp += total_xp_awarded
        setattr(self, category_field, current_cat_xp + total_xp_awarded)
        
        # === UPDATE TASK STATE ===
        # Record completion metadata for future streak calculations
        new_state = {
            "id": task_id,
            "last_completed": now.isoformat(),  # ISO format timestamp
            "total_completions": task_state.get('total_completions', 0) + 1,
            "streak": new_streak,  # Updated streak value
            "completed": True
        }
        
        self.update_task_state(task_id, new_state)
        return self
    
    # === LEVEL & RANK CALCULATION ===
    # These properties calculate the user's current level and rank based on total XP.
    # The progression system has 30 levels/ranks, with XP requirements increasing per level.
    
    @property
    def level(self):
        """
        Calculate user level based on total XP.
        
        Levels range from 1 to 30. The XP requirements for each level are defined
        in task_config.py. Higher levels require more XP to achieve.
        
        Returns:
            int: Current level (1-30)
        """
        from task_config import get_level_from_xp
        return get_level_from_xp(self.total_xp)
    
    @property
    def rank_tier(self):
        """
        Get current rank tier (1-30, matches level).
        
        Rank tier is displayed on the user's profile and leaderboard.
        It's essentially the same as level but may have different visual representation.
        
        Returns:
            int: Current rank tier (1-30)
        """
        from task_config import get_rank_tier
        return get_rank_tier(self.total_xp)
    
    @property
    def xp_to_next_level(self):
        """
        Calculate how much XP is needed to reach the next level.
        
        This is used to display progress bars and motivate users to complete more tasks.
        
        Returns:
            int: XP required to reach the next level
        """
        from task_config import get_xp_for_current_level
        _, xp_needed = get_xp_for_current_level(self.total_xp)
        return xp_needed
    
    @property
    def xp_in_current_level(self):
        """
        Calculate how much XP the user has earned in their current level.
        
        This is used for progress bars showing advancement toward the next level.
        For example, if a user has 150 total XP and level 5 starts at 100 XP,
        this would return 50.
        
        Returns:
            int: XP earned in the current level
        """
        from task_config import get_xp_for_current_level
        xp_in_current, _ = get_xp_for_current_level(self.total_xp)
        return xp_in_current
    
    def get_rank_progress(self):
        """Get detailed rank progression info (simplified)"""
        return {
            "current_rank": self.rank_tier,
            "next_rank": min(self.rank_tier + 1, 30),
            "xp_to_next_rank": self.xp_to_next_level,
            "total_xp": self.total_xp
        }
    
    def __repr__(self):
        return f'<User {self.username}>'
