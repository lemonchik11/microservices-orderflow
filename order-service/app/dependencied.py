from typing import Annotated

from sqlalchemy.orm import Session
from fastapi import Depends

from app.api_clients import CatalogClient, PaymentClient
from app.service import OrderService
from app.config import settings
from app.database import get_db



def get_catalog_client() -> CatalogClient:
    return CatalogClient(base_url=settings.catalog_service_url,)


def get_payment_client() -> PaymentClient:
    return PaymentClient(base_url=settings.payment_service_url,)


def get_order_service(
        db: Annotated[Session, Depends(get_db)],
        catalog_client: Annotated[CatalogClient, Depends(get_catalog_client)],
        payment_client: Annotated[PaymentClient, Depends(get_payment_client)]
) -> OrderService:
    return OrderService(db, catalog_client, payment_client)