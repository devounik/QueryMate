
from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    db_type: str = "postgres"
    db_host: str = "localhost"
    db_port: int = 5433
    db_name: str = "querymate"
    db_user: str = "querymate"
    db_password: SecretStr