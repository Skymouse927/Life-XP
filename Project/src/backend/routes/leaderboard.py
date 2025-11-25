from flask import Blueprint, jsonify, session, request
from sqlalchemy import desc
from database import SessionLocal
from models.user import User
from schemas.user import LeaderboardEntry, LeaderboardResponse

leaderboard_bp = Blueprint('leaderboard', __name__)

@leaderboard_bp.route('/', methods=['GET', 'OPTIONS'])
def get_leaderboard():
    """
    Get leaderboard with top 10 users by total XP.
    If current user is outside top 10, include their position at the bottom.
    """
    # Handle preflight OPTIONS request
    if request.method == 'OPTIONS':
        return '', 200
    
    # Check authentication
    if 'user_id' not in session:
        return jsonify({"error": "Unauthorized"}), 401
    
    current_user_id = session['user_id']
    db = SessionLocal()
    
    try:
        # Get all users
        all_users = db.query(User).all()
        
        # Sort by total_xp descending, then by max_streak descending (tiebreaker)
        all_users_sorted = sorted(
            all_users,
            key=lambda u: (u.total_xp, u.max_streak),
            reverse=True
        )
        total_users = len(all_users_sorted)
        
        # Build top 10 leaderboard entries
        top_users = []
        current_user_entry = None
        current_user_position = None
        
        for position, user in enumerate(all_users_sorted, start=1):
            entry = LeaderboardEntry(
                position=position,
                user_id=user.user_id,
                username=user.username,
                total_xp=user.total_xp,
                level=user.level,
                rank_tier=user.rank_tier,
                max_streak=user.max_streak,
                is_current_user=(user.user_id == current_user_id)
            )
            
            # Add to top 10
            if position <= 10:
                top_users.append(entry)
            
            # Track current user's position
            if user.user_id == current_user_id:
                current_user_position = position
                if position > 10:
                    current_user_entry = entry
        
        # Build response
        response = LeaderboardResponse(
            top_users=top_users,
            current_user_entry=current_user_entry,
            total_users=total_users
        )
        
        return jsonify(response.model_dump()), 200
        
    except Exception as e:
        return jsonify({"error": "Failed to fetch leaderboard", "message": str(e)}), 500
    finally:
        db.close()
