from pydantic import BaseModel, ConfigDict


class PaymentSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    order_id: str
    amount: int