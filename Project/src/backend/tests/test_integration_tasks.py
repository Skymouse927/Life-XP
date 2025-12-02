"""
Integration tests for task endpoints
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
    existing = db.query(User).filter(User.username == 'tasktest').first()
    if existing:
        db.delete(existing)
        db.commit()
    db.close()
    
    # Create and login user
    client.post('/api/auth/signup', json={
        'username': 'tasktest',
        'password': 'password123'
    })
    
    yield client
    
    # Cleanup
    db = SessionLocal()
    user = db.query(User).filter(User.username == 'tasktest').first()
    if user:
        db.delete(user)
        db.commit()
    db.close()

def test_list_tasks(authenticated_client):
    """Test fetching task list"""
    response = authenticated_client.get('/api/tasks/list')
    
    assert response.status_code == 200
    data = response.get_json()
    assert 'tasks' in data
    assert len(data['tasks']) == 31  # All tasks

def test_complete_task(authenticated_client):
    """Test completing a task"""
    response = authenticated_client.post('/api/tasks/complete', json={
        'task_id': 1
    })
    
    assert response.status_code == 200
    data = response.get_json()
    assert 'xp_awarded' in data
    assert data['xp_awarded'] == 5

def test_complete_task_cooldown(authenticated_client):
    """Test task cooldown enforcement"""
    # Complete task first time
    authenticated_client.post('/api/tasks/complete', json={'task_id': 16})
    
    # Try to complete again (should fail due to cooldown)
    response = authenticated_client.post('/api/tasks/complete', json={'task_id': 16})
    
    # Server returns 429 Too Many Requests for cooldown
    assert response.status_code == 429
    data = response.get_json()
    assert 'cooldown' in data['error'].lower() or 'cooldown_remaining' in data

def test_complete_invalid_task(authenticated_client):
    """Test completing invalid task ID"""
    response = authenticated_client.post('/api/tasks/complete', json={
        'task_id': 999
    })
    
    assert response.status_code == 400


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
