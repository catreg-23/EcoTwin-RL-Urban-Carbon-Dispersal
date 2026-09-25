from fastapi.testclient import TestClient

from backend.api.main import app


client = TestClient(app)


def test_websocket_connection():
    with client.websocket_connect("/ws") as websocket:
        websocket.send_text("test")

        data = websocket.receive_json()

        assert data["type"] == "status"
        assert data["message"] == "Backend connected"
        assert data["data"] == "test"