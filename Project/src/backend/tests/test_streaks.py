"""
Tests for streak functionality
"""
import pytest
from datetime import datetime, timezone, timedelta
from models.user import User

def test_first_task_completion_creates_streak():
    """Test that first completion creates a streak of 1"""
    user = User(username="testuser")
    
    # First completion
    user.complete_task(1, 5, 1)
    task_state = user.get_task_state(1)
    
    assert task_state['streak'] == 1
    assert task_state['total_completions'] == 1
    assert 'last_completed' in task_state


def test_same_day_completion_maintains_streak():
    """Test that completing a task multiple times on the same day doesn't increment streak"""
    user = User(username="testuser")
    
    # First completion
    user.complete_task(1, 5, 1)
    task_state = user.get_task_state(1)
    assert task_state['streak'] == 1
    
    # Second completion on same day (simulated by immediate completion)
    user.complete_task(1, 5, 1)
    task_state = user.get_task_state(1)
    assert task_state['streak'] == 1  # Should stay at 1
    assert task_state['total_completions'] == 2


def test_consecutive_day_increments_streak():
    """Test that completing a task on consecutive days increments streak"""
    user = User(username="testuser")
    
    # Day 1 completion
    user.complete_task(1, 5, 1)
    task_state = user.get_task_state(1)
    assert task_state['streak'] == 1
    
    # Manually set last_completed to yesterday to simulate next day
    yesterday = datetime.now(timezone.utc) - timedelta(days=1)
    task_state = user.get_task_state(1)
    task_state['last_completed'] = yesterday.isoformat()
    user.update_task_state(1, task_state)
    
    # Day 2 completion
    user.complete_task(1, 5, 1)
    task_state = user.get_task_state(1)
    assert task_state['streak'] == 2
    assert task_state['total_completions'] == 2


def test_missed_day_resets_streak():
    """Test that missing a day (2+ days gap) resets streak to 1"""
    user = User(username="testuser")
    
    # Initial completion
    user.complete_task(1, 5, 1)
    task_state = user.get_task_state(1)
    initial_streak = task_state['streak']
    assert initial_streak == 1
    
    # Simulate completion from 3 days ago
    three_days_ago = datetime.now(timezone.utc) - timedelta(days=3)
    task_state['last_completed'] = three_days_ago.isoformat()
    user.update_task_state(1, task_state)
    
    # Complete again today (after missing 2 full days)
    user.complete_task(1, 5, 1)
    task_state = user.get_task_state(1)
    assert task_state['streak'] == 1  # Reset to 1
    assert task_state['total_completions'] == 2


def test_long_streak_progression():
    """Test building a long streak over multiple consecutive days"""
    user = User(username="testuser")
    
    # Day 1 - first completion
    user.complete_task(1, 5, 1)
    task_state = user.get_task_state(1)
    assert task_state['streak'] == 1
    
    # Simulate 7 more consecutive days (each one day after the previous)
    for expected_streak in range(2, 9):  # Will test streaks 2 through 8
        # Set last_completed to yesterday to simulate next day
        yesterday = datetime.now(timezone.utc) - timedelta(days=1)
        task_state = user.get_task_state(1)
        task_state['last_completed'] = yesterday.isoformat()
        user.update_task_state(1, task_state)
        
        # Complete task "today"
        user.complete_task(1, 5, 1)
        task_state = user.get_task_state(1)
        
        # Verify streak incremented
        assert task_state['streak'] == expected_streak


def test_different_tasks_have_independent_streaks():
    """Test that different tasks maintain independent streaks"""
    user = User(username="testuser")
    
    # Complete task 1
    user.complete_task(1, 5, 1)
    task1_state = user.get_task_state(1)
    assert task1_state['streak'] == 1
    
    # Complete task 2
    user.complete_task(2, 5, 1)
    task2_state = user.get_task_state(2)
    assert task2_state['streak'] == 1
    
    # Simulate next day for task 1 only
    yesterday = datetime.now(timezone.utc) - timedelta(days=1)
    task1_state['last_completed'] = yesterday.isoformat()
    user.update_task_state(1, task1_state)
    
    # Complete task 1 again (next day)
    user.complete_task(1, 5, 1)
    task1_state = user.get_task_state(1)
    assert task1_state['streak'] == 2
    
    # Task 2 should still be at streak 1
    task2_state = user.get_task_state(2)
    assert task2_state['streak'] == 1


def test_streak_persists_across_sessions():
    """Test that streak information is stored in task state"""
    user = User(username="testuser")
    
    # Complete task and build a streak
    user.complete_task(1, 5, 1)
    
    # Simulate next day
    yesterday = datetime.now(timezone.utc) - timedelta(days=1)
    task_state = user.get_task_state(1)
    task_state['last_completed'] = yesterday.isoformat()
    user.update_task_state(1, task_state)
    
    user.complete_task(1, 5, 1)
    
    # Get task state - should have streak of 2
    final_state = user.get_task_state(1)
    assert final_state['streak'] == 2
    assert 'last_completed' in final_state
    
    # Verify the state is stored in the JSON column
    assert final_state == user.task_1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
