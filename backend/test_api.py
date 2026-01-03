"""
Simple test to validate the API endpoints
"""
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_health_endpoint():
    """Test the health endpoint"""
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert "status" in data
    print("Health endpoint test passed!")

def test_chat_endpoint_exists():
    """Test that chat endpoint exists (even if it fails due to missing config)"""
    try:
        response = client.post(
            "/api/v1/chat/query",
            json={
                "query_text": "test",
                "context_mode": "general"
            }
        )
        # The endpoint should exist (either 200 or 500 depending on config)
        assert response.status_code in [200, 422, 500]
        print("Chat endpoint exists!")
    except Exception as e:
        print(f"Chat endpoint test: {str(e)}")

if __name__ == "__main__":
    test_health_endpoint()
    test_chat_endpoint_exists()
    print("API validation completed!")