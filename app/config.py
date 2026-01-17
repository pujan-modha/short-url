from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "sqlite:///./data/urls.db"
    test_database_url: str = "sqlite:///./data/test.db"
    cache_size: int = 100


settings = Settings()
