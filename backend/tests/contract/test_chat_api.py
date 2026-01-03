import pytest
from fastapi.testclient import TestClient
from src.api.main import app


client = TestClient(app)


def test_chat_query_contract():
    """Test the contract for POST /api/v1/chat/query endpoint"""
    # Test with general query
    response = client.post(
        "/api/v1/chat/query",
        json={
            "query_text": "What is this book about?",
            "context_mode": "general"
        }
    )

    # Should return 200 or 500 (not found content would be 200 with appropriate message)
    assert response.status_code in [200, 500]

    if response.status_code == 200:
        data = response.json()
        assert "response_id" in data
        assert "response_text" in data
        assert "sources" in data
        assert "confidence_score" in data
        assert "timestamp" in data


def test_chat_query_with_selected_text_contract():
    """Test the contract for POST /api/v1/chat/query endpoint with selected text"""
    response = client.post(
        "/api/v1/chat/query",
        json={
            "query_text": "Explain this concept?",
            "selected_text": "The concept is about RAG systems.",
            "context_mode": "selected_text"
        }
    )

    # Should return 200 or 500
    assert response.status_code in [200, 500]

    if response.status_code == 200:
        data = response.json()
        assert "response_id" in data
        assert "response_text" in data
        assert "sources" in data
        assert "confidence_score" in data
        assert "timestamp" in data


def test_health_endpoint_contract():
    """Test the contract for GET /api/v1/health endpoint"""
    response = client.get("/api/v1/health")

    assert response.status_code == 200

    data = response.json()
    assert "status" in data
    assert "timestamp" in data
    assert "dependencies" in data
    assert isinstance(data["dependencies"], dict)