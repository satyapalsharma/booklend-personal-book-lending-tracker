from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "sqlite:///./book_lend.db"
    app_name: str = "Book Lend API"

    model_config = {"env_file": ".env"}
