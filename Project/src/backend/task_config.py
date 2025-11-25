# Task Configuration
# Maps task IDs (1-31) to their properties including XP values and categories

TASK_DEFINITIONS = {
    # === Mental Health (Category 1) ===
    1: {
        "id": 1,
        "description": "Call family",
        "xp_value": 5,
        "category": 1,
        "cooldown": 86400,  # 24 hours
        "difficulty": "normal"
    },
    2: {
        "id": 2,
        "description": "Do something you like doing for 10 minutes",
        "xp_value": 5,
        "category": 1,
        "cooldown": 14400,  # 4 hours
        "difficulty": "normal"
    },
    3: {
        "id": 3,
        "description": "Meditate for 5 minutes",
        "xp_value": 5,
        "category": 1,
        "cooldown": 14400,  # 4 hours
        "difficulty": "normal"
    },
    4: {
        "id": 4,
        "description": "Journal 3 sentences",
        "xp_value": 5,
        "category": 1,
        "cooldown": 43200,  # 12 hours
        "difficulty": "normal"
    },
    5: {
        "id": 5,
        "description": "Sleep 8 hours",
        "xp_value": 10,
        "category": 1,
        "cooldown": 86400,  # 24 hours
        "difficulty": "normal"
    },
    
    # === Physical Health (Category 2) ===
    6: {
        "id": 6,
        "description": "10 Pushups",
        "xp_value": 5,
        "category": 2,
        "cooldown": 7200,  # 2 hours
        "difficulty": "normal"
    },
    7: {
        "id": 7,
        "description": "5 minute walk",
        "xp_value": 5,
        "category": 2,
        "cooldown": 7200,  # 2 hours
        "difficulty": "normal"
    },
    8: {
        "id": 8,
        "description": "Go to the gym",
        "xp_value": 20,
        "category": 2,
        "cooldown": 43200,  # 12 hours
        "difficulty": "hard"
    },
    9: {
        "id": 9,
        "description": "Go on a run",
        "xp_value": 10,
        "category": 2,
        "cooldown": 14400,  # 4 hours
        "difficulty": "medium"
    },
    10: {
        "id": 10,
        "description": "Play a sport",
        "xp_value": 10,
        "category": 2,
        "cooldown": 14400,  # 4 hours
        "difficulty": "medium"
    },
    11: {
        "id": 11,
        "description": "Stretch 5 minutes",
        "xp_value": 5,
        "category": 2,
        "cooldown": 7200,  # 2 hours
        "difficulty": "normal"
    },
    
    # === Nutrition (Category 3) ===
    12: {
        "id": 12,
        "description": "Eat a fruit/vegetable",
        "xp_value": 5,
        "category": 3,
        "cooldown": 7200,  # 2 hours
        "difficulty": "normal"
    },
    13: {
        "id": 13,
        "description": "Eat breakfast",
        "xp_value": 5,
        "category": 3,
        "cooldown": 86400,  # 24 hours (once per day)
        "difficulty": "normal"
    },
    14: {
        "id": 14,
        "description": "Eat lunch",
        "xp_value": 5,
        "category": 3,
        "cooldown": 86400,  # 24 hours (once per day)
        "difficulty": "normal"
    },
    15: {
        "id": 15,
        "description": "Eat dinner",
        "xp_value": 5,
        "category": 3,
        "cooldown": 86400,  # 24 hours (once per day)
        "difficulty": "normal"
    },
    16: {
        "id": 16,
        "description": "Drink water",
        "xp_value": 5,
        "category": 3,
        "cooldown": 3600,  # 1 hour
        "difficulty": "normal"
    },
    17: {
        "id": 17,
        "description": "No caffeine for a day",
        "xp_value": 15,
        "category": 3,
        "cooldown": 86400,  # 24 hours
        "difficulty": "medium"
    },
    
    # === Productivity (Category 4) ===
    18: {
        "id": 18,
        "description": "Max social media 60 minutes a day",
        "xp_value": 20,
        "category": 4,
        "cooldown": 86400,  # 24 hours
        "difficulty": "hard"
    },
    19: {
        "id": 19,
        "description": "Complete an assignment",
        "xp_value": 10,
        "category": 4,
        "cooldown": 7200,  # 2 hours
        "difficulty": "medium"
    },
    20: {
        "id": 20,
        "description": "Check emails",
        "xp_value": 5,
        "category": 4,
        "cooldown": 14400,  # 4 hours
        "difficulty": "normal"
    },
    21: {
        "id": 21,
        "description": "Apply to job/internship",
        "xp_value": 30,
        "category": 4,
        "cooldown": 86400,  # 24 hours
        "difficulty": "hard"
    },
    22: {
        "id": 22,
        "description": "Study/Learn for 1 hour",
        "xp_value": 10,
        "category": 4,
        "cooldown": 7200,  # 2 hours
        "difficulty": "medium"
    },
    
    # === Hygiene (Category 5) ===
    23: {
        "id": 23,
        "description": "Morning skincare",
        "xp_value": 5,
        "category": 5,
        "cooldown": 43200,  # 12 hours
        "difficulty": "normal"
    },
    24: {
        "id": 24,
        "description": "Night skincare",
        "xp_value": 5,
        "category": 5,
        "cooldown": 43200,  # 12 hours
        "difficulty": "normal"
    },
    25: {
        "id": 25,
        "description": "Cold shower",
        "xp_value": 30,
        "category": 5,
        "cooldown": 43200,  # 12 hours
        "difficulty": "hard"
    },
    26: {
        "id": 26,
        "description": "Warm shower",
        "xp_value": 20,
        "category": 5,
        "cooldown": 43200,  # 12 hours
        "difficulty": "normal"
    },
    27: {
        "id": 27,
        "description": "Do laundry",
        "xp_value": 10,
        "category": 5,
        "cooldown": 172800,  # 48 hours (2 days)
        "difficulty": "easy"
    },
    28: {
        "id": 28,
        "description": "Brush teeth",
        "xp_value": 5,
        "category": 5,
        "cooldown": 14400,  # 4 hours
        "difficulty": "normal"
    },
    29: {
        "id": 29,
        "description": "Make bed",
        "xp_value": 5,
        "category": 5,
        "cooldown": 86400,  # 24 hours
        "difficulty": "normal"
    },
    
    # === Bonus (Category 6) ===
    30: {
        "id": 30,
        "description": "Complement somebody",
        "xp_value": 5,
        "category": 6,
        "cooldown": 7200,  # 2 hours
        "difficulty": "normal"
    },
    31: {
        "id": 31,
        "description": "Practice language for 10 minutes",
        "xp_value": 10,
        "category": 6,
        "cooldown": 7200,  # 2 hours
        "difficulty": "normal"
    },
}

# Category names for reference
CATEGORY_NAMES = {
    1: "Mental Health",
    2: "Physical Health",
    3: "Nutrition",
    4: "Productivity",
    5: "Hygiene",
    6: "Bonus"
}

# XP required for each level (progressive difficulty)
# Each level requires more XP than the previous one
def get_xp_for_level(level: int) -> int:
    """Calculate total XP required to reach a specific level"""
    if level <= 1:
        return 0
    
    total = 0
    for lvl in range(1, level):
        # Progressive XP: starts at 50, increases by 10 each level
        # Level 2: 50, Level 3: 60, Level 4: 70, etc.
        total += 50 + (lvl - 1) * 10
    
    return total

def get_task_definition(task_id: int) -> dict:
    """Get task definition by ID"""
    return TASK_DEFINITIONS.get(task_id)

def get_rank_tier(total_xp: int) -> int:
    """Calculate rank based on level (rank = level, capped at 30)"""
    level = get_level_from_xp(total_xp)
    return min(level, 30)

def get_level_from_xp(total_xp: int) -> int:
    """Calculate level from total XP"""
    level = 1
    while level < 30 and total_xp >= get_xp_for_level(level + 1):
        level += 1
    return level

def get_xp_for_current_level(total_xp: int) -> tuple:
    """Returns (xp_in_current_level, xp_needed_for_next_level)"""
    level = get_level_from_xp(total_xp)
    
    if level >= 30:
        # Max level reached
        return (0, 0)
    
    xp_at_current_level = get_xp_for_level(level)
    xp_at_next_level = get_xp_for_level(level + 1)
    
    xp_in_current = total_xp - xp_at_current_level
    xp_needed = xp_at_next_level - xp_at_current_level
    
    return (xp_in_current, xp_needed)
