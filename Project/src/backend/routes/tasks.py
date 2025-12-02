from flask import Blueprint, request, jsonify, session
from pydantic import ValidationError
from database import SessionLocal
from models.user import User
from schemas.user import TaskCompleteRequest
from task_config import get_task_definition, TASK_DEFINITIONS
from datetime import datetime, timedelta, timezone
from logger import getLogger

tasks_bp = Blueprint('tasks', __name__)
logger = getLogger(__name__)

def get_cooldown_remaining(last_completed_str, cooldown_seconds):
    """
    Calculate remaining cooldown time in seconds.
    
    Cooldowns prevent users from spamming the same task repeatedly.
    Each task has a cooldown period (e.g., 1 hour, 6 hours, 24 hours).
    
    Args:
        last_completed_str (str): ISO format timestamp of last completion
        cooldown_seconds (int): Cooldown duration in seconds
    
    Returns:
        int: Remaining cooldown time in seconds, or 0 if cooldown has expired
    """
    if not last_completed_str:
        return 0
    
    try:
        # Parse the ISO timestamp and ensure it's timezone-aware
        last_completed = datetime.fromisoformat(last_completed_str.replace('Z', '+00:00'))
        if last_completed.tzinfo is None:
            last_completed = last_completed.replace(tzinfo=timezone.utc)
        
        # Calculate how much time has passed since completion
        now = datetime.now(timezone.utc)
        time_since_completion = (now - last_completed).total_seconds()
        remaining = cooldown_seconds - time_since_completion
        
        # Return remaining time, or 0 if cooldown has expired
        return max(0, remaining)
    except:
        # If there's any error parsing the timestamp, assume no cooldown
        return 0

def get_current_streak(last_completed_str, stored_streak):
    """
    Calculate what the current streak should be based on when task was last completed.
    
    This function validates whether a streak is still active or has expired.
    A streak expires if more than 1 day has passed since the last completion.
    
    Streak validity rules:
    - Completed today (0 days ago): Streak is active
    - Completed yesterday (1 day ago): Streak is active
    - Completed 2+ days ago: Streak is broken (expired)
    
    Args:
        last_completed_str (str): ISO format timestamp of last completion
        stored_streak (int): The streak value stored in the database
    
    Returns:
        int: Current active streak, or 0 if the streak has expired
    """
    if not last_completed_str or stored_streak == 0:
        return 0
    
    try:
        # Parse the ISO timestamp
        last_completed = datetime.fromisoformat(last_completed_str.replace('Z', '+00:00'))
        if last_completed.tzinfo is None:
            last_completed = last_completed.replace(tzinfo=timezone.utc)
        
        # Compare calendar dates (not timestamps)
        now = datetime.now(timezone.utc)
        last_date = last_completed.date()
        current_date = now.date()
        days_diff = (current_date - last_date).days
        
        # If completed today or yesterday, streak is still active
        if days_diff <= 1:
            return stored_streak
        else:
            # More than 1 day has passed - streak is broken
            return 0
    except:
        # If there's any error, assume streak is broken
        return 0

@tasks_bp.route('/complete', methods=['POST'])
def complete_task():
    """
    Complete a task and award XP.
    
    This endpoint handles the entire task completion flow:
    1. Validates user authentication
    2. Validates the task ID
    3. Checks if the task is on cooldown
    4. Awards XP with streak bonuses
    5. Updates task state (streak, completion count, timestamp)
    
    Request body:
        {"task_id": int}  # Task ID from 1-31
    
    Returns:
        200: Task completed successfully with XP and streak info
        401: User not authenticated
        404: Task or user not found
        429: Task is on cooldown (Too Many Requests)
    """
    logger.info("Task completion attempt")
    
    # Check authentication
    if 'user_id' not in session:
        logger.warning("Unauthorized task completion attempt")
        return jsonify({"error": "Unauthorized"}), 401
    
    try:
        # Validate request
        data = TaskCompleteRequest(**request.get_json())
        task_id = data.task_id
    except ValidationError as err:
        return jsonify({"error": "Validation failed", "details": err.errors()}), 400
    
    # Get task definition
    task_def = get_task_definition(task_id)
    if not task_def:
        return jsonify({"error": "Invalid task ID"}), 404
    
    db = SessionLocal()
    
    try:
        # Get user
        user = db.query(User).filter(User.user_id == session['user_id']).first()
        if not user:
            return jsonify({"error": "User not found"}), 404
        
        logger.debug(f"User {session['user_id']} attempting to complete task {task_id}")
        
        # Check cooldown
        task_state = user.get_task_state(task_id)
        cooldown_remaining = get_cooldown_remaining(
            task_state.get('last_completed') if task_state else None,
            task_def['cooldown']
        )
        
        if cooldown_remaining > 0:
            logger.warning(f"Task {task_id} completion blocked: {cooldown_remaining}s cooldown remaining")
            hours = int(cooldown_remaining // 3600)
            minutes = int((cooldown_remaining % 3600) // 60)
            seconds = int(cooldown_remaining % 60)
            
            time_str = ""
            if hours > 0:
                time_str = f"{hours}h {minutes}m"
            elif minutes > 0:
                time_str = f"{minutes}m {seconds}s"
            else:
                time_str = f"{seconds}s"
            
            return jsonify({
                "error": "Task is on cooldown",
                "cooldown_remaining": cooldown_remaining,
                "cooldown_remaining_formatted": time_str
            }), 429  # 429 Too Many Requests
        
        # Complete the task and award XP
        user.complete_task(
            task_id=task_id,
            xp_value=task_def['xp_value'],
            category=task_def['category']
        )
        
        # Commit changes
        db.commit()
        db.refresh(user)
        
        # Get updated task state for response
        task_state = user.get_task_state(task_id)
        
        # Calculate current streak (should be the new streak after completion)
        current_streak = get_current_streak(
            task_state.get('last_completed'),
            task_state.get('streak', 0)
        )
        
        logger.info(f"✅ User {user.username} completed task {task_id} ({task_def['description']}), earned {task_def['xp_value']} XP, streak: {current_streak}")
        
        # Return success response
        return jsonify({
            "message": "Task completed successfully",
            "xp_awarded": task_def['xp_value'],
            "task": {
                "id": task_id,
                "description": task_def['description'],
                "category": task_def['category'],
                "streak": current_streak
            },
            "user": {
                "total_xp": user.total_xp,
                "level": user.level,
                "rank_tier": user.rank_tier,
                "xp_in_current_level": user.xp_in_current_level,
                "xp_to_next_level": user.xp_to_next_level
            },
            "task_state": task_state
        }), 200
        
    except Exception as e:
        db.rollback()
        logger.error(f"Error completing task: {str(e)}", exc_info=True)
        return jsonify({"error": "Failed to complete task", "message": str(e)}), 500
    finally:
        db.close()

@tasks_bp.route('/list', methods=['GET'])
def list_tasks():
    """Get all available tasks with their definitions"""
    if 'user_id' not in session:
        return jsonify({"error": "Unauthorized"}), 401
    
    db = SessionLocal()
    
    try:
        user = db.query(User).filter(User.user_id == session['user_id']).first()
        if not user:
            return jsonify({"error": "User not found"}), 404
        
        # Build task list with user's progress
        tasks = []
        for task_id, task_def in TASK_DEFINITIONS.items():
            task_state = user.get_task_state(task_id)
            if task_state is None:
                task_state = {}
            
            # Calculate cooldown remaining
            cooldown_remaining = get_cooldown_remaining(
                task_state.get('last_completed'),
                task_def['cooldown']
            )
            
            # Calculate current streak (accounts for expired streaks)
            current_streak = get_current_streak(
                task_state.get('last_completed'),
                task_state.get('streak', 0)
            )
            
            # Calculate XP with streak bonus
            base_xp = task_def['xp_value']
            streak_bonus = max(0, current_streak - 1)
            total_xp_value = base_xp + streak_bonus
            
            tasks.append({
                **task_def,
                "total_completions": task_state.get('total_completions', 0),
                "last_completed": task_state.get('last_completed'),
                "streak": current_streak,
                "streak_bonus": streak_bonus,
                "total_xp_value": total_xp_value,  # XP including streak bonus
                "cooldown_remaining": cooldown_remaining,
                "is_available": cooldown_remaining == 0
            })
        
        return jsonify({
            "tasks": tasks,
            "user": {
                "total_xp": user.total_xp,
                "level": user.level,
                "rank_tier": user.rank_tier
            }
        }), 200
        
    finally:
        db.close()

@tasks_bp.route('/my-progress', methods=['GET'])
def get_my_progress():
    """Get detailed user progress including rank and XP breakdown"""
    if 'user_id' not in session:
        return jsonify({"error": "Unauthorized"}), 401
    
    db = SessionLocal()
    
    try:
        user = db.query(User).filter(User.user_id == session['user_id']).first()
        if not user:
            return jsonify({"error": "User not found"}), 404
        
        return jsonify({
            "user_id": user.user_id,
            "username": user.username,
            "total_xp": user.total_xp,
            "level": user.level,
            "xp_in_current_level": user.xp_in_current_level,
            "xp_to_next_level": user.xp_to_next_level,
            "rank_tier": user.rank_tier,
            "rank_progress": user.get_rank_progress(),
            "category_xp": {
                "mental_health": user.total_xp_cat_1,
                "physical_health": user.total_xp_cat_2,
                "nutrition": user.total_xp_cat_3,
                "productivity": user.total_xp_cat_4,
                "hygiene": user.total_xp_cat_5,
                "bonus": user.total_xp_cat_6
            }
        }), 200
        
    finally:
        db.close()
