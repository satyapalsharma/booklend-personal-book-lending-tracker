from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import books, loans
from app.config import Settings

settings = Settings()

app = FastAPI(title="Book Lend API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(books.router)
app.include_router(loans.router)


@app.get("/health")
def health():
    return {"status": "ok"}
