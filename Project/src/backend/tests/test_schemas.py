"""
Test Pydantic schemas for validation
"""
import sys
import os

backend_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, backend_dir)

from pydantic import ValidationError
from schemas.user import (
    UserCreate,
    UserLogin,
    TaskCompleteRequest,
    LeaderboardEntry
)
import pytest

def test_user_create_valid():
    """Test valid user creation schema"""
    user_data = UserCreate(username="newuser", password="password123")
    assert user_data.username == "newuser"
    assert user_data.password == "password123"


def test_user_create_short_password():
    """Test password length validation"""
    with pytest.raises(ValidationError):
        UserCreate(username="user", password="12345")  # Too short


def test_user_create_short_username():
    """Test username length validation"""
    with pytest.raises(ValidationError):
        UserCreate(username="ab", password="password123")  # Too short


def test_user_create_invalid_username():
    """Test username character validation"""
    with pytest.raises(ValidationError):
        UserCreate(username="user@name", password="password123")  # Invalid chars


def test_user_login_valid():
    """Test valid login schema"""
    login_data = UserLogin(username="testuser", password="pass123")
    assert login_data.username == "testuser"
    assert login_data.password == "pass123"


def test_task_complete_valid():
    """Test valid task completion request"""
    request = TaskCompleteRequest(task_id=15)
    assert request.task_id == 15


def test_task_complete_invalid_id():
    """Test task ID validation"""
    with pytest.raises(ValidationError):
        TaskCompleteRequest(task_id=0)  # Too low
    
    with pytest.raises(ValidationError):
        TaskCompleteRequest(task_id=32)  # Too high


def test_leaderboard_entry():
    """Test leaderboard entry schema"""
    entry = LeaderboardEntry(
        position=1,
        user_id=123,
        username="topplayer",
        total_xp=5000,
        level=25,
        rank_tier=25,
        max_streak=10,
        is_current_user=False
    )
    
    assert entry.position == 1
    assert entry.username == "topplayer"
    assert entry.max_streak == 10


if __name__ == "__main__":
    print("Running schema tests with pytest...")
    pytest.main([__file__, "-v"])
