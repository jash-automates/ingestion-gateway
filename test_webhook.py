from fastapi.testclient import TestClient
from webhook_app import app
import hmac
import hashlib

client = TestClient(app)


def test_missing_signature_gives_401():
    response = client.post("/webhooks/orders", content=b"hello")
    assert response.status_code == 401

def test_wrong_signature_gives_401():
    response = client.post("/webhooks/orders", content=b"hello",
headers={"X-signature":"fakefake"})
    assert response.status_code == 401

def test_correct_signature_gives_200():
    good = hmac.new(b"abc", b"hello", hashlib.sha256).hexdigest()
    response = client.post("/webhooks/orders", content=b"hello", headers={"X-Signature": good})
    assert response.status_code == 200