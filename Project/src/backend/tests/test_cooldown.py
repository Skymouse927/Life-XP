"""
Test cooldown system
"""
import sys
import os

# Add the backend directory to the path
backend_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, backend_dir)

from models.user import User
from task_config import get_task_definition
from routes.tasks import get_cooldown_remaining
from datetime import datetime, timezone, timedelta

def test_cooldown_calculation():
    """Test cooldown remaining calculation"""
    now = datetime.now(timezone.utc)
    
    # Just completed
    last_completed = now.isoformat()
    remaining = get_cooldown_remaining(last_completed, 3600)  # 1 hour cooldown
    assert remaining > 3500  # Should be close to 3600
    assert remaining <= 3600
    
    # Completed 30 minutes ago
    last_completed = (now - timedelta(minutes=30)).isoformat()
    remaining = get_cooldown_remaining(last_completed, 3600)
    assert 1700 < remaining < 1900  # About 30 minutes left
    
    # Completed 2 hours ago (no cooldown)
    last_completed = (now - timedelta(hours=2)).isoformat()
    remaining = get_cooldown_remaining(last_completed, 3600)
    assert remaining == 0


def test_task_cooldown_enforcement():
    """Test that tasks respect cooldown periods"""
    user = User(username="testuser")
    
    # Complete a task (drink water - 1 hour cooldown)
    task_def = get_task_definition(16)
    user.complete_task(16, task_def['xp_value'], task_def['category'])
    
    task_state = user.get_task_state(16)
    assert task_state['last_completed'] is not None
    
    # Check cooldown
    cooldown_remaining = get_cooldown_remaining(
        task_state['last_completed'],
        task_def['cooldown']
    )
    
    # Should have almost full cooldown remaining
    assert cooldown_remaining > 3500  # Close to 1 hour (3600 seconds)


def test_different_task_cooldowns():
    """Test that different tasks have different cooldowns"""
    task_configs = {
        16: 3600,      # Drink water: 1 hour
        8: 43200,      # Go to gym: 12 hours
        1: 86400,      # Call family: 24 hours
        6: 7200,       # 10 Pushups: 2 hours
    }
    
    for task_id, expected_cooldown in task_configs.items():
        task_def = get_task_definition(task_id)
        assert task_def['cooldown'] == expected_cooldown, \
            f"Task {task_id} should have {expected_cooldown}s cooldown, got {task_def['cooldown']}"


def test_cooldown_expires():
    """Test that cooldown expires after the specified time"""
    # Simulate task completed more than cooldown time ago
    past_time = datetime.now(timezone.utc) - timedelta(hours=2)
    last_completed = past_time.isoformat()
    
    # 1 hour cooldown - should be expired
    remaining = get_cooldown_remaining(last_completed, 3600)
    assert remaining == 0


if __name__ == "__main__":
    test_cooldown_calculation()
    print("✓ test_cooldown_calculation passed")
    
    test_task_cooldown_enforcement()
    print("✓ test_task_cooldown_enforcement passed")
    
    test_different_task_cooldowns()
    print("✓ test_different_task_cooldowns passed")
    
    test_cooldown_expires()
    print("✓ test_cooldown_expires passed")
    
    print("\n✅ All cooldown tests passed!")
