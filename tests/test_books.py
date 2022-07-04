from datetime import date

from fastapi.testclient import TestClient

from app.main import app
from app.models.book import Book
from app.types.book import BookStatus

client = TestClient(app)


def test_create_book():
    response = client.post(
        "/books/",
        json={
            "title": "The Hobbit",
            "author": "J.R.R. Tolkien",
            "isbn": "978-0547928227",
            "genre": "Fantasy",
            "status": "available",
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "The Hobbit"
    assert data["id"] == 1


def test_get_book():
    create = client.post(
        "/books/",
        json={
            "title": "1984",
            "author": "George Orwell",
            "isbn": "978-0451524935",
            "genre": "Dystopian",
        },
    )
    book_id = create.json()["id"]

    response = client.get(f"/books/{book_id}")
    assert response.status_code == 200
    assert response.json()["title"] == "1984"
    assert response.json()["current_loan"] is None


def test_get_book_with_active_loan():
    create = client.post(
        "/books/",
        json={
            "title": "The Great Gatsby",
            "author": "F. Scott Fitzgerald",
            "isbn": "978-0743273565",
            "genre": "Classic",
        },
    )
    book_id = create.json()["id"]

    loan_resp = client.post(
        "/loans/",
        json={
            "book_id": book_id,
            "borrower_name": "Alice",
            "borrower_contact": "alice@example.com",
            "loaned_at": str(date.today()),
            "due_at": str(date.today().replace(day=date.today().day + 7)),
        },
    )
    assert loan_resp.status_code == 201

    response = client.get(f"/books/{book_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "The Great Gatsby"
    assert data["current_loan"] is not None
    assert data["current_loan"]["borrower_name"] == "Alice"
    assert data["current_loan"]["status"] == "active"


def test_list_books():
    # Create a couple of books first
    client.post(
        "/books/",
        json={
            "title": "The Hobbit",
            "author": "J.R.R. Tolkien",
            "status": "available",
        },
    )
    client.post(
        "/books/",
        json={
            "title": "1984",
            "author": "George Orwell",
            "status": "on_loan",
        },
    )

    response = client.get("/books/")
    assert response.status_code == 200
    data = response.json()
    assert "items" in data
    assert "total" in data
    assert "skip" in data
    assert "limit" in data
    assert isinstance(data["items"], list)
    assert data["total"] == 2
    assert data["skip"] == 0
    assert data["limit"] == 100

    # Verify each item has expected fields
    for item in data["items"]:
        assert "id" in item
        assert "title" in item
        assert "author" in item
        assert "status" in item
        assert "current_loan" in item


def test_list_books_pagination():
    # Create 3 books
    for i in range(3):
        client.post(
            "/books/",
            json={
                "title": f"Book {i}",
                "author": f"Author {i}",
                "status": "available",
            },
        )

    # Request page 2 with limit 1
    response = client.get("/books/?skip=1&limit=1")
    assert response.status_code == 200
    data = response.json()
    assert data["total"] == 3
    assert data["skip"] == 1
    assert data["limit"] == 1
    assert len(data["items"]) == 1


def test_update_book():
    create = client.post(
        "/books/",
        json={
            "title": "Dune",
            "author": "Frank Herbert",
            "isbn": "978-0441172719",
            "genre": "Sci-Fi",
        },
    )
    book_id = create.json()["id"]

    response = client.patch(
        f"/books/{book_id}",
        json={"genre": "Science Fiction"},
    )
    assert response.status_code == 200
    assert response.json()["genre"] == "Science Fiction"


def test_delete_book():
    create = client.post(
        "/books/",
        json={
            "title": "Delete Me",
            "author": "Test Author",
        },
    )
    book_id = create.json()["id"]

    response = client.delete(f"/books/{book_id}")
    assert response.status_code == 204

    response = client.get(f"/books/{book_id}")
    assert response.status_code == 404
