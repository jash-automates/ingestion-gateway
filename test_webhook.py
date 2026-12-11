import hashlib
import hmac
import time

import pytest
from fastapi.testclient import TestClient

import webhook_app
from notebook import open_notebook
from webhook_app import app

client = TestClient(app)


@pytest.fixture(autouse=True)
def clean_notebook(tmp_path, monkeypatch):
    fresh = open_notebook(str(tmp_path / "test.db"))
    monkeypatch.setattr(webhook_app, "conn", fresh)


def test_missing_timestamp_gives_401():
    response = client.post("/webhooks/orders", content=b"hello")
    assert response.status_code == 401


def test_wrong_signature_gives_401():
    timestamp = str(int(time.time()))
    response = client.post(
        "/webhooks/orders",
        content=b"hello",
        headers={"X-Timestamp": timestamp, "X-signature": "fakefake"},
    )
    assert response.status_code == 401


def test_correct_signature_gives_200():
    timestamp = str(int(time.time()))
    signed_text = timestamp.encode("utf-8") + b"." + b"hello"
    good = hmac.new(b"abc", signed_text, hashlib.sha256).hexdigest()
    response = client.post(
        "/webhooks/orders",
        content=b"hello",
        headers={"X-Timestamp": timestamp, "X-Signature": good},
    )
    assert response.status_code == 200


def test_stale_timestamp_gives_401():
    timestamp = str(int(time.time()) - 600)
    signed_text = timestamp.encode("utf-8") + b"." + b"hello"
    good = hmac.new(b"abc", signed_text, hashlib.sha256).hexdigest()
    response = client.post(
        "/webhooks/orders",
        content=b"hello",
        headers={"X-Timestamp": timestamp, "X-Signature": good},
    )
    assert response.status_code == 401


def test_unreadable_timestamp_gives_400():
    timestamp = "abc"
    signed_text = timestamp.encode("utf-8") + b"." + b"hello"
    good = hmac.new(b"abc", signed_text, hashlib.sha256).hexdigest()
    response = client.post(
        "/webhooks/orders",
        content=b"hello",
        headers={"X-Timestamp": timestamp, "X-Signature": good},
    )
    assert response.status_code == 400


def test_missing_signature_gives_401():
    timestamp = str(int(time.time()))
    response = client.post(
        "/webhooks/orders", content=b"hello", headers={"X-Timestamp": timestamp}
    )
    assert response.status_code == 401


def test_future_timestamp_gives_401():
    timestamp = str(int(time.time()) + 600)
    signed_text = timestamp.encode("utf-8") + b"." + b"hello"
    good = hmac.new(b"abc", signed_text, hashlib.sha256).hexdigest()
    response = client.post(
        "/webhooks/orders",
        content=b"hello",
        headers={"X-Timestamp": timestamp, "X-Signature": good},
    )
    assert response.status_code == 401


def test_duplicate_ticket_gives_409():
    timestamp = str(int(time.time()))
    signed_text = timestamp.encode("utf-8") + b"." + b"hello"
    good = hmac.new(b"abc", signed_text, hashlib.sha256).hexdigest()
    first = client.post(
        "/webhooks/orders",
        content=b"hello",
        headers={"X-Timestamp": timestamp, "X-Signature": good},
    )
    second = client.post(
        "/webhooks/orders",
        content=b"hello",
        headers={"X-Timestamp": timestamp, "X-Signature": good},
    )
    assert first.status_code == 200
    assert second.status_code == 409
