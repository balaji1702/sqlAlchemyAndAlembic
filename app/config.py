from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # Pydantic automatically reads DATABASE_URL from the environment
    DATABASE_URL: str
    
    # Automatically load from a .env file if it exists (resolve path relative to project root)
    model_config = SettingsConfigDict(
        env_file=str(Path(__file__).resolve().parent.parent / ".env"),
        env_file_encoding="utf-8",
    )

# Instantiate a singleton to use across the app
settings = Settings()