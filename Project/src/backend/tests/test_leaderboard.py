"""
Test leaderboard functionality
"""
import sys
import os

backend_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, backend_dir)

from models.user import User
from datetime import datetime, timezone

def test_leaderboard_sorting():
    """Test users are sorted by XP"""
    users = [
        User(username="user1"),
        User(username="user2"),
        User(username="user3"),
    ]
    
    users[0].total_xp = 100
    users[1].total_xp = 500
    users[2].total_xp = 300
    
    sorted_users = sorted(users, key=lambda u: u.total_xp, reverse=True)
    
    assert sorted_users[0].username == "user2"
    assert sorted_users[1].username == "user3"
    assert sorted_users[2].username == "user1"


def test_leaderboard_tie_breaking():
    """Test tie-breaking by max_streak"""
    from datetime import datetime, timezone
    user1 = User(username="tied1")
    user2 = User(username="tied2")
    
    user1.total_xp = 100
    user2.total_xp = 100
    
    # Set current time for active streaks
    now = datetime.now(timezone.utc).isoformat()
    
    # Manually set streaks for testing with recent completion times
    user1.update_task_state(1, {"streak": 5, "last_completed": now})
    user2.update_task_state(1, {"streak": 10, "last_completed": now})
    
    users = [user1, user2]
    sorted_users = sorted(
        users,
        key=lambda u: (u.total_xp, u.max_streak),
        reverse=True
    )
    
    # User2 should be first (higher streak)
    assert sorted_users[0].username == "tied2"


def test_max_streak_property():
    """Test max_streak calculation across tasks"""
    user = User(username="streaker")
    
    # Set multiple task streaks
    now = datetime.now(timezone.utc).isoformat()
    user.update_task_state(1, {"streak": 3, "last_completed": now})
    user.update_task_state(2, {"streak": 7, "last_completed": now})
    user.update_task_state(3, {"streak": 5, "last_completed": now})
    
    # Max streak should be 7
    assert user.max_streak == 7


if __name__ == "__main__":
    test_leaderboard_sorting()
    print("✓ test_leaderboard_sorting passed")
    
    test_leaderboard_tie_breaking()
    print("✓ test_leaderboard_tie_breaking passed")
    
    test_max_streak_property()
    print("✓ test_max_streak_property passed")
    
    print("\n✅ All leaderboard tests passed!")
