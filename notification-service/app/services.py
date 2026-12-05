from sqlalchemy import select

from app.schemas import NotificationCreateSchema, NotificationReadSchema
from app.models import NotificationORM
from app.config import NotFoundError


class NotificationService:
    def __init__(self, db):
        self.db = db


    async def create(self, notification_data: NotificationCreateSchema) -> NotificationReadSchema:
        notification = NotificationORM(
            user_id=notification_data.user_id,
            order_id=notification_data.order_id,
            amount=notification_data.amount
        )
        self.db.add(notification)
        await self.db.commit()
        return notification


    async def get(self, notification_id):
        notification = self.db.get(NotificationORM, notification_id)
        if notification is None:
            return NotFoundError
        return notification


    async def get_all(self):
        stmt = select(NotificationORM)
        result = await self.db.scalars(stmt)
        return list(result.all())