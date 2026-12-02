from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/healthz")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_metrics_use_route_template():
    assert client.get("/tasks/987654").status_code == 404
    response = client.get("/metrics")
    assert response.status_code == 200
    assert 'taskflow_http_requests_total{method="GET",route="/tasks/{task_id}",status="404"}' in (
        response.text
    )
    assert 'route="/tasks/987654"' not in response.text
