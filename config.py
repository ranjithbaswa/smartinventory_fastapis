"""
Application configuration using Pydantic settings.
All values read from environment variables with fallback defaults.
"""
from functools import lru_cache
from typing import List

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings - all values loaded from .env file."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
    )
    FRONTEND_URL: str = ""  # No default - must be set in .env

    # Application
    APP_NAME: str = "Smart Inventory"
    PROJECT_NAME: str = "Smart Inventory"
    VERSION: str = "1.0.0"
    DEBUG: bool = False
    ENVIRONMENT: str = "development"  # development, test, local, production
    API_BASE_URL: str  # No default - must be set in .env

    # API
    API_V1_PREFIX: str = "/api/v1"

    # Security
    SECRET_KEY: str  # No default - must be set in .env for security
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 480  # 8 hours
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    ALGORITHM: str = "HS256"

    # Database
    DATABASE_URL: str  # No default - must be set in .env
    APP_DATABASE_URL : str = ""
    DATABASE_POOL_SIZE: int = 5
    DATABASE_MAX_OVERFLOW: int = 10

    # CORS
    CORS_ORIGINS: List[str]  # No default - must be set in .env
    RATE_LIMIT_ENABLED : bool = False
    PROJECT_DESCRIPTION : str = ""
    PROJECT_VERSION : str = "1.0.0"
    

    # Session
    # SESSION_TIMEOUT_HOURS: int = 8
    # MAX_LOGIN_ATTEMPTS: int = 5
    # LOCKOUT_DURATION_MINUTES: int = 15

    # Email Configuration
    EMAIL_ENABLED: bool = False
    SMTP_HOST: str = ""
    SMTP_PORT: int = 587
    SMTP_USER: str = ""
    SMTP_PASSWORD: str = ""
    SMTP_TLS: bool = True
    SMTP_SSL: int = 465
    EMAIL_FROM_ADDRESS: str = ""
    EMAIL_FROM_NAME: str = "Ranjith baswa"

    # Email Environment-based Routing
    # In production: emails go to actual user addresses with HR/Admin CC
    # In development/test/local: emails go to APP_USER_EMAIL with EMAIL_CC_RECIPIENTS
    APP_USER_EMAIL: str = ""  # Target email for non-production environments
    EMAIL_CC_RECIPIENTS: str = ""  # Comma-separated CC list for non-production
    EMAIL_HR_CC: str = ""  # CC for production HR notifications
    EMAIL_ADMIN_CC: str = ""  # CC for production admin notifications
    
    # Task Cycle Job Settings

    @property
    def is_development(self) -> bool:
        """Check if running in development/test/local environment."""
        return self.ENVIRONMENT.lower() in ["development", "test", "local"]


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()


settings = get_settings()