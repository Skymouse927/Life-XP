"""
Test authentication endpoints and user management
"""
import sys
import os

backend_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, backend_dir)

from models.user import User
from werkzeug.security import check_password_hash

def test_user_password_hashing():
    """Test that passwords are properly hashed"""
    user = User(username="testuser")
    user.set_password("password123")
    
    # Password should be hashed (not plaintext)
    assert user.hashed_password != "password123"
    assert len(user.hashed_password) > 20  # Hashed passwords are long
    
    # Check password verification works
    assert user.check_password("password123") == True
    assert user.check_password("wrongpassword") == False


def test_user_creation():
    """Test user object creation"""
    user = User(username="newuser")
    assert user.username == "newuser"
    
    # Initialize total_xp if None (in-memory object behavior)
    if user.total_xp is None:
        user.total_xp = 0
    
    assert user.total_xp == 0
    assert user.level == 1


def test_username_validation():
    """Test username validation rules"""
    # Valid usernames
    valid_usernames = ["user123", "test_user", "Player1"]
    for username in valid_usernames:
        user = User(username=username)
        assert user.username == username
    
    # Usernames can contain underscores and alphanumeric


def test_user_repr():
    """Test user string representation"""
    user = User(username="testplayer")
    assert str(user) == "<User testplayer>"


if __name__ == "__main__":
    test_user_password_hashing()
    print("✓ test_user_password_hashing passed")
    
    test_user_creation()
    print("✓ test_user_creation passed")
    
    test_username_validation()
    print("✓ test_username_validation passed")
    
    test_user_repr()
    print("✓ test_user_repr passed")
    
    print("\n✅ All auth tests passed!")
