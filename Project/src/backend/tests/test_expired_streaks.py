"""
Test that streaks expire correctly when not maintained
"""
import sys
sys.path.insert(0, '/Users/aaronxu/project_team_13/Project/src/backend')

from models.user import User
from routes.tasks import get_current_streak
from datetime import datetime, timezone, timedelta

def test_streak_expires_after_two_days():
    """Test that streak becomes 0 when more than 1 day passes"""
    # Simulate completion 2 days ago
    two_days_ago = datetime.now(timezone.utc) - timedelta(days=2)
    last_completed = two_days_ago.isoformat()
    
    # User had a streak of 5
    stored_streak = 5
    
    # Current streak should be 0 (expired)
    current_streak = get_current_streak(last_completed, stored_streak)
    assert current_streak == 0, f"Expected streak 0, got {current_streak}"


def test_streak_active_when_completed_today():
    """Test that streak is active when completed today"""
    # Completed 2 hours ago today
    today = datetime.now(timezone.utc) - timedelta(hours=2)
    last_completed = today.isoformat()
    
    stored_streak = 3
    
    # Streak should still be 3
    current_streak = get_current_streak(last_completed, stored_streak)
    assert current_streak == 3, f"Expected streak 3, got {current_streak}"


def test_streak_active_when_completed_yesterday():
    """Test that streak is active when completed yesterday"""
    # Completed yesterday
    yesterday = datetime.now(timezone.utc) - timedelta(days=1)
    last_completed = yesterday.isoformat()
    
    stored_streak = 7
    
    # Streak should still be 7 (can complete today to continue)
    current_streak = get_current_streak(last_completed, stored_streak)
    assert current_streak == 7, f"Expected streak 7, got {current_streak}"


def test_streak_expires_after_week():
    """Test that old streaks definitely expire"""
    # Completed a week ago
    week_ago = datetime.now(timezone.utc) - timedelta(days=7)
    last_completed = week_ago.isoformat()
    
    stored_streak = 10
    
    # Streak should be 0 (definitely expired)
    current_streak = get_current_streak(last_completed, stored_streak)
    assert current_streak == 0, f"Expected streak 0, got {current_streak}"


def test_max_streak_ignores_expired():
    """Test that max_streak property only counts active streaks"""
    user = User(username="testuser")
    
    # Complete task 1 today - active streak
    from task_config import get_task_definition
    task_def = get_task_definition(1)
    user.complete_task(1, task_def['xp_value'], task_def['category'])
    
    # Manually set an old completion on task 2 with high streak (should be ignored)
    old_time = datetime.now(timezone.utc) - timedelta(days=5)
    task_2_state = {
        "id": 2,
        "last_completed": old_time.isoformat(),
        "total_completions": 10,
        "streak": 10,  # High streak but expired
        "completed": True
    }
    user.update_task_state(2, task_2_state)
    
    # max_streak should be 1 (from task 1), not 10 (expired)
    assert user.max_streak == 1, f"Expected max_streak 1, got {user.max_streak}"


if __name__ == "__main__":
    test_streak_expires_after_two_days()
    print("✓ test_streak_expires_after_two_days passed")
    
    test_streak_active_when_completed_today()
    print("✓ test_streak_active_when_completed_today passed")
    
    test_streak_active_when_completed_yesterday()
    print("✓ test_streak_active_when_completed_yesterday passed")
    
    test_streak_expires_after_week()
    print("✓ test_streak_expires_after_week passed")
    
    test_max_streak_ignores_expired()
    print("✓ test_max_streak_ignores_expired passed")
    
    print("\n✅ All expired streak tests passed!")
