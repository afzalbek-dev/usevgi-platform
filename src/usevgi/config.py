"""Configuration management for USevgi Platform."""

import os
from functools import lru_cache
from pathlib import Path
from pydantic import BaseModel, Field


class Settings(BaseModel):
    """Application settings with environment variable fallbacks."""

    app_name: str = Field(default_factory=lambda: os.getenv("APP_NAME", "usevgi-platform"))
    app_env: str = Field(default_factory=lambda: os.getenv("APP_ENV", "production"))
    debug: bool = Field(default_factory=lambda: os.getenv("DEBUG", "false").lower() in ("true", "1", "yes"))
    host: str = Field(default_factory=lambda: os.getenv("HOST", "0.0.0.0"))
    port: int = Field(default_factory=lambda: int(os.getenv("PORT", "8000")))
    database_url: str = Field(default_factory=lambda: os.getenv("DATABASE_URL", "sqlite:///./usevgi.db"))
    secret_key: str = Field(
        default_factory=lambda: os.getenv("SECRET_KEY", "usevgi_platform_jwt_secret_change_in_production")
    )
    admin_key: str = Field(default_factory=lambda: os.getenv("ADMIN_KEY", "adm_usevgi_master_2026"))
    log_level: str = Field(default_factory=lambda: os.getenv("LOG_LEVEL", "INFO"))
    default_max_distance_km: float = Field(
        default_factory=lambda: float(os.getenv("DEFAULT_MAX_DISTANCE_KM", "50.0"))
    )

    @property
    def sqlite_path(self) -> Path:
        """Resolve filesystem path for SQLite database."""
        url = self.database_url
        if url.startswith("sqlite:///"):
            path_str = url.replace("sqlite:///", "")
            return Path(path_str).resolve()
        return Path("usevgi.db").resolve()


@lru_cache()
def get_settings() -> Settings:
    """Return cached application settings."""
    return Settings()
