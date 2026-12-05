import asyncio

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from aio_pika.abc import AbstractExchange
from uuid import uuid4
from aiokafka import AIOKafkaProducer

from app.models import PaymentORM
from app.config import ErrorNotFound, settings
from app.schemas import PaymentCreateSchema, PaymentReadSchema
from app.rabbitmq import event_publish_json
from app.events import build_payment_succeeded_event
from app.kafka import publish_kafka_event

class PaymentService:
    def __init__(self, db: AsyncSession):
        self.db = db


    async def create(self, payment_data: PaymentCreateSchema) -> PaymentReadSchema:
        payment = PaymentORM(
            order_id=payment_data.order_id,
            status='created',
            amount=payment_data.amount
        )
        self.db.add(payment)
        await self.db.commit()
        return payment

        
    async def get_all(self):
        stmt = select(PaymentORM)
        result = await self.db.scalars(stmt)
        return list(result.all())


    async def get(self, payment_id: str):
        payment = await self.db.get(PaymentORM, payment_id)
        if payment is None:
            raise ErrorNotFound
        return payment


    async def complete_payment(
        self,
        payment: PaymentORM,
        order_id: str,
        amount: int,
        exchange: AbstractExchange,
        kafka_producer: AIOKafkaProducer
    ):
        await asyncio.sleep(3)

        payment.status = 'succeeded'
        await self.db.commit()

        event = build_payment_succeeded_event(payment.id, order_id, amount)

        await event_publish_json(exchange, settings.payment_succeeded_routing_key, event)

        await publish_kafka_event(kafka_producer, settings.kafka_analytic_payment_topic, event)
        
        return PaymentReadSchema.model_validate(payment)