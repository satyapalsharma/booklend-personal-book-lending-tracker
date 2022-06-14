from datetime import date

from fastapi.testclient import TestClient

from app.main import app
from app.models.book import Book
from app.models.loan import Loan
from app.types.book import BookStatus
from app.types.loan import LoanStatus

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


def test_list_books():
    response = client.get("/books/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_update_book_genre():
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


def test_update_book_cover_image_url():
    create = client.post(
        "/books/",
        json={
            "title": "Cover Test",
            "author": "Test Author",
        },
    )
    book_id = create.json()["id"]

    response = client.patch(
        f"/books/{book_id}",
        json={"cover_image_url": "https://example.com/cover.jpg"},
    )
    assert response.status_code == 200
    assert response.json()["cover_image_url"] == "https://example.com/cover.jpg"


def test_mark_book_as_lost():
    create = client.post(
        "/books/",
        json={
            "title": "Lost Book",
            "author": "Test Author",
            "status": "available",
        },
    )
    book_id = create.json()["id"]

    response = client.post(f"/books/{book_id}/mark-lost")
    assert response.status_code == 200
    assert response.json()["status"] == "lost"


def test_mark_book_as_lost_with_active_loan_fails():
    create = client.post(
        "/books/",
        json={
            "title": "Loaned Lost Book",
            "author": "Test Author",
            "status": "available",
        },
    )
    book_id = create.json()["id"]

    # Create an active loan for the book
    client.post(
        "/loans/",
        json={
            "book_id": book_id,
            "borrower_name": "John Doe",
            "loaned_at": str(date.today()),
            "due_at": str(date.today()),
        },
    )

    response = client.post(f"/books/{book_id}/mark-lost")
    assert response.status_code == 400
    assert "active loans" in response.json()["detail"].lower()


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
