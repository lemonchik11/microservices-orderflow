import aio_pika
import json

from aio_pika.abc import AbstractRobustConnection, AbstractIncomingMessage, AbstractConnection

from app.config import settings
from app.database import SessionLocal
from app.models import NotificationORM


async def connect_rabbitmq() -> AbstractRobustConnection:
    return await aio_pika.connect_robust(url=settings.rabbitmq_url)


async def handle_notification_events(message: AbstractIncomingMessage):
    async with message.process():
        event = json.loads(message.body.decode('utf-8'))
        async with SessionLocal() as session:
            order_id = event['order_id']
            new_notification = NotificationORM(
                order_id=event['order_id'],
                status=f'Заказ номер: {order_id} оплачен.',
                amount=event['amount']
            )

            session.add(new_notification)
            await session.commit()


async def start_notification_consume(connection: AbstractConnection):
    channel = await connection.channel()
    payment_exchange = await channel.declare_exchange(name=settings.payment_exchange_name)
    payment_queue = await channel.declare_queue(name=settings.notification_queue_name)

    await payment_queue.bind(exchange=payment_exchange, routing_key=settings.payment_succeeded_routing_key)
    await payment_queue.consume(handle_notification_events)