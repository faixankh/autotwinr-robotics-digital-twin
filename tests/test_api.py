from fastapi.testclient import TestClient
from backend.app.main import app


def test_health():
    client = TestClient(app)
    res = client.get('/health')
    assert res.status_code == 200
    assert res.json()['status'] == 'healthy'


def test_summary():
    client = TestClient(app)
    res = client.get('/api/v1/summary')
    assert res.status_code == 200
    assert 'success_rate' in res.json()
