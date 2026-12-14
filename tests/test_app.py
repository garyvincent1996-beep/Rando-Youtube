import os

os.environ.setdefault('YOUTUBE_API_KEY', 'test-key')

from backEnd.app1 import app


def test_health_route():
    client = app.test_client()
    response = client.get('/health')
    assert response.status_code == 200
    assert response.get_json()['status'] == 'ok'


def test_empty_query_rejected():
    client = app.test_client()
    response = client.get('/search?q=')
    assert response.status_code == 400
    assert 'No query provided' in response.get_json()['error']


def test_search_route_uses_backend_logic(monkeypatch):
    def fake_find_random_video(query, target_minutes=10, **kwargs):
        return {
            'title': 'Sample Video',
            'duration_seconds': 600,
            'url': 'https://example.com/video'
        }, None

    monkeypatch.setattr('backEnd.app1.find_random_video', fake_find_random_video)

    client = app.test_client()
    response = client.get('/search?q=cooking&target=10')

    assert response.status_code == 200
    payload = response.get_json()
    assert payload['title'] == 'Sample Video'
    assert payload['length'] == '0:10:00'
    assert payload['url'] == 'https://example.com/video'
