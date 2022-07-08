from datetime import date, timedelta
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def _create_book(title: str = "Test Book", author: str = "Test Author") -> int:
    response = client.post(
        "/books/", json={"title": title, "author": author, "isbn": "9999999999"}
    )
    assert response.status_code == 200
    return response.json()["id"]


def test_create_loan():
    book_id = _create_book()
    response = client.post(
        "/loans/",
        json={
            "book_id": book_id,
            "borrower_name": "John Doe",
            "borrowed_at": str(date.today()),
            "due_date": str(date.today() + timedelta(days=14)),
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["borrower_name"] == "John Doe"
    assert data["status"] == "active"


def test_mark_loan_returned():
    book_id = _create_book()
    loan_response = client.post(
        "/loans/",
        json={
            "book_id": book_id,
            "borrower_name": "Jane Doe",
            "borrowed_at": str(date.today()),
            "due_date": str(date.today() + timedelta(days=14)),
        },
    )
    assert loan_response.status_code == 200
    loan_id = loan_response.json()["id"]

    return_response = client.post(f"/loans/{loan_id}/return")
    assert return_response.status_code == 200
    data = return_response.json()
    assert data["status"] == "returned"
    assert data["returned_at"] is not None

    book_response = client.get(f"/books/{book_id}")
    assert book_response.status_code == 200
    assert book_response.json()["status"] == "available"


def test_list_active_loans():
    response = client.get("/loans/active")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
