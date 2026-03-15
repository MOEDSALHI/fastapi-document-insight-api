from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_analyze_returns_mocked_response() -> None:
    payload = {
        "text": "Bonjour, nous devons finaliser le dossier avant vendredi et envoyer le compte-rendu au client.",
        "document_type": "email",
        "language": "fr",
    }

    response = client.post("/api/v1/analyze", json=payload)

    assert response.status_code == 200

    data = response.json()

    assert "summary" in data
    assert "key_points" in data
    assert "action_items" in data
    assert "risks" in data
    assert "priority" in data
    assert data["priority"] == "medium"