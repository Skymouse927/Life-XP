"""
End-to-end tests simulating complete user journeys
"""
import sys
import os
import pytest

backend_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, backend_dir)

from app import app
from database import SessionLocal
from models.user import User

@pytest.fixture
def client():
    """Create test client"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

@pytest.fixture(autouse=True)
def cleanup():
    """Clean up test users"""
    yield
    db = SessionLocal()
    for username in ['e2e_user', 'e2e_competitor']:
        user = db.query(User).filter(User.username == username).first()
        if user:
            db.delete(user)
            db.commit()
    db.close()

def test_new_user_journey(client):
    """Test complete new user journey: signup -> complete tasks -> check profile"""
    # Step 1: Sign up
    signup_response = client.post('/api/auth/signup', json={
        'username': 'e2e_user',
        'password': 'test123456'
    })
    assert signup_response.status_code == 201
    
    # Step 2: Check initial state
    profile_response = client.get('/api/auth/me')
    assert profile_response.status_code == 200
    profile = profile_response.get_json()['user']
    assert profile['total_xp'] == 0
    assert profile['level'] == 1
    
    # Step 3: Complete first task
    task_response = client.post('/api/tasks/complete', json={'task_id': 1})
    assert task_response.status_code == 200
    assert task_response.get_json()['xp_awarded'] == 5
    
    # Step 4: Check XP increased
    profile_response = client.get('/api/auth/me')
    profile = profile_response.get_json()['user']
    assert profile['total_xp'] == 5
    
    # Step 5: Check leaderboard
    leaderboard_response = client.get('/api/leaderboard/')
    assert leaderboard_response.status_code == 200
    
    # Step 6: Logout
    logout_response = client.post('/api/auth/logout')
    assert logout_response.status_code == 200

def test_returning_user_journey(client):
    """Test returning user: login -> continue tasks -> check progress"""
    # Setup: Create user first
    client.post('/api/auth/signup', json={
        'username': 'e2e_user',
        'password': 'test123456'
    })
    client.post('/api/auth/logout')
    
    # Step 1: Login
    login_response = client.post('/api/auth/login', json={
        'username': 'e2e_user',
        'password': 'test123456'
    })
    assert login_response.status_code == 200
    
    # Step 2: List tasks
    tasks_response = client.get('/api/tasks/list')
    assert tasks_response.status_code == 200
    assert len(tasks_response.get_json()['tasks']) == 31
    
    # Step 3: Complete multiple tasks
    for task_id in [2, 3, 6]:
        response = client.post('/api/tasks/complete', json={'task_id': task_id})
        assert response.status_code == 200
    
    # Step 4: Check final XP
    profile_response = client.get('/api/auth/me')
    profile = profile_response.get_json()['user']
    assert profile['total_xp'] == 15  # 3 tasks * 5 XP each

def test_competitive_users_journey(client):
    """Test multiple users competing on leaderboard"""
    # User 1: Sign up and complete tasks
    client.post('/api/auth/signup', json={
        'username': 'e2e_user',
        'password': 'test123456'
    })
    for task_id in [1, 2, 3]:
        client.post('/api/tasks/complete', json={'task_id': task_id})
    client.post('/api/auth/logout')
    
    # User 2: Sign up and complete more tasks
    client.post('/api/auth/signup', json={
        'username': 'e2e_competitor',
        'password': 'test123456'
    })
    for task_id in [1, 2, 3, 6, 7]:
        client.post('/api/tasks/complete', json={'task_id': task_id})
    
    # Check leaderboard
    leaderboard_response = client.get('/api/leaderboard/')
    assert leaderboard_response.status_code == 200
    leaderboard = leaderboard_response.get_json()
    
    # User 2 should have more XP
    assert leaderboard['total_users'] >= 2


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
