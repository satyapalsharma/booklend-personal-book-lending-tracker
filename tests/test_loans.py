from datetime import date

from fastapi.testclient import TestClient

from app.main import app
from app.models.book import Book
from app.models.contact import Contact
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


def _create_contact(name: str = "Test Contact", email: str = "test@example.com") -> int:
    response = client.post(
        "/contacts/",
        json={
            "name": name,
            "email": email,
        },
    )
    assert response.status_code == 201
    return response.json()["id"]


def test_create_loan():
    book_id = _create_book()
    contact_id = _create_contact()
    response = client.post(
        "/loans/",
        json={
            "book_id": book_id,
            "contact_id": contact_id,
            "due_at": str(date.today().replace(day=date.today().day + 7)),
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["contact_id"] == contact_id
    assert data["status"] == "active"


def test_mark_loan_returned():
    book_id = _create_book()
    contact_id = _create_contact()
    loan_resp = client.post(
        "/loans/",
        json={
            "book_id": book_id,
            "contact_id": contact_id,
            "due_at": str(date.today().replace(day=date.today().day + 7)),
        },
    )
    loan_id = loan_resp.json()["id"]

    response = client.post(f"/loans/{loan_id}/return")
    assert response.status_code == 200
    assert response.json()["status"] == "returned"


def test_list_active_loans():
    book_id = _create_book()
    contact_id = _create_contact()
    client.post(
        "/loans/",
        json={
            "book_id": book_id,
            "contact_id": contact_id,
            "due_at": str(date.today().replace(day=date.today().day + 7)),
        },
    )

    response = client.get("/loans/active/")
    assert response.status_code == 200
    assert len(response.json()) >= 1
