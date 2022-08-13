from fastapi.testclient import TestClient

from app.main import app


def test_create_contact(client):
    response = client.post(
        "/contacts/",
        json={
            "name": "Alice",
            "email": "alice@example.com",
            "phone": "123-456-7890",
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Alice"
    assert data["email"] == "alice@example.com"
    assert data["phone"] == "123-456-7890"


def test_get_contact(client):
    create_resp = client.post(
        "/contacts/",
        json={
            "name": "Bob",
            "email": "bob@example.com",
        },
    )
    contact_id = create_resp.json()["id"]

    response = client.get(f"/contacts/{contact_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "Bob"


def test_list_contacts(client):
    client.post("/contacts/", json={"name": "Charlie", "email": "charlie@example.com"})

    response = client.get("/contacts/")
    assert response.status_code == 200
    assert len(response.json()) >= 1


def test_update_contact(client):
    create_resp = client.post(
        "/contacts/",
        json={
            "name": "Diana",
            "email": "diana@example.com",
        },
    )
    contact_id = create_resp.json()["id"]

    response = client.patch(
        f"/contacts/{contact_id}",
        json={"phone": "987-654-3210"},
    )
    assert response.status_code == 200
    assert response.json()["phone"] == "987-654-3210"


def test_delete_contact(client):
    create_resp = client.post(
        "/contacts/",
        json={
            "name": "Eve",
            "email": "eve@example.com",
        },
    )
    contact_id = create_resp.json()["id"]

    response = client.delete(f"/contacts/{contact_id}")
    assert response.status_code == 204

    get_resp = client.get(f"/contacts/{contact_id}")
    assert get_resp.status_code == 404
