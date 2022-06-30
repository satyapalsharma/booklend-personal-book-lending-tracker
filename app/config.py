from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "sqlite:///./book_lending.db"

    class Config:
        env_file = ".env"
