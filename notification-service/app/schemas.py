from pydantic import BaseModel, ConfigDict


class NotificationCreateSchema(BaseModel):
    order_id: str
    status: str
    amount: str


class NotificationReadSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    order_id: str
    status: str
    amount: int