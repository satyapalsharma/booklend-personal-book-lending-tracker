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
    response = client.get("/books/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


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
