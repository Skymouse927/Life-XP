from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import datetime


# === Task State Schema ===
class TaskState(BaseModel):
    """Represents the JSON structure for each task column"""
    id: int
    created_at: Optional[datetime] = None
    completed: bool = False
    description: str
    xp_value: int
    streak: int = 0
    cooldown: int  # in seconds

    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "created_at": "2024-01-15T10:30:00",
                "completed": True,
                "description": "Call family",
                "xp_value": 5,
                "streak": 3,
                "cooldown": 86400
            }
        }


# === User Registration Schema ===
class UserCreate(BaseModel):
    """Schema for user registration"""
    username: str = Field(..., min_length=3, max_length=255)
    password: str = Field(..., min_length=6)

    @field_validator('username')
    @classmethod
    def username_alphanumeric(cls, v):
        if not v.replace('_', '').isalnum():
            raise ValueError('Username must be alphanumeric (underscores allowed)')
        return v


# === User Login Schema ===
class UserLogin(BaseModel):
    """Schema for user login"""
    username: str
    password: str


# === User Response Schema ===
class UserResponse(BaseModel):
    """Schema for returning user data (without password)"""
    user_id: int
    username: str
    created_at: datetime
    total_xp: int
    level: int
    rank_tier: int  # Changed from str to int (1-30)
    xp_in_current_level: int
    xp_to_next_level: int
    total_xp_cat_1: int
    total_xp_cat_2: int
    total_xp_cat_3: int
    total_xp_cat_4: int
    total_xp_cat_5: int
    total_xp_cat_6: int

    class Config:
        from_attributes = True


# === User Response Schema (with tasks) ===
class UserResponseWithTasks(BaseModel):
    """Schema for returning user data with all task states"""
    user_id: int
    username: str
    created_at: datetime
    total_xp: int
    total_xp_cat_1: int
    total_xp_cat_2: int
    total_xp_cat_3: int
    total_xp_cat_4: int
    total_xp_cat_5: int
    total_xp_cat_6: int
    tasks: dict  # Dictionary of task_id -> TaskState

    class Config:
        from_attributes = True


# === Leaderboard Entry Schema ===
class LeaderboardEntry(BaseModel):
    """Schema for a single leaderboard entry"""
    position: int
    user_id: int
    username: str
    total_xp: int
    level: int
    rank_tier: int
    max_streak: int = 0
    is_current_user: bool = False

    class Config:
        from_attributes = True


# === Leaderboard Response Schema ===
class LeaderboardResponse(BaseModel):
    """Schema for full leaderboard response"""
    top_users: list[LeaderboardEntry]
    current_user_entry: Optional[LeaderboardEntry] = None
    total_users: int

    class Config:
        json_schema_extra = {
            "example": {
                "top_users": [
                    {
                        "position": 1,
                        "user_id": 42,
                        "username": "TopPlayer",
                        "total_xp": 5000,
                        "level": 25,
                        "rank_tier": 25,
                        "is_current_user": False
                    }
                ],
                "current_user_entry": {
                    "position": 15,
                    "user_id": 123,
                    "username": "CurrentUser",
                    "total_xp": 1200,
                    "level": 12,
                    "rank_tier": 12,
                    "is_current_user": True
                },
                "total_users": 50
            }
        }


# === Task Completion Request ===
class TaskCompleteRequest(BaseModel):
    """Schema for task completion request"""
    task_id: int = Field(..., ge=1, le=31)
    
    @field_validator('task_id')
    @classmethod
    def validate_task_id(cls, v):
        if not 1 <= v <= 31:
            raise ValueError('task_id must be between 1 and 31')
        return v


# === Task State Response ===
class TaskStateResponse(BaseModel):
    """Schema for returning task state"""
    task_id: int
    state: TaskState
