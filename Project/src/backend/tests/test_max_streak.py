"""
Test max_streak and leaderboard sorting
"""
from models.user import User
from datetime import datetime, timezone, timedelta

def test_max_streak_calculation():
    """Test that max_streak correctly finds the highest streak across all tasks"""
    user = User(username="testuser")
    
    # Complete task 1 (streak 1)
    user.complete_task(1, 5, 1)
    assert user.max_streak == 1
    
    # Complete task 2 (streak 1)
    user.complete_task(2, 5, 1)
    assert user.max_streak == 1  # Still 1, both tasks at streak 1
    
    # Simulate task 1 completed yesterday, then complete today
    yesterday = datetime.now(timezone.utc) - timedelta(days=1)
    task_state = user.get_task_state(1)
    task_state['last_completed'] = yesterday.isoformat()
    user.update_task_state(1, task_state)
    
    user.complete_task(1, 5, 1)
    assert user.max_streak == 2  # Task 1 now has streak 2
    
    # Task 2 still at 1, max should be 2
    task_2_state = user.get_task_state(2)
    assert task_2_state['streak'] == 1
    assert user.max_streak == 2


def test_max_streak_with_multiple_tasks():
    """Test max_streak with multiple tasks at different streak levels"""
    user = User(username="testuser")
    
    # Create tasks with different streaks
    for task_id in [1, 2, 3]:
        user.complete_task(task_id, 5, 1)
    
    assert user.max_streak == 1
    
    # Build up streak on task 3
    for day in range(1, 5):
        yesterday = datetime.now(timezone.utc) - timedelta(days=1)
        task_state = user.get_task_state(3)
        task_state['last_completed'] = yesterday.isoformat()
        user.update_task_state(3, task_state)
        user.complete_task(3, 5, 1)
    
    # Task 3 should have highest streak
    task_3_state = user.get_task_state(3)
    assert task_3_state['streak'] == 5
    assert user.max_streak == 5


def test_leaderboard_sorting_with_tiebreaker():
    """Test that users with same XP are sorted by max_streak"""
    user1 = User(username="user1")
    user1.total_xp = 100
    user1.complete_task(1, 5, 1)  # streak 1
    
    user2 = User(username="user2")
    user2.total_xp = 100
    user2.complete_task(1, 5, 1)
    # Give user2 a higher streak
    yesterday = datetime.now(timezone.utc) - timedelta(days=1)
    task_state = user2.get_task_state(1)
    task_state['last_completed'] = yesterday.isoformat()
    user2.update_task_state(1, task_state)
    user2.complete_task(1, 5, 1)  # streak 2
    
    user3 = User(username="user3")
    user3.total_xp = 100
    user3.complete_task(1, 5, 1)
    # Give user3 even higher streak
    for _ in range(2):
        yesterday = datetime.now(timezone.utc) - timedelta(days=1)
        task_state = user3.get_task_state(1)
        task_state['last_completed'] = yesterday.isoformat()
        user3.update_task_state(1, task_state)
        user3.complete_task(1, 5, 1)  # streak 3
    
    # Sort users by XP then max_streak
    users = [user1, user2, user3]
    users_sorted = sorted(
        users,
        key=lambda u: (u.total_xp, u.max_streak),
        reverse=True
    )
    
    # All have same XP, so should be sorted by max_streak desc
    assert users_sorted[0].username == "user3"  # streak 3
    assert users_sorted[1].username == "user2"  # streak 2
    assert users_sorted[2].username == "user1"  # streak 1
    
    assert users_sorted[0].max_streak == 3
    assert users_sorted[1].max_streak == 2
    assert users_sorted[2].max_streak == 1


if __name__ == "__main__":
    test_max_streak_calculation()
    print("✓ test_max_streak_calculation passed")
    
    test_max_streak_with_multiple_tasks()
    print("✓ test_max_streak_with_multiple_tasks passed")
    
    test_leaderboard_sorting_with_tiebreaker()
    print("✓ test_leaderboard_sorting_with_tiebreaker passed")
    
    print("\n✅ All tests passed!")
