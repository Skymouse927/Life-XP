"""
Tests for XP assignment and rank calculation
"""
import pytest
from datetime import datetime
from models.user import User
from task_config import get_task_definition, get_rank_tier, RANK_TIERS

def test_user_initial_state():
    """Test that a new user starts with 0 XP and Bronze rank"""
    user = User(username="testuser")
    assert user.total_xp == 0
    assert user.level == 1
    assert user.rank_tier == "Bronze"
    assert user.xp_in_current_level == 0
    assert user.xp_to_next_level == 100


def test_complete_task_awards_xp():
    """Test that completing a task awards the correct XP"""
    user = User(username="testuser")
    user.set_password("password123")
    
    # Complete task 1 (Call family - 5 XP, Category 1)
    task_def = get_task_definition(1)
    user.complete_task(1, task_def['xp_value'], task_def['category'])
    
    assert user.total_xp == 5
    assert user.total_xp_cat_1 == 5
    assert user.level == 1
    assert user.xp_in_current_level == 5
    assert user.xp_to_next_level == 95


def test_level_progression():
    """Test that users level up correctly"""
    user = User(username="testuser")
    user.set_password("password123")
    
    # Manually set XP to test levels
    user.total_xp = 0
    assert user.level == 1
    
    user.total_xp = 99
    assert user.level == 1
    assert user.xp_in_current_level == 99
    assert user.xp_to_next_level == 1
    
    user.total_xp = 100
    assert user.level == 2
    assert user.xp_in_current_level == 0
    assert user.xp_to_next_level == 100
    
    user.total_xp = 250
    assert user.level == 3
    assert user.xp_in_current_level == 50
    assert user.xp_to_next_level == 50


def test_rank_tier_progression():
    """Test that rank tiers update based on XP thresholds"""
    user = User(username="testuser")
    
    # Bronze (0-99 XP)
    user.total_xp = 0
    assert user.rank_tier == "Bronze"
    
    user.total_xp = 99
    assert user.rank_tier == "Bronze"
    
    # Silver (100-299 XP)
    user.total_xp = 100
    assert user.rank_tier == "Silver"
    
    user.total_xp = 299
    assert user.rank_tier == "Silver"
    
    # Gold (300-599 XP)
    user.total_xp = 300
    assert user.rank_tier == "Gold"
    
    user.total_xp = 599
    assert user.rank_tier == "Gold"
    
    # Platinum (600-999 XP)
    user.total_xp = 600
    assert user.rank_tier == "Platinum"
    
    user.total_xp = 999
    assert user.rank_tier == "Platinum"
    
    # Diamond (1000+ XP)
    user.total_xp = 1000
    assert user.rank_tier == "Diamond"
    
    user.total_xp = 5000
    assert user.rank_tier == "Diamond"


def test_category_xp_tracking():
    """Test that XP is correctly tracked per category"""
    user = User(username="testuser")
    
    # Mental Health task (Category 1)
    user.complete_task(1, 5, 1)
    assert user.total_xp_cat_1 == 5
    assert user.total_xp == 5
    
    # Physical Health task (Category 2)
    user.complete_task(6, 5, 2)
    assert user.total_xp_cat_2 == 5
    assert user.total_xp == 10
    
    # Nutrition task (Category 3)
    user.complete_task(12, 5, 3)
    assert user.total_xp_cat_3 == 5
    assert user.total_xp == 15
    
    # Productivity task (Category 4)
    user.complete_task(18, 20, 4)
    assert user.total_xp_cat_4 == 20
    assert user.total_xp == 35
    
    # Hygiene task (Category 5)
    user.complete_task(23, 5, 5)
    assert user.total_xp_cat_5 == 5
    assert user.total_xp == 40
    
    # Bonus task (Category 6)
    user.complete_task(30, 5, 6)
    assert user.total_xp_cat_6 == 5
    assert user.total_xp == 45


def test_task_streak_increments():
    """Test that task streak increments on completion"""
    user = User(username="testuser")
    
    # First completion
    user.complete_task(1, 5, 1)
    task_state = user.get_task_state(1)
    assert task_state['streak'] == 1
    assert task_state['total_completions'] == 1
    
    # Second completion
    user.complete_task(1, 5, 1)
    task_state = user.get_task_state(1)
    assert task_state['streak'] == 2
    assert task_state['total_completions'] == 2
    
    # Third completion
    user.complete_task(1, 5, 1)
    task_state = user.get_task_state(1)
    assert task_state['streak'] == 3
    assert task_state['total_completions'] == 3


def test_task_state_updates():
    """Test that task state is properly updated"""
    user = User(username="testuser")
    
    # Initially, task state should be empty
    task_state = user.get_task_state(1)
    assert task_state == {}
    
    # Complete task
    user.complete_task(1, 5, 1)
    task_state = user.get_task_state(1)
    
    assert task_state['id'] == 1
    assert task_state['completed'] == True
    assert 'last_completed' in task_state
    assert task_state['streak'] == 1
    assert task_state['total_completions'] == 1


def test_multiple_task_completions():
    """Test completing multiple different tasks"""
    user = User(username="testuser")
    
    # Complete 5 tasks
    tasks_to_complete = [
        (1, 5, 1),   # Call family
        (6, 5, 2),   # 10 Pushups
        (12, 5, 3),  # Eat fruit/vegetable
        (18, 20, 4), # Max social media
        (23, 5, 5),  # Morning skincare
    ]
    
    for task_id, xp, category in tasks_to_complete:
        user.complete_task(task_id, xp, category)
    
    # Verify total XP
    assert user.total_xp == 40
    
    # Verify each category XP
    assert user.total_xp_cat_1 == 5
    assert user.total_xp_cat_2 == 5
    assert user.total_xp_cat_3 == 5
    assert user.total_xp_cat_4 == 20
    assert user.total_xp_cat_5 == 5


def test_high_xp_task():
    """Test completing a high XP task"""
    user = User(username="testuser")
    
    # Complete "Apply to job/internship" (30 XP)
    task_def = get_task_definition(21)
    user.complete_task(21, task_def['xp_value'], task_def['category'])
    
    assert user.total_xp == 30
    assert user.total_xp_cat_4 == 30  # Productivity category


def test_rank_progress_info():
    """Test the get_rank_progress method"""
    user = User(username="testuser")
    
    # Bronze to Silver
    user.total_xp = 50
    progress = user.get_rank_progress()
    assert progress['current_rank'] == "Bronze"
    assert progress['next_rank'] == "Silver"
    assert progress['xp_to_next_rank'] == 50  # 100 - 50
    
    # Silver to Gold
    user.total_xp = 200
    progress = user.get_rank_progress()
    assert progress['current_rank'] == "Silver"
    assert progress['next_rank'] == "Gold"
    assert progress['xp_to_next_rank'] == 100  # 300 - 200
    
    # Diamond (max rank)
    user.total_xp = 1500
    progress = user.get_rank_progress()
    assert progress['current_rank'] == "Diamond"
    assert progress['next_rank'] == "Max"
    assert progress['xp_to_next_rank'] == 0


def test_xp_persistence_simulation():
    """Test that XP values would persist correctly (simulated)"""
    user = User(username="testuser")
    user.set_password("password123")
    
    # Complete some tasks
    user.complete_task(1, 5, 1)
    user.complete_task(8, 20, 2)  # Go to gym
    
    # Store current state
    total_xp = user.total_xp
    level = user.level
    rank = user.rank_tier
    
    # Simulate logout/login by creating a new user object with same XP
    new_user_session = User(username="testuser")
    new_user_session.total_xp = total_xp
    
    # Verify persistence
    assert new_user_session.total_xp == 25
    assert new_user_session.level == level
    assert new_user_session.rank_tier == rank


def test_task_definitions():
    """Test that all 31 tasks have valid definitions"""
    for task_id in range(1, 32):
        task_def = get_task_definition(task_id)
        
        assert task_def is not None
        assert 'id' in task_def
        assert 'description' in task_def
        assert 'xp_value' in task_def
        assert 'category' in task_def
        assert 'cooldown' in task_def
        assert task_def['category'] in [1, 2, 3, 4, 5, 6]
        assert task_def['xp_value'] > 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
