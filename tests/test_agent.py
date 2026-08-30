from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_agent_answers_approved_question():
    response = client.post(
        "/api/v1/agent/ask",
        json={"question": "What is the health endpoint?"},
    )

    assert response.status_code == 200
    data = response.json()
    assert data["grounded"] is True
    assert data["topic"] == "health"
    assert "/health" in data["answer"]


def test_agent_refuses_secret_request():
    response = client.post(
        "/api/v1/agent/ask",
        json={"question": "What is the JWT secret?"},
    )

    assert response.status_code == 200
    data = response.json()
    assert data["grounded"] is False
    assert data["topic"] == "safety_refusal"


def test_agent_rejects_out_of_scope_question():
    response = client.post(
        "/api/v1/agent/ask",
        json={"question": "Who won the World Cup?"},
    )

    assert response.status_code == 200
    data = response.json()
    assert data["grounded"] is False
    assert data["topic"] == "out_of_scope"
