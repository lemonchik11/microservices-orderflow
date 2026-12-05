from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', extra='ignore')

    database_url: str = 'postgresql+asyncpg://notifications:notifications@notification-db:5432/notifications'
    rabbitmq_url: str = 'amqp://orderflow:orderflow@rabbitmq:5672/'
    payment_succeeded_routing_key: str = 'payment.succeeded'
    notification_queue_name: str = 'notification.results'
    payment_exchange_name: str = 'payment.events'


settings = Settings()


class NotFoundError(Exception):
    pass