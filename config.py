"""
Application configuration using Pydantic settings.
All values read from environment variables with fallback defaults.
"""
from typing import List
from pydantic_settings import BaseSettings , SettingsConfigDict
from functools import lru_cache

class Settings(BaseSettings):
  model_config = SettingsConfigDict(
      env_file=".env",
      env_file_encoding="utf-8",
      case_sensitive=True,
      extra="ignore"
  )
  # Application
  APP_NAME: str = "Smart inventory"
  PROJECT_NAME: str = "Smart inventory"
  VERSION: str = "1.0.0"
  DEBUG: bool = False
  ENVIRONMENT: str = "development"  # development, test, local, production
  API_BASE_URL: str  # No default - must be set in .env
  PROJECT_DESCRIPTION : str = "Smart inventory"
  PROJECT_VERSION : str = "1.0.0"
  

  # API
  API_V1_PREFIX: str = "/api/v1"
  @property
  def is_development(self) -> bool:
      """Check if running in development environment."""
      return self.ENVIRONMENT.lower() == "development"
    
@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()

settings = get_settings()