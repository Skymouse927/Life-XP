from flask import Blueprint, request, jsonify, session
from pydantic import ValidationError
from sqlalchemy.exc import IntegrityError
from database import SessionLocal
from models.user import User
from schemas.user import UserCreate, UserLogin, UserResponse

auth_bp = Blueprint('auth', __name__)

def get_db():
    """Get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_user_tasks(user):
    """Helper function to extract all task states from a user"""
    tasks = {}
    for i in range(1, 32):  # task_1 to task_31
        task_state = getattr(user, f'task_{i}', {})
        tasks[i] = task_state
    return tasks

@auth_bp.route('/signup', methods=['POST'])
def signup():
    """Create a new user account"""
    try:
        # Validate input with Pydantic
        data = UserCreate(**request.get_json())
    except ValidationError as err:
        return jsonify({"error": "Validation failed", "details": err.errors()}), 400
    
    db = SessionLocal()
    
    try:
        # Check if username exists
        existing_user = db.query(User).filter(User.username == data.username).first()
        if existing_user:
            return jsonify({"error": "Username already exists"}), 409
        
        # Create new user
        user = User(username=data.username)
        user.set_password(data.password)
        
        db.add(user)
        db.commit()
        db.refresh(user)
        
        # Auto-login after signup
        session['user_id'] = user.user_id
        session['username'] = user.username
        
        # Return response using Pydantic schema
        user_response = UserResponse(
            user_id=user.user_id,
            username=user.username,
            created_at=user.created_at,
            total_xp=user.total_xp,
            level=user.level,
            rank_tier=user.rank_tier,
            xp_in_current_level=user.xp_in_current_level,
            xp_to_next_level=user.xp_to_next_level,
            total_xp_cat_1=user.total_xp_cat_1,
            total_xp_cat_2=user.total_xp_cat_2,
            total_xp_cat_3=user.total_xp_cat_3,
            total_xp_cat_4=user.total_xp_cat_4,
            total_xp_cat_5=user.total_xp_cat_5,
            total_xp_cat_6=user.total_xp_cat_6
        )
        
        return jsonify({
            "message": "User created successfully",
            "user": user_response.model_dump()
        }), 201
        
    except IntegrityError:
        db.rollback()
        return jsonify({"error": "Username already exists"}), 409
    except Exception as e:
        db.rollback()
        return jsonify({"error": "Database error", "message": str(e)}), 500
    finally:
        db.close()

@auth_bp.route('/login', methods=['POST'])
def login():
    """Authenticate user and create session"""
    try:
        data = UserLogin(**request.get_json())
    except ValidationError as err:
        return jsonify({"error": "Validation failed", "details": err.errors()}), 400
    
    db = SessionLocal()
    
    try:
        # Find user
        user = db.query(User).filter(User.username == data.username).first()
        
        if not user or not user.check_password(data.password):
            return jsonify({"error": "Invalid credentials"}), 401
        
        # Create session
        session['user_id'] = user.user_id
        session['username'] = user.username
        
        user_response = UserResponse(
            user_id=user.user_id,
            username=user.username,
            created_at=user.created_at,
            total_xp=user.total_xp,
            level=user.level,
            rank_tier=user.rank_tier,
            xp_in_current_level=user.xp_in_current_level,
            xp_to_next_level=user.xp_to_next_level,
            total_xp_cat_1=user.total_xp_cat_1,
            total_xp_cat_2=user.total_xp_cat_2,
            total_xp_cat_3=user.total_xp_cat_3,
            total_xp_cat_4=user.total_xp_cat_4,
            total_xp_cat_5=user.total_xp_cat_5,
            total_xp_cat_6=user.total_xp_cat_6
        )
        
        return jsonify({
            "message": "Login successful",
            "user": user_response.model_dump()
        }), 200
        
    finally:
        db.close()

@auth_bp.route('/logout', methods=['POST'])
def logout():
    """Clear user session"""
    session.clear()
    return jsonify({"message": "Logout successful"}), 200

@auth_bp.route('/me', methods=['GET'])
def get_me():
    """Get current authenticated user info"""
    if 'user_id' not in session:
        return jsonify({"error": "Unauthorized"}), 401
    
    db = SessionLocal()
    
    try:
        user = db.query(User).filter(User.user_id == session['user_id']).first()
        
        if not user:
            return jsonify({"error": "User not found"}), 404
        
        user_response = UserResponse(
            user_id=user.user_id,
            username=user.username,
            created_at=user.created_at,
            total_xp=user.total_xp,
            level=user.level,
            rank_tier=user.rank_tier,
            xp_in_current_level=user.xp_in_current_level,
            xp_to_next_level=user.xp_to_next_level,
            total_xp_cat_1=user.total_xp_cat_1,
            total_xp_cat_2=user.total_xp_cat_2,
            total_xp_cat_3=user.total_xp_cat_3,
            total_xp_cat_4=user.total_xp_cat_4,
            total_xp_cat_5=user.total_xp_cat_5,
            total_xp_cat_6=user.total_xp_cat_6
        )
        
        return jsonify({"user": user_response.model_dump()}), 200
        
    finally:
        db.close()

@auth_bp.route('/users', methods=['GET'])
def get_all_users():
    """Get all users with their tasks"""
    db = SessionLocal()
    
    try:
        # Get all users sorted by total_xp descending
        users = db.query(User).order_by(User.total_xp.desc()).all()
        
        users_list = [
            {
                "user_id": user.user_id,
                "username": user.username,
                "max_streak": user.max_streak,
                "total_xp": user.total_xp,
                "total_xp_cat_1": user.total_xp_cat_1,
                "total_xp_cat_2": user.total_xp_cat_2,
                "total_xp_cat_3": user.total_xp_cat_3,
                "total_xp_cat_4": user.total_xp_cat_4,
                "total_xp_cat_5": user.total_xp_cat_5,
                "total_xp_cat_6": user.total_xp_cat_6,
                "created_at": user.created_at.isoformat() if user.created_at else None,
                "tasks": get_user_tasks(user)
            }
            for user in users
        ]
        
        return jsonify({
            "users": users_list,
            "count": len(users_list)
        }), 200
        
    except Exception as e:
        return jsonify({"error": "Failed to fetch users", "message": str(e)}), 500
    finally:
        db.close()
