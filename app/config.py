from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Ensure the .env file found next to this config file is loaded
    model_config = SettingsConfigDict(
        env_file=str(Path(__file__).parent / ".env"),
        case_sensitive=False,
    )

    database_hostname: str
    database_port: int
    database_password: str
    database_name: str
    database_username: str
    secret_key: str
    algorithm: str
    access_token_expire_minutes: int


settings = Settings()
print(f"this is the host name: {settings.database_hostname}")