from datetime import date

from fastapi.testclient import TestClient

from app.main import app
from app.models.book import Book
from app.types.book import BookStatus

client = TestClient(app)


def _create_book(title: str = "Test Book", author: str = "Test Author") -> int:
    response = client.post(
        "/books/",
        json={
            "title": title,
            "author": author,
            "status": "available",
        },
    )
    assert response.status_code == 201
    return response.json()["id"]


def test_create_loan():
    book_id = _create_book()
    response = client.post(
        "/loans/",
        json={
            "book_id": book_id,
            "borrower_name": "Alice",
            "borrower_contact": "alice@example.com",
            "loaned_at": str(date.today()),
            "due_at": str(date.today().replace(day=date.today().day + 7)),
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["borrower_name"] == "Alice"
    assert data["status"] == "active"


def test_mark_loan_returned():
    book_id = _create_book()
    loan_resp = client.post(
        "/loans/",
        json={
            "book_id": book_id,
            "borrower_name": "Bob",
            "loaned_at": str(date.today()),
            "due_at": str(date.today().replace(day=date.today().day + 7)),
        },
    )
    loan_id = loan_resp.json()["id"]

    response = client.post(f"/loans/{loan_id}/return")
    assert response.status_code == 200
    assert response.json()["status"] == "returned"


def test_list_active_loans():
    book_id = _create_book()
    client.post(
        "/loans/",
        json={
            "book_id": book_id,
            "borrower_name": "Charlie",
            "loaned_at": str(date.today()),
            "due_at": str(date.today().replace(day=date.today().day + 7)),
        },
    )

    response = client.get("/loans/active/")
    assert response.status_code == 200
    assert len(response.json()) >= 1
