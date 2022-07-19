# BookLend: Personal Book Lending Tracker

A lightweight FastAPI application for managing personal book collections, tracking loans to friends and family, setting return due dates, and monitoring overdue items. All core data is stored in a local SQLite database with no external dependencies for basic functionality.

---

## Features

- **Book Management** — Add, update, list, and delete books in your personal collection. Each book tracks title, author, ISBN, and availability status.
- **Contact Management** — Maintain an address book of friends and family members you lend to, with optional email and phone details.
- **Loan Tracking** — Create loans linking a book to a borrower with a loan date and due date. Mark loans as returned when books come back.
- **Overdue Detection** — Query active loans that have passed their due date so you can follow up with borrowers.
- **Health Check** — Built-in `/health` endpoint for monitoring and uptime checks.
- **CORS Enabled** — Configurable CORS middleware for browser-based frontends.
- **Structured Error Handling** — Custom exception hierarchy with consistent JSON error responses.
- **Structured Logging** — Application-level logging for key operations and error tracking.

---

## Project Structure

```
booklend/
├── app/
│   ├── __init__.py
│   ├── config.py              # Application settings (pydantic-settings)
│   ├── database.py            # SQLAlchemy engine, session factory, get_db dependency
│   ├── main.py                # FastAPI app, middleware, exception handlers, health route
│   ├── lib/
│   │   ├── errors.py          # Custom exception classes (BookLendError, NotFoundError, etc.)
│   │   └── logger.py          # Logger configuration
│   ├── models/
│   │   ├── __init__.py        # Re-exports Base
│   │   ├── book.py            # Book ORM model
│   │   ├── loan.py            # Loan ORM model
│   │   └── contact.py         # Contact ORM model
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── book.py            # BookCreate, BookUpdate, BookResponse
│   │   ├── loan.py            # LoanCreate, LoanUpdate, LoanResponse, LoanWithBookResponse
│   │   └── contact.py         # ContactCreate, ContactUpdate, ContactResponse
│   ├── services/
│   │   ├── book_service.py    # Book business logic
│   │   ├── loan_service.py    # Loan business logic
│   │   └── contact_service.py # Contact business logic
│   ├── types/
│   │   ├── book.py            # BookStatus enum
│   │   ├── loan.py            # LoanStatus enum, days_between helper
│   │   └── contact.py
│   └── routers/
│       ├── books.py           # /books routes
│       ├── loans.py           # /loans routes
│       └── contacts.py        # /contacts routes
├── tests/
│   ├── conftest.py            # Shared fixtures (engine, tables, db_session, client)
│   ├── test_books.py          # Book endpoint tests
│   ├── test_loans.py          # Loan endpoint tests
│   └── test_contacts.py       # Contact endpoint tests
├── requirements.txt
├── .env.example
└── README.md
```

---

## Tech Stack

| Component | Technology |
|----------- |-----------|
| Framework | FastAPI |
| ORM | SQLAlchemy 2.x |
| Database | SQLite |
| Validation | Pydantic v2 |
| Settings | pydantic-settings |
| Testing | pytest |

---

## Installation

### Prerequisites

- Python 3.10 or higher
- pip (or another Python package manager)

### Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/your-username/booklend.git
   cd booklend
   ```

2. **Create a virtual environment**

   ```bash
   python -m venv .venv
   source .venv/bin/activate   # macOS / Linux
   # .venv\Scripts\activate    # Windows
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**

   ```bash
   cp .env.example .env
   ```

   Edit `.env` if you want to override the default SQLite database path.

5. **Run the application**

   ```bash
   uvicorn app.main:app --reload
   ```

   The API will be available at `http://localhost:8000`.

---

## API Documentation

Once the server is running, FastAPI automatically generates interactive API documentation:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

### Base URL

All endpoints are relative to the server root (e.g., `http://localhost:8000`).

---

## API Reference

### Health

| Method | Path | Description |
|--------|------|-------------|
| GET | `/health` | Returns service health status |

**Response**

```json
{ "status": "ok" }
```

---

### Books

Base path: `/books`

| Method | Path | Description |
|--------|------|-------------|
| POST | `/` | Create a new book |
| GET | `/{book_id}` | Retrieve a book by ID |
| GET | `/` | List all books (supports `skip` and `limit` query params) |
| PATCH | `/{book_id}` | Update a book (partial update) |
| DELETE | `/{book_id}` | Delete a book |

**Book schema**

```json
{
  "id": 1,
  "title": "The Hobbit",
  "author": "J.R.R. Tolkien",
  "isbn": "978-0547928227",
  "status": "available"
}
```

---

### Loans

Base path: `/loans`

| Method | Path | Description |
|--------|------|-------------|
| POST | `/` | Create a new loan |
| GET | `/{loan_id}` | Retrieve a loan by ID |
| GET | `/active/` | List all active loans (includes book details) |
| GET | `/overdue/` | List all overdue loans |
| POST | `/{loan_id}/return` | Mark a loan as returned |
| PATCH | `/{loan_id}` | Update a loan (e.g., extend due date) |

**Loan schema**

```json
{
  "id": 1,
  "book_id": 3,
  "borrower_name": "Alice",
  "borrower_contact": "alice@example.com",
  "loaned_at": "2025-01-15",
  "due_at": "2025-02-15",
  "returned_at": null,
  "status": "active",
  "notes": "Return before vacation"
}
```

**Loan with book details**

```json
{
  "id": 1,
  "book_id": 3,
  "borrower_name": "Alice",
  "loaned_at": "2025-01-15",
  "due_at": "2025-02-15",
  "status": "active",
  "book": {
    "id": 3,
    "title": "The Hobbit",
    "author": "J.R.R. Tolkien",
    "isbn": "978-0547928227",
    "status": "on_loan"
  }
}
```

---

### Contacts

Base path: `/contacts`

| Method | Path | Description |
|--------|------|-------------|
| POST | `/` | Create a new contact |
| GET | `/{contact_id}` | Retrieve a contact by ID |
| GET | `/` | List all contacts (supports `skip` and `limit` query params) |
| PATCH | `/{contact_id}` | Update a contact (partial update) |
| DELETE | `/{contact_id}` | Delete a contact |

**Contact schema**

```json
{
  "id": 1,
  "name": "Alice",
  "email": "alice@example.com",
  "phone": "555-0123",
  "notes": "College friend"
}
```

---

## Usage Examples

### Create a book

```bash
curl -X POST "http://localhost:8000/books/" \
  -H "Content-Type: application/json" \
  -d '{"title": "The Hobbit", "author": "J.R.R. Tolkien", "isbn": "978-0547928227"}'
```

### List all books

```bash
curl "http://localhost:8000/books/"
```

### Create a contact

```bash
curl -X POST "http://localhost:8000/contacts/" \
  -H "Content-Type: application/json" \
  -d '{"name": "Alice", "email": "alice@example.com", "phone": "555-0123"}'
```

### Create a loan

```bash
curl -X POST "http://localhost:8000/loans/" \
  -H "Content-Type: application/json" \
  -d '{
    "book_id": 1,
    "borrower_name": "Alice",
    "borrower_contact": "alice@example.com",
    "loaned_at": "2025-01-15",
    "due_at": "2025-02-15",
    "notes": "Please return before Feb 10"
  }'
```

### List active loans

```bash
curl "http://localhost:8000/loans/active/"
```

### List overdue loans

```bash
curl "http://localhost:8000/loans/overdue/"
```

### Mark a loan as returned

```bash
curl -X POST "http://localhost:8000/loans/1/return"
```

### Update a loan due date

```bash
curl -X PATCH "http://localhost:8000/loans/1" \
  -H "Content-Type: application/json" \
  -d '{"due_at": "2025-03-01"}'
```

---

## Running Tests

```bash
pytest
```

---

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
