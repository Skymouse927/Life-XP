"""
Test task configuration and XP calculations
"""
import sys
import os

backend_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, backend_dir)

from task_config import (
    get_task_definition,
    get_xp_for_level,
    get_level_from_xp,
    get_xp_for_current_level,
    get_rank_tier,
    TASK_DEFINITIONS,
    CATEGORY_NAMES
)

def test_all_tasks_defined():
    """Test that all 31 tasks are defined"""
    assert len(TASK_DEFINITIONS) == 31
    
    # Check all task IDs from 1 to 31 exist
    for task_id in range(1, 32):
        assert task_id in TASK_DEFINITIONS


def test_task_structure():
    """Test that each task has required fields"""
    required_fields = ['id', 'description', 'xp_value', 'category', 'cooldown']
    
    for task_id, task_def in TASK_DEFINITIONS.items():
        for field in required_fields:
            assert field in task_def, f"Task {task_id} missing {field}"
        
        # Validate data types
        assert isinstance(task_def['id'], int)
        assert isinstance(task_def['description'], str)
        assert isinstance(task_def['xp_value'], int)
        assert isinstance(task_def['category'], int)
        assert isinstance(task_def['cooldown'], int)
        
        # Validate ranges
        assert 1 <= task_def['category'] <= 6
        assert task_def['xp_value'] > 0
        assert task_def['cooldown'] > 0


def test_category_distribution():
    """Test that tasks are distributed across all categories"""
    category_counts = {i: 0 for i in range(1, 7)}
    
    for task_def in TASK_DEFINITIONS.values():
        category_counts[task_def['category']] += 1
    
    # Each category should have at least one task
    for category, count in category_counts.items():
        assert count > 0, f"Category {category} has no tasks"


def test_xp_progression():
    """Test XP required for levels increases progressively"""
    level_1_xp = get_xp_for_level(1)
    level_2_xp = get_xp_for_level(2)
    level_3_xp = get_xp_for_level(3)
    level_10_xp = get_xp_for_level(10)
    
    assert level_1_xp == 0
    assert level_2_xp == 50
    assert level_3_xp == 110  # 50 + 60
    assert level_10_xp > level_3_xp
    
    # Each level should require more XP than previous
    for level in range(2, 30):
        assert get_xp_for_level(level + 1) > get_xp_for_level(level)


def test_level_from_xp():
    """Test level calculation from XP"""
    assert get_level_from_xp(0) == 1
    assert get_level_from_xp(49) == 1
    assert get_level_from_xp(50) == 2
    assert get_level_from_xp(110) == 3
    assert get_level_from_xp(10000) <= 30  # Max level is 30


def test_rank_tier():
    """Test rank tier calculation"""
    assert get_rank_tier(0) == 1
    assert get_rank_tier(50) == 2
    assert get_rank_tier(260) == 5
    assert get_rank_tier(100000) == 30  # Capped at 30


def test_xp_for_current_level():
    """Test XP progress within current level"""
    # At 55 XP (level 2)
    xp_in_current, xp_needed = get_xp_for_current_level(55)
    assert xp_in_current == 5  # 55 - 50
    assert xp_needed == 60  # Level 3 requires 60 XP from level 2
    
    # At max level
    xp_in_current, xp_needed = get_xp_for_current_level(100000)
    assert xp_in_current == 0
    assert xp_needed == 0


def test_get_task_definition():
    """Test retrieving task definitions"""
    task_1 = get_task_definition(1)
    assert task_1 is not None
    assert task_1['id'] == 1
    assert task_1['description'] == "Call family"
    
    # Invalid task ID
    invalid_task = get_task_definition(999)
    assert invalid_task is None


def test_category_names():
    """Test all category names are defined"""
    assert len(CATEGORY_NAMES) == 6
    assert CATEGORY_NAMES[1] == "Mental Health"
    assert CATEGORY_NAMES[2] == "Physical Health"
    assert CATEGORY_NAMES[6] == "Bonus"


def test_cooldown_variety():
    """Test that tasks have varied cooldowns"""
    cooldowns = set()
    for task_def in TASK_DEFINITIONS.values():
        cooldowns.add(task_def['cooldown'])
    
    # Should have at least 4 different cooldown values
    assert len(cooldowns) >= 4


if __name__ == "__main__":
    test_all_tasks_defined()
    print("✓ test_all_tasks_defined passed")
    
    test_task_structure()
    print("✓ test_task_structure passed")
    
    test_category_distribution()
    print("✓ test_category_distribution passed")
    
    test_xp_progression()
    print("✓ test_xp_progression passed")
    
    test_level_from_xp()
    print("✓ test_level_from_xp passed")
    
    test_rank_tier()
    print("✓ test_rank_tier passed")
    
    test_xp_for_current_level()
    print("✓ test_xp_for_current_level passed")
    
    test_get_task_definition()
    print("✓ test_get_task_definition passed")
    
    test_category_names()
    print("✓ test_category_names passed")
    
    test_cooldown_variety()
    print("✓ test_cooldown_variety passed")
    
    print("\n✅ All task config tests passed!")
