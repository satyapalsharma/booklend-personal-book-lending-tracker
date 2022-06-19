from fastapi.testclient import TestClient


def _create_book(client: TestClient, title: str = "Test Book", author: str = "Test Author") -> int:
    payload = {
        "title": title,
        "author": author,
        "isbn": "1234567890",
        "genre": "Test",
    }
    response = client.post("/books/", json=payload)
    assert response.status_code == 201
    return response.json()["id"]


def test_create_loan(client: TestClient):
    book_id = _create_book(client)
    payload = {
        "book_id": book_id,
        "borrower_name": "John Doe",
        "due_date": "2025-12-31",
    }
    response = client.post("/loans/", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["book_id"] == book_id
    assert data["borrower_name"] == "John Doe"
    assert data["status"] == "active"


def test_mark_loan_returned(client: TestClient):
    book_id = _create_book(client)
    payload = {
        "book_id": book_id,
        "borrower_name": "Jane Doe",
        "due_date": "2025-12-31",
    }
    create_response = client.post("/loans/", json=payload)
    assert create_response.status_code == 201
    loan_id = create_response.json()["id"]

    response = client.post(f"/loans/{loan_id}/return")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "returned"
    assert data["returned_at"] is not None


def test_list_active_loans(client: TestClient):
    book_id = _create_book(client)
    payload = {
        "book_id": book_id,
        "borrower_name": "Active Borrower",
        "due_date": "2025-12-31",
    }
    client.post("/loans/", json=payload)

    response = client.get("/loans/active")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1
