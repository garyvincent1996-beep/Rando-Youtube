"""Template for adding automated tests.

Copy this file or copy individual tests into a focused test module.
Run with: py -m pytest -q
"""

import os

import pytest

os.environ.setdefault("YOUTUBE_API_KEY", "test-key")

from backEnd.app1 import app


@pytest.fixture
def client():
    """Create an isolated Flask test client for each test."""
    return app.test_client()


def test_health_route_template(client):
    """Replace this with the behavior your feature must guarantee."""
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_invalid_input_template(client):
    """Template for validating bad input without calling external APIs."""
    response = client.get("/search", query_string={"q": "", "target": 10})

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_successful_service_response_template(client, monkeypatch):
    """Template for testing a successful API response with the service stubbed."""
    def fake_find_random_video(query, target_minutes=10, **kwargs):
        return {
            "title": "Sample Video",
            "duration_seconds": 600,
            "url": "https://example.com/video",
        }, None

    monkeypatch.setattr("backEnd.app1.find_random_video", fake_find_random_video)
    response = client.get("/search", query_string={"q": "cooking", "target": 10})

    assert response.status_code == 200
    assert response.get_json() == {
        "title": "Sample Video",
        "length": "0:10:00",
        "url": "https://example.com/video",
    }
