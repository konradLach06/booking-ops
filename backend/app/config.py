from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

# Automatycznie wyznaczamy ścieżkę do głównego katalogu BookingOps (dwa poziomy wyżej niż config.py)
BASE_DIR = Path(__file__).resolve().parent.parent.parent


class Settings(BaseSettings):
    PROJECT_NAME: str = "BookingOps API"
    DATABASE_URL: str

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
