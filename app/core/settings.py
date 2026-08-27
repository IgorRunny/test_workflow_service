from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    database_url: str = Field(
        default="postgres://workflow:workflow@127.0.0.1:15432/workflow",
    )
    redis_url: str = Field(default="redis://127.0.0.1:6379")
    broker: str = Field(default="redis")
    generate_schemas: bool = Field(default=False)

    model_config = SettingsConfigDict(
        env_file=ROOT_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
