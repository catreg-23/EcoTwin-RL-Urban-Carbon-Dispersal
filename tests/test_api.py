from fastapi.testclient import TestClient

from backend.api.main import app


client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200

    data = response.json()
    assert data["status"] == "running"


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_get_simulation():
    response = client.get("/simulation")
    assert response.status_code == 200

    data = response.json()
    assert "step" in data
    assert "running" in data
    assert "carbon_level" in data
    assert "traffic_level" in data


def test_start_simulation():
    response = client.post("/simulation/start")
    assert response.status_code == 200

    data = response.json()
    assert data["running"] is True


def test_stop_simulation():
    response = client.post("/simulation/stop")
    assert response.status_code == 200

    data = response.json()
    assert data["running"] is False


def test_reset_simulation():
    response = client.post("/simulation/reset")
    assert response.status_code == 200

    data = response.json()

    assert data["step"] == 0
    assert data["running"] is False
    assert data["carbon_level"] == 0.0
    assert data["traffic_level"] == 0.0


def test_step_simulation():
    client.post("/simulation/reset")

    response = client.post("/simulation/step")

    assert response.status_code == 200

    data = response.json()

    assert data["step"] == 1
    assert data["running"] is True
    assert data["traffic_level"] == 1.0
    assert data["carbon_level"] == 0.5