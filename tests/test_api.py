from fastapi.testclient import TestClient
from backend.api import app

client = TestClient(app)


def test_summarize_endpoint_bad_url():
    response = client.post("/api/summarize", json={"url": "https://example.com"})
    assert response.status_code == 400
    assert response.json()["detail"] == "Invalid YouTube URL."


def test_summarize_endpoint_success(monkeypatch):
    monkeypatch.setattr("backend.api.get_transcript", lambda video_id, languages=None: "Sample transcript")
    monkeypatch.setattr("backend.api.summarize_transcript", lambda transcript: "## TL;DR\nSample summary.")

    response = client.post(
        "/api/summarize",
        json={"url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ", "languages": ["en"]},
    )
    assert response.status_code == 200
    assert response.json()["video_id"] == "dQw4w9WgXcQ"
    assert "Sample summary." in response.json()["summary"]