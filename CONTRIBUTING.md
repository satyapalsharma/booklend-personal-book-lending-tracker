# Contributing

Thank you for your interest in contributing to Book Lend API!

## Development Setup

1. Fork and clone the repository.
2. Create a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Copy `.env.example` to `.env` and adjust values as needed.
5. Run the development server:
   ```bash
   uvicorn app.main:app --reload
   ```

## Running Tests

```bash
pytest
```

For coverage reports:
```bash
pytest --cov=app --cov-report=html
```

## Code Style

- Follow [PEP 8](https://peps.python.org/pep-0008/).
- Use type hints for all function signatures.
- Keep functions small and focused.
- Write docstrings for public modules, classes, and functions.
- Use `ruff` or `black` for formatting and `mypy` for type checking.

## Pull Request Guidelines

- Open an issue first to discuss non-trivial changes.
- Keep PRs focused on a single concern.
- Update documentation when adding or changing features.
- Ensure all tests pass before requesting review.
- Write a clear PR description explaining the motivation and approach.
