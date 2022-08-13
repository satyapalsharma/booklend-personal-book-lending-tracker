from fastapi.testclient import TestClient

from app.main import app


def test_create_book(client):
    response = client.post(
        "/books/", json={"title": "Test Book", "author": "Test Author", "isbn": "1234567890"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test Book"
    assert data["status"] == "available"


def test_get_book(client):
    create_response = client.post(
        "/books/", json={"title": "Get Book", "author": "Author", "isbn": "0987654321"}
    )
    book_id = create_response.json()["id"]

    response = client.get(f"/books/{book_id}")
    assert response.status_code == 200
    assert response.json()["title"] == "Get Book"


def test_list_books(client):
    response = client.get("/books/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_update_book(client):
    create_response = client.post(
        "/books/", json={"title": "Old Title", "author": "Author", "isbn": "1111111111"}
    )
    book_id = create_response.json()["id"]

    response = client.patch(f"/books/{book_id}", json={"title": "New Title"})
    assert response.status_code == 200
    assert response.json()["title"] == "New Title"


def test_delete_book(client):
    create_response = client.post(
        "/books/", json={"title": "Delete Me", "author": "Author", "isbn": "2222222222"}
    )
    book_id = create_response.json()["id"]

    response = client.delete(f"/books/{book_id}")
    assert response.status_code == 200
