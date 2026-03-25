from functools import lru_cache

from pydantic import Field
from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]


def _sqlite_url_for_path(db_file: Path) -> str:
    db_path = str(db_file.resolve()).replace("\\", "/")
    return f"sqlite:///{db_path}"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore", 
    )

    APP_NAME: str = "FastAPI Clean Backend"
    APP_VERSION: str = "1.0.0"
    API_V1_STR: str = "/api"

    SECRET_KEY: str = Field(..., min_length=32)
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    
    DATABASE_URL: str = "sqlite:///./test.db"
    SMTP_HOST: str = "mailhog"
    SMTP_PORT: int = 1025
    SMTP_FROM: str = "noreply@example.com"

    @model_validator(mode="after")
    def _normalize_sqlite_paths(self) -> "Settings":
        if self.DATABASE_URL.startswith("sqlite:///./"):
            rel = self.DATABASE_URL[len("sqlite:///./") :]
            self.DATABASE_URL = _sqlite_url_for_path(PROJECT_ROOT / rel)
        elif self.DATABASE_URL.startswith("sqlite:///test.db"):
            self.DATABASE_URL = _sqlite_url_for_path(PROJECT_ROOT / "test.db")
        return self


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
