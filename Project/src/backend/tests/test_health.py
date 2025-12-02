"""
Test health endpoint
"""
import sys
import os

# Add the backend directory to the path
backend_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, backend_dir)

from app import app

def test_health_endpoint():
    """Test that health endpoint returns 200 OK"""
    client = app.test_client()
    response = client.get('/api/health')
    
    assert response.status_code == 200
    assert response.json == {"status": "ok"}

if __name__ == "__main__":
    test_health_endpoint()
    print("✓ test_health_endpoint passed")
    print("\n✅ All health tests passed!")