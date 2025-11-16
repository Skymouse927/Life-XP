from functools import wraps
from flask import session, jsonify, g
from sqlalchemy.orm import Session
from models.user import User

def get_db():
    """Get database session from Flask g object"""
    from app import db
    if 'db_session' not in g:
        g.db_session = db.session
    return g.db_session

def get_current_user(db: Session = None):
    """Get current authenticated user from session"""
    if db is None:
        db = get_db()
    
    user_id = session.get('user_id')
    if not user_id:
        return None
    
    return db.query(User).filter(User.id == user_id).first()

def login_required(f):
    """Decorator to require authentication"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        db = get_db()
        user = get_current_user(db)
        
        if not user:
            return jsonify({"error": "Unauthorized", "message": "Please log in"}), 401
        
        g.current_user = user
        return f(*args, **kwargs)
    return decorated_function

def get_current_user_or_401():
    """Helper to get current user or return 401"""
    if not hasattr(g, 'current_user'):
        return None, (jsonify({"error": "Unauthorized"}), 401)
    return g.current_user, None
