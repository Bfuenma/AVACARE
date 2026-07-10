from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "AvaCare Fable 5"
    database_url: str = "sqlite:///./avacare.db"
    twilio_auth_token: str = "dev-twilio-token"
    vapi_webhook_secret: str = "dev-vapi-secret"
    retell_webhook_secret: str = "dev-retell-secret"
    bluebubbles_webhook_secret: str = "dev-bluebubbles-secret"
    pin_ttl_seconds: int = 600
    pin_max_attempts: int = 5
    session_lock_ttl_seconds: int = 900

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


@lru_cache
def get_settings() -> Settings:
    return Settings()
