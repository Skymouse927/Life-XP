"""
Integration tests for leaderboard endpoint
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

@pytest.fixture
def authenticated_client(client):
    """Create authenticated test client"""
    # Clean up first
    db = SessionLocal()
    existing = db.query(User).filter(User.username == 'leaderboardtest').first()
    if existing:
        db.delete(existing)
        db.commit()
    db.close()
    
    # Create and login user
    client.post('/api/auth/signup', json={
        'username': 'leaderboardtest',
        'password': 'password123'
    })
    
    yield client
    
    # Cleanup
    db = SessionLocal()
    user = db.query(User).filter(User.username == 'leaderboardtest').first()
    if user:
        db.delete(user)
        db.commit()
    db.close()

def test_leaderboard_endpoint(authenticated_client):
    """Test leaderboard returns valid data"""
    response = authenticated_client.get('/api/leaderboard/')
    
    assert response.status_code == 200
    data = response.get_json()
    assert 'top_users' in data
    assert 'total_users' in data
    assert isinstance(data['top_users'], list)

def test_leaderboard_structure(authenticated_client):
    """Test leaderboard entry structure"""
    response = authenticated_client.get('/api/leaderboard/')
    
    assert response.status_code == 200
    data = response.get_json()
    
    if len(data['top_users']) > 0:
        user = data['top_users'][0]
        assert 'position' in user
        assert 'username' in user
        assert 'total_xp' in user
        assert 'level' in user
        assert 'rank_tier' in user


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
