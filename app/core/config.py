"""Application settings loaded from environment variables."""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Pydantic settings model reading values from .env file."""

    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    database_url: str

    model_config = {"env_file": ".env"}


settings = Settings()
