"""
Test category-specific XP tracking
"""
import sys
import os

backend_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, backend_dir)

from models.user import User

def test_category_xp_initialization():
    """Test all category XP fields start at 0"""
    user = User(username="testuser")
    
    for i in range(1, 7):
        cat_xp = getattr(user, f"total_xp_cat_{i}", None)
        assert cat_xp == 0 or cat_xp is None


def test_category_xp_updates():
    """Test category XP updates on task completion"""
    user = User(username="testuser")
    
    # Complete tasks from different categories
    user.complete_task(1, 5, category=1)  # Mental Health
    user.complete_task(6, 5, category=2)  # Physical Health
    user.complete_task(12, 5, category=3)  # Nutrition
    
    assert user.total_xp_cat_1 == 5
    assert user.total_xp_cat_2 == 5
    assert user.total_xp_cat_3 == 5


def test_category_xp_with_streaks():
    """Test category XP includes streak bonuses"""
    from datetime import datetime, timezone, timedelta
    user = User(username="testuser")
    
    # First completion
    user.complete_task(1, 5, category=1)
    assert user.total_xp_cat_1 == 5  # No bonus on streak 1
    
    # Simulate next day
    task_state = user.get_task_state(1)
    task_state['last_completed'] = (datetime.now(timezone.utc) - timedelta(days=1)).isoformat()
    user.update_task_state(1, task_state)
    
    # Second completion (streak 2, +1 bonus)
    user.complete_task(1, 5, category=1)
    assert user.total_xp_cat_1 == 11  # 5 + 6


def test_multiple_tasks_same_category():
    """Test multiple tasks in same category accumulate XP"""
    user = User(username="testuser")
    
    # Complete multiple Mental Health tasks
    user.complete_task(1, 5, category=1)
    user.complete_task(2, 5, category=1)
    user.complete_task(3, 5, category=1)
    
    assert user.total_xp_cat_1 == 15
    assert user.total_xp == 15


if __name__ == "__main__":
    test_category_xp_initialization()
    print("✓ test_category_xp_initialization passed")
    
    test_category_xp_updates()
    print("✓ test_category_xp_updates passed")
    
    test_category_xp_with_streaks()
    print("✓ test_category_xp_with_streaks passed")
    
    test_multiple_tasks_same_category()
    print("✓ test_multiple_tasks_same_category passed")
    
    print("\n✅ All category XP tests passed!")
