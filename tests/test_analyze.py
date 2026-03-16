from fastapi.testclient import TestClient

from app.core.exceptions import LLMConnectionError, LLMResponseFormatError
from app.main import app
from app.services.llm_service import LLMService

client = TestClient(app)


def test_analyze_ok(monkeypatch) -> None:
    def fake_analyze_document(self, text: str, document_type: str, language: str) -> dict:
        return {
            "summary": "Résumé mocké",
            "key_points": ["Point 1", "Point 2"],
            "action_items": ["Action 1"],
            "risks": [],
            "priority": "medium",
        }

    monkeypatch.setattr(LLMService, "analyze_document", fake_analyze_document)

    payload = {
        "text": "Bonjour, nous devons finaliser le dossier avant vendredi.",
        "document_type": "email",
        "language": "fr",
    }

    response = client.post("/api/v1/analyze", json=payload)

    assert response.status_code == 200
    assert response.json() == {
        "summary": "Résumé mocké",
        "key_points": ["Point 1", "Point 2"],
        "action_items": ["Action 1"],
        "risks": [],
        "priority": "medium",
    }


def test_analyze_rejects_blank_text() -> None:
    payload = {
        "text": "   ",
        "document_type": "email",
        "language": "fr",
    }

    response = client.post("/api/v1/analyze", json=payload)

    assert response.status_code == 422
    data = response.json()
    assert "detail" in data


def test_analyze_rejects_too_long_document() -> None:
    payload = {
        "text": "a" * 12001,
        "document_type": "report",
        "language": "fr",
    }

    response = client.post("/api/v1/analyze", json=payload)

    assert response.status_code == 400
    assert response.json() == {
        "detail": "Document too long. Maximum allowed length is 12000 characters."
    }


def test_analyze_handles_invalid_llm_json(monkeypatch) -> None:
    def fake_analyze_document(self, text: str, document_type: str, language: str) -> dict:
        raise LLMResponseFormatError("LLM did not return valid JSON.")

    monkeypatch.setattr(LLMService, "analyze_document", fake_analyze_document)

    payload = {
        "text": "Texte de test",
        "document_type": "generic",
        "language": "fr",
    }

    response = client.post("/api/v1/analyze", json=payload)

    assert response.status_code == 500
    assert response.json() == {
        "detail": "LLM did not return valid JSON."
    }


def test_analyze_handles_provider_error(monkeypatch) -> None:
    def fake_analyze_document(self, text: str, document_type: str, language: str) -> dict:
        raise LLMConnectionError("OpenAI quota exceeded or rate limited.")

    monkeypatch.setattr(LLMService, "analyze_document", fake_analyze_document)

    payload = {
        "text": "Texte de test",
        "document_type": "generic",
        "language": "fr",
    }

    response = client.post("/api/v1/analyze", json=payload)

    assert response.status_code == 502
    assert response.json() == {
        "detail": "OpenAI quota exceeded or rate limited."
    }