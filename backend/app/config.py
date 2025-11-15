from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Recipes API"
    # Shared in-memory SQLite (persists across threads in this process)
    DATABASE_URL: str = "sqlite+pysqlite:///:memory:"
    EXTERNAL_RECIPES_URL: str = "https://dummyjson.com/recipes"
    EXTERNAL_REQUEST_TIMEOUT: float = 10.0
    EXTERNAL_PAGE_SIZE: int = 100
    LOG_LEVEL: str = "INFO"

settings = Settings()