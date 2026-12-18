from fastapi.testclient import TestClient

from main import app


def test_health():
    with TestClient(app) as client:
        response = client.get("/health")
    assert response.status_code == 200


def test_create_and_list_messages():
    payload = {"author": "tester", "text": "hello guestbook"}
    with TestClient(app) as client:
        create_response = client.post("/messages", json=payload)
        assert create_response.status_code in (200, 201)

        list_response = client.get("/messages")
        assert list_response.status_code == 200
        messages = list_response.json()
        assert isinstance(messages, list)
        assert any(
            item.get("author") == payload["author"] and item.get("text") == payload["text"]
            for item in messages
        )
