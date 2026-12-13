"""Настройки берутся из переменных окружения с префиксом CR_."""
import os

from pydantic import BaseModel, Field


class Settings(BaseModel):
    env: str = "dev"
    log_level: str = "INFO"
    orchestrator_url: str = "http://127.0.0.1:8100"
    orchestrator_token: str = Field(default="", repr=False)

    @classmethod
    def from_env(cls) -> "Settings":
        values = {
            name: os.environ[f"CR_{name.upper()}"]
            for name in cls.model_fields
            if f"CR_{name.upper()}" in os.environ
        }
        return cls(**values)
