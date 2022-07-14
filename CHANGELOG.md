# Changelog

All notable changes to this project will be documented in this file.

This format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

## [1.0.0] - 2024-01-01

### Added

- Initial FastAPI project scaffold with CORS middleware.
- Books CRUD endpoints and service layer.
- Loans management with business logic for borrowing and returning books.
- Contacts management endpoints.
- Pydantic schemas for request/response validation.
- Custom exception hierarchy (`BookLendError`, `NotFoundError`, `ConflictError`, etc.).
- Structured logging via `app.lib.logger`.
- Health check endpoint at `/health`.
- Test suite with `pytest` and coverage support.
