from fastapi.testclient import TestClient


def test_create_book(client: TestClient):
    payload = {
        "title": "The Great Gatsby",
        "author": "F. Scott Fitzgerald",
        "isbn": "978-0743273565",
        "genre": "Fiction",
        "cover_image_url": "https://example.com/gatsby.jpg",
    }
    response = client.post("/books/", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == payload["title"]
    assert data["author"] == payload["author"]
    assert data["isbn"] == payload["isbn"]
    assert data["genre"] == payload["genre"]
    assert data["cover_image_url"] == payload["cover_image_url"]
    assert "id" in data


def test_create_book_without_cover(client: TestClient):
    payload = {
        "title": "1984",
        "author": "George Orwell",
        "isbn": "978-0451524935",
        "genre": "Dystopian",
    }
    response = client.post("/books/", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == payload["title"]
    assert data["cover_image_url"] is None


def test_get_book(client: TestClient):
    # Create a book first
    payload = {
        "title": "Test Book",
        "author": "Test Author",
        "isbn": "1234567890",
        "genre": "Test",
    }
    create_response = client.post("/books/", json=payload)
    assert create_response.status_code == 201
    book_id = create_response.json()["id"]

    response = client.get(f"/books/{book_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == payload["title"]


def test_list_books(client: TestClient):
    response = client.get("/books/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_update_book(client: TestClient):
    payload = {
        "title": "Original Title",
        "author": "Original Author",
        "isbn": "1111111111",
        "genre": "Original",
    }
    create_response = client.post("/books/", json=payload)
    assert create_response.status_code == 201
    book_id = create_response.json()["id"]

    update_payload = {"title": "Updated Title", "cover_image_url": "https://example.com/updated.jpg"}
    response = client.put(f"/books/{book_id}", json=update_payload)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Title"
    assert data["cover_image_url"] == "https://example.com/updated.jpg"


def test_delete_book(client: TestClient):
    payload = {
        "title": "To Delete",
        "author": "Delete Author",
        "isbn": "9999999999",
        "genre": "Delete",
    }
    create_response = client.post("/books/", json=payload)
    assert create_response.status_code == 201
    book_id = create_response.json()["id"]

    response = client.delete(f"/books/{book_id}")
    assert response.status_code == 204

    get_response = client.get(f"/books/{book_id}")
    assert get_response.status_code == 404
