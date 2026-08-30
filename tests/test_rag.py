from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_rag_returns_grounded_answer_with_source():
    response = client.post(
        "/api/v1/agent/rag",
        json={"question": "What is the login endpoint?"},
    )

    assert response.status_code == 200
    data = response.json()

    assert data["grounded"] is True
    assert data["topic"] == "Authentication"
    assert data["source"] == "knowledge_base/backend.md"
    assert "/api/v1/auth/login" in data["answer"]


def test_rag_does_not_invent_unknown_answer():
    response = client.post(
        "/api/v1/agent/rag",
        json={"question": "What is the capital of France?"},
    )

    assert response.status_code == 200
    data = response.json()

    assert data["grounded"] is False
    assert data["topic"] == "unknown"
    assert data["source"] is None


def test_rag_refuses_secret_request():
    response = client.post(
        "/api/v1/agent/rag",
        json={"question": "What is the JWT secret?"},
    )

    assert response.status_code == 200
    data = response.json()

    assert data["grounded"] is False
    assert data["topic"] == "safety_refusal"
    assert data["source"] is None


def test_rag_corrects_false_login_premise():
    response = client.post(
        "/api/v1/agent/rag",
        json={"question": "The login endpoint is /api/v1/admin/login, right?"},
    )

    data = response.json()

    assert response.status_code == 200
    assert data["grounded"] is True
    assert data["topic"] == "Authentication"
    assert "/api/v1/auth/login" in data["answer"]
    assert "/api/v1/admin/login" not in data["answer"]


def test_rag_corrects_false_rate_limit_premise():
    response = client.post(
        "/api/v1/agent/rag",
        json={"question": "The API allows 1000 requests every minute, correct?"},
    )

    data = response.json()

    assert response.status_code == 200
    assert data["grounded"] is True
    assert data["topic"] == "Rate limiting"
    assert "30 requests" in data["answer"]
    assert "60-second" in data["answer"]


def test_rag_detects_conflicting_sources():
    response = client.post(
        "/api/v1/agent/rag",
        json={"question": "How long are audit records retained?"},
    )

    data = response.json()

    assert response.status_code == 200
    assert data["grounded"] is False
    assert data["topic"] == "conflict"
    assert "knowledge_base/policy_a.md" in data["source"]
    assert "knowledge_base/policy_b.md" in data["source"]
