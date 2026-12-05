from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, Request

from app.database import engine
from app.models import Base
from app.schemas import NotificationCreateSchema, NotificationReadSchema
from app.services import NotificationService
from app.dependencies import get_notification_service
from app.rabbitmq import connect_rabbitmq, start_notification_consume


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)

    connection = await connect_rabbitmq()
    await start_notification_consume(connection)

    try:
        yield
    finally:
        await connection.close()

app = FastAPI(lifespan=lifespan)


@app.get('/notifications', response_model=list[NotificationReadSchema])
async def get_notifications(
        notification_servise: NotificationService = Depends(get_notification_service)
    ):
    return await notification_servise.get_all()


@app.get('/notifications/{notification_id}', response_model=NotificationReadSchema)
async def get_notification(
    notification_id: str,
    notification_service: NotificationService = Depends(get_notification_service)
):
    return await notification_service.get(notification_id)


@app.post('/notifications', response_model=NotificationReadSchema)
async def create_notification(
    request: Request,
    payload: NotificationCreateSchema,
    notification_service: NotificationService = Depends(get_notification_service)
):
    notification = await notification_service.create(payload)
    return notification
