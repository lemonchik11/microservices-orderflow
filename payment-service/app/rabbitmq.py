import aio_pika
import json
from aio_pika.abc import AbstractRobustConnection, AbstractChannel, AbstractExchange


from app.config import settings


async def connect_rabbitmq() -> AbstractRobustConnection:
    return await aio_pika.connect_robust(settings.rabbitmq_url)


async def declare_payment_exchange(channel: AbstractChannel, exchange_name: str):
    return await channel.declare_exchange(name=exchange_name)


async def event_publish_json(exchange: AbstractExchange, routing_key: str, data: dict):
    message = aio_pika.Message(json.dumps(data).encode())
    return await exchange.publish(message, routing_key)