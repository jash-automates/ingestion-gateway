from fastapi.testclient import TestClient

from echo_app import app

client = TestClient(app)


def test_echo_counts_bytes():
    response = client.post("/echo", content=b'{"id":1}')
    assert response.status_code == 200
    assert response.json() == {"bytes_received": 8}
