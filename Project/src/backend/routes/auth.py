from flask import Blueprint, request, jsonify, session
from marshmallow import ValidationError
from sqlalchemy.exc import IntegrityError
from models.user import User
from schemas.user import UserSignupSchema, UserLoginSchema, UserResponseSchema
from dependencies import get_db, login_required, get_current_user

auth_bp = Blueprint('auth', __name__)

# Initialize schemas
signup_schema = UserSignupSchema()
login_schema = UserLoginSchema()
user_response_schema = UserResponseSchema()
users_response_schema = UserResponseSchema(many=True)

@auth_bp.route('/signup', methods=['POST'])
def signup():
    """Create a new user account"""
    try:
        # Validate input
        data = signup_schema.load(request.get_json())
    except ValidationError as err:
        return jsonify({"error": "Validation failed", "messages": err.messages}), 400
    
    db = get_db()
    
    # Check if username exists
    existing_user = db.query(User).filter(User.username == data['username']).first()
    if existing_user:
        return jsonify({"error": "Username already exists"}), 409
    
    # Create new user
    user = User(username=data['username'])
    user.set_password(data['password'])
    
    try:
        db.add(user)
        db.commit()
        db.refresh(user)
        
        # Auto-login after signup
        session['user_id'] = user.id
        session['username'] = user.username
        
        return jsonify({
            "message": "User created successfully",
            "user": user_response_schema.dump(user)
        }), 201
        
    except IntegrityError:
        db.rollback()
        return jsonify({"error": "Username already exists"}), 409
    except Exception as e:
        db.rollback()
        return jsonify({"error": "Database error", "message": str(e)}), 500

@auth_bp.route('/login', methods=['POST'])
def login():
    """Authenticate user and create session"""
    try:
        data = login_schema.load(request.get_json())
    except ValidationError as err:
        return jsonify({"error": "Validation failed", "messages": err.messages}), 400
    
    db = get_db()
    
    # Find user
    user = db.query(User).filter(User.username == data['username']).first()
    
    if not user or not user.check_password(data['password']):
        return jsonify({"error": "Invalid credentials"}), 401
    
    # Create session
    session['user_id'] = user.id
    session['username'] = user.username
    
    return jsonify({
        "message": "Login successful",
        "user": user_response_schema.dump(user)
    }), 200

@auth_bp.route('/logout', methods=['POST'])
@login_required
def logout():
    """Clear user session"""
    session.clear()
    return jsonify({"message": "Logout successful"}), 200

@auth_bp.route('/users', methods=['GET'])
@login_required
def get_users():
    """Get all users"""
    db = get_db()
    
    # Get all users sorted by XP
    users = db.query(User).order_by(User.xp.desc()).all()
    
    return jsonify({
        "users": users_response_schema.dump(users)
    }), 200

@auth_bp.route('/me', methods=['GET'])
@login_required
def get_me():
    """Get current authenticated user info"""
    user = get_current_user(get_db())
    
    if not user:
        return jsonify({"error": "User not found"}), 404
    
    return jsonify({
        "user": user_response_schema.dump(user)
    }), 200

@auth_bp.route('/me', methods=['PATCH'])
@login_required
def update_me():
    """Update current user (e.g., XP)"""
    db = get_db()
    user = get_current_user(db)
    
    if not user:
        return jsonify({"error": "User not found"}), 404
    
    data = request.get_json()
    
    # Update XP if provided
    if 'xp' in data:
        user.xp = data['xp']
        user.calculate_level()
    
    try:
        db.commit()
        db.refresh(user)
        
        return jsonify({
            "message": "User updated successfully",
            "user": user_response_schema.dump(user)
        }), 200
        
    except Exception as e:
        db.rollback()
        return jsonify({"error": "Database error", "message": str(e)}), 500
