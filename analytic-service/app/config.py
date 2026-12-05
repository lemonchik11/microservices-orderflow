from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='/env', extra='ignore')

    mongodb_url: str = 'mongobd://analytics:analytics@localhost27017'
    mongodb_database: str = 'analytics'
    mongodb_collection: str = 'events'

    kafka_bootstrap_servers: str = 'localhost:9092'
    kafka_topic: str = 'payment.events'

settings = Settings()