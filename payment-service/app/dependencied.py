from typing import Annotated

from sqlalchemy.orm import Session
from fastapi import Depends

from app.service import PaymentService
from app.database import get_db


def get_payment_service(
        db: Annotated[Session, Depends(get_db)],
) -> PaymentService:
    return PaymentService(db)