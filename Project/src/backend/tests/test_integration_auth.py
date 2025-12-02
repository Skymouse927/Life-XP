"""
Integration tests for authentication endpoints
Tests actual API routes with Flask test client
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
def clean_test_user():
    """Clean up test user before and after test"""
    db = SessionLocal()
    # Clean before
    existing = db.query(User).filter(User.username == 'integrationtest').first()
    if existing:
        db.delete(existing)
        db.commit()
    
    yield
    
    # Clean after
    existing = db.query(User).filter(User.username == 'integrationtest').first()
    if existing:
        db.delete(existing)
        db.commit()
    db.close()

def test_signup_integration(client, clean_test_user):
    """Test user signup through API"""
    response = client.post('/api/auth/signup', json={
        'username': 'integrationtest',
        'password': 'password123'
    })
    
    assert response.status_code == 201
    data = response.get_json()
    assert 'user' in data
    assert data['user']['username'] == 'integrationtest'
    assert data['user']['total_xp'] == 0

def test_signup_duplicate_username(client, clean_test_user):
    """Test signup with duplicate username"""
    # First signup
    client.post('/api/auth/signup', json={
        'username': 'integrationtest',
        'password': 'password123'
    })
    
    # Second signup with same username
    response = client.post('/api/auth/signup', json={
        'username': 'integrationtest',
        'password': 'password456'
    })
    
    assert response.status_code == 409
    data = response.get_json()
    assert 'error' in data

def test_login_integration(client, clean_test_user):
    """Test user login through API"""
    # First create user
    client.post('/api/auth/signup', json={
        'username': 'integrationtest',
        'password': 'password123'
    })
    
    # Then login
    response = client.post('/api/auth/login', json={
        'username': 'integrationtest',
        'password': 'password123'
    })
    
    assert response.status_code == 200
    data = response.get_json()
    assert 'user' in data
    assert data['user']['username'] == 'integrationtest'

def test_login_invalid_credentials(client):
    """Test login with invalid credentials"""
    response = client.post('/api/auth/login', json={
        'username': 'nonexistent',
        'password': 'wrongpassword'
    })
    
    assert response.status_code == 401
    data = response.get_json()
    assert 'error' in data

def test_logout_integration(client, clean_test_user):
    """Test user logout through API"""
    # First create and login
    client.post('/api/auth/signup', json={
        'username': 'integrationtest',
        'password': 'password123'
    })
    
    # Logout
    response = client.post('/api/auth/logout')
    
    assert response.status_code == 200
    data = response.get_json()
    assert data['message'] == 'Logout successful'

def test_get_current_user(client, clean_test_user):
    """Test getting current authenticated user"""
    # Signup creates session
    client.post('/api/auth/signup', json={
        'username': 'integrationtest',
        'password': 'password123'
    })
    
    # Get current user
    response = client.get('/api/auth/me')
    
    assert response.status_code == 200
    data = response.get_json()
    assert 'user' in data
    assert data['user']['username'] == 'integrationtest'

def test_unauthorized_access(client):
    """Test accessing protected endpoint without authentication"""
    response = client.get('/api/auth/me')
    assert response.status_code == 401


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
