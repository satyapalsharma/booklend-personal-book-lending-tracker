from fastapi import FastAPI

from app.routers import books, loans

app = FastAPI(title="Book Lending API", version="1.0.0")


@app.get("/health")
def health():
    return {"status": "ok"}


app.include_router(books.router)
app.include_router(loans.router)
