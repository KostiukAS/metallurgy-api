from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_health_check_endpoint():
    response = client.get("/health")
    
    assert response.status_code in [200, 503]
    
    data = response.json()
    if response.status_code == 200:
        assert data == {"status": "UP", "database": "connected"}
    elif response.status_code == 503:
        assert "detail" in data
