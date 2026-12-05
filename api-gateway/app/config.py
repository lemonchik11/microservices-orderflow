from pydantic import EmailStr, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', extra='ignore')

    database_url: str = 'postgresql+psycopg2://auth:auth@localhost:5436/auth'
    jwt_secret: SecretStr
    jwt_algorithm: str = 'HS256'

    CATALOG_SERVICE_URL: str = 'http://catalog-service:8000'
    ORDER_SERVICE_URL: str = 'http://order-service:8000'
    AUTH_SERVICE_URL: str = 'http://auth-service:8000'

    cors_origins: list[str] = ['*']


settings = Settings()