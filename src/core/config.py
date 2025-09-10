from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    DB_URL: str
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


@lru_cache
def get_config() -> Config:
    return Config()  # type: ignore
