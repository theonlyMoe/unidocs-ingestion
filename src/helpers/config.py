from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str
    APP_VERSION: str

    FILE_ALLOWED_TYPES: list[str]
    FILE_MAX_SIZE_MB: int
    FILE_READ_SIZE_BYTES: int
    FILE_STORAGE_DIR: str

    DEFAULT_CHUNK_SIZE: int
    DEFAULT_CHUNK_OVERLAP: int

    model_config = SettingsConfigDict(env_file=".env")


@lru_cache
def get_settings() -> Settings:
    return Settings()